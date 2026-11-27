# Python + Power BI

[← Integraciones](../README.md) · Sesión 9 del curso

Python entra a Power BI por **tres puertas**. Elegir bien la puerta es la mitad del trabajo:

| Puerta | Dónde está | Qué recibe | Qué devuelve | Úsala para |
|---|---|---|---|---|
| **1. Origen de datos** | Inicio → Obtener datos → Más… → *Script de Python* | Nada | Cada `DataFrame` = una tabla | Leer archivos, APIs o bases que Power BI no conecta |
| **2. Paso de Power Query** | Power Query → Transformar → *Ejecutar script de Python* | `dataset` (la tabla actual) | El `DataFrame` que elijas | Limpieza avanzada, modelos estadísticos, ML, segmentaciones |
| **3. Objeto visual** | Visualizaciones → *Objeto visual de Python* | `dataset` (los campos que arrastres) | Una imagen (`plt.show()`) | Gráficos que Power BI no trae (densidades, mapas de calor, regresiones) |

> ⚠️ **Los objetos visuales de Python y R se retiran en mayo de 2027.** Después de esa fecha dejan de funcionar en
> informes publicados en el servicio (incluidos los publicados antes) y las versiones nuevas de Desktop no los incluirán.
> **Las puertas 1 y 2 (scripts en Power Query) no se ven afectadas.** Para análisis nuevos, conviene calcular en
> Power Query y graficar con visuales nativos, o usar notebooks de Fabric (ver [Semantic Link](../fabric-semantic-link/README.md)).

---

## Paso a paso: configurar el entorno

### 1. Instalar Python

1. Descargar Python 3 de 64 bits desde [python.org](https://www.python.org/downloads/) (Power BI Desktop es de 64 bits).
2. En el instalador marcar **"Add python.exe to PATH"**.
3. Verificar en una terminal (PowerShell o CMD):

```bash
python --version
```

> Si usas Anaconda también funciona: en el paso 3 apunta a la carpeta del entorno de Anaconda.

### 2. Instalar los paquetes

```bash
python -m pip install pandas numpy matplotlib seaborn statsmodels scikit-learn scipy requests
```

o, desde esta carpeta del repositorio:

```bash
python -m pip install -r requirements.txt
```

### 3. Conectar Power BI con Python

1. Power BI Desktop → **Archivo → Opciones y configuración → Opciones → Scripts de Python**.
2. En *Directorios particulares de Python detectados* elegir la instalación (o *Otro* y pegar la ruta, por ejemplo
   `C:\Users\TU_USUARIO\AppData\Local\Programs\Python\Python312`).
3. Aceptar y reiniciar Power BI Desktop.

### 4. Probar que funciona

**Obtener datos → Más… → Script de Python** y pegar:

```python
import pandas as pd
prueba = pd.DataFrame({"x": [1, 2, 3], "y": [10, 20, 30]})
```

Si el navegador muestra la tabla `prueba`, todo está listo.

### 5. Niveles de privacidad (si aparece un error de "Formula.Firewall")

Cuando un script de Python combina datos de varios orígenes, Power Query puede bloquearlo. Solución para trabajo local:
**Archivo → Opciones → Archivo actual → Privacidad → Ignorar los niveles de privacidad**. En entornos corporativos,
asignar el mismo nivel (por ejemplo *Organizacional*) a todos los orígenes.

---

## Fichas de los scripts

Todos los scripts están en [`scripts/`](scripts/) y se probaron con el [modelo de ejemplo](../../datos/README.md).

### Puerta 1 · `01_obtener_datos_csv.py`

**Qué es.** Un script de origen de datos que lee los CSV del modelo de ejemplo y además crea una tabla resumen.

**Sintaxis**

```python
import pandas as pd
nombre_tabla = pd.read_csv(r"C:\ruta\archivo.csv")   # cada DataFrame = una tabla
```

**Cómo funciona.** Power BI ejecuta el script en tu Python local y lista en el Navegador **todos** los `DataFrame` que queden en memoria. Por eso el script borra (`del`) las variables auxiliares.

**Cuándo no funciona**
- Rutas relativas (`datos/ventas.csv`): Power BI ejecuta desde una carpeta temporal. Usa rutas absolutas.
- Paquetes no instalados en el Python que configuraste en Opciones.
- Para actualizar en el servicio de Power BI necesitas una **puerta de enlace en modo personal** con el mismo Python instalado.

**Ejemplo** → [scripts/01_obtener_datos_csv.py](scripts/01_obtener_datos_csv.py)

---

### Puerta 1 · `02_api_trm_datos_abiertos.py`

**Qué es.** Descarga la TRM diaria desde la API de datos abiertos de Colombia (conjunto `32sa-8pi3`) y la deja con una fila por día.

**Sintaxis**

```python
import requests, pandas as pd
datos = pd.DataFrame(requests.get(URL, params={...}, timeout=60).json())
```

**Cómo funciona.** La API Socrata acepta filtros tipo SQL (`$where`, `$order`, `$limit`). Cada TRM tiene una vigencia (desde-hasta), así que el script la expande a todos los días del rango para poder relacionarla con `Calendario[Fecha]` y convertir ventas a dólares:

```dax
Ventas USD = SUMX(Ventas, DIVIDE(Ventas[Monto], RELATED(TRM[TRM])))
```

**Cuándo no funciona**
- Sin internet o si la API cambia nombres de campos.
- Por encima de 1.000 filas sin `$limit` explícito, la API corta el resultado.
- En el servicio, los scripts que llaman a la web requieren puerta de enlace personal.

**Ejemplo** → [scripts/02_api_trm_datos_abiertos.py](scripts/02_api_trm_datos_abiertos.py)

---

### Puerta 2 · `03_limpieza_pandas.py`

**Qué es.** Un paso de Power Query que limpia tipos, crea columnas (días de envío, margen) y marca atípicos con el método IQR.

**Sintaxis**

```python
df = dataset.copy()          # Power BI entrega la tabla actual como `dataset`
...
resultado = df               # el DataFrame que elijas será la nueva tabla
```

**Cómo funciona.** Power Query envía la tabla del paso anterior a Python, ejecuta el script y muestra una tabla con los `DataFrame` resultantes; se expande el que necesitas (columna *Value* → *Table*).

**Cuándo no funciona**
- Tablas muy grandes: Python recibe todo en memoria; lento con millones de filas.
- Tipos de pandas que Power BI no reconoce (`Period`, `Categorical`, `Timedelta`): conviértelos a texto o número.
- Los errores de Python aparecen como "DataSource.Error" sin mucho detalle: prueba el script primero en Jupyter o VS Code con `dataset = pd.read_csv(...)`.

**Ejemplo** → [scripts/03_limpieza_pandas.py](scripts/03_limpieza_pandas.py)

---

### Puerta 2 · `04_segmentacion_rfm.py`

**Qué es.** Segmentación de clientes por **R**ecencia, **F**recuencia y **M**onto, con puntajes de 1 a 5 y segmentos de negocio (Campeones, Leales, En riesgo, Perdidos…).

**Sintaxis**

```python
pd.qcut(serie.rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
```

**Cómo funciona.** Agrupa las ventas por cliente, calcula días desde la última compra, número de compras y total comprado, y los divide en quintiles. La tabla `rfm` se relaciona 1 a 1 con `Clientes[IdCliente]` y el segmento se usa como segmentador.

**Cuándo no funciona**
- `pd.qcut` falla si hay muchos valores repetidos; por eso se usa `rank(method="first")`.
- Los segmentos son relativos al periodo cargado: si filtras años en Power BI, el RFM **no** se recalcula (se calculó al actualizar).

**Ejemplo** → [scripts/04_segmentacion_rfm.py](scripts/04_segmentacion_rfm.py) · En los datos de ejemplo salen 89 *Campeones* y 94 *Perdidos*.

---

### Puerta 2 · `05_regresion_statsmodels.py`

**Qué es.** Regresión por MCO con errores robustos (HC1) que devuelve los coeficientes y el ajuste como **tablas** de Power BI.

**Sintaxis**

```python
import statsmodels.formula.api as smf
modelo = smf.ols("y ~ x1 + x2", data=df).fit(cov_type="HC1")
```

**Cómo funciona.** Estima `ln(Cantidad) ~ ln(Precio) + Descuento + diciembre`. Al estar en logaritmos, el coeficiente de `ln_precio` es una elasticidad. Con los datos de ejemplo da ≈ -0,15 (un 1 % más de precio se asocia con 0,15 % menos unidades), R² ≈ 0,16.

**Cuándo no funciona**
- Valores ≤ 0 en variables con logaritmo: se filtran antes.
- Es un modelo estático: no responde a segmentadores. Si necesitas una pendiente que cambie con los filtros, usa [`LINESTX`](../../dax/categorias/12-estadisticas.md#linestx) en DAX.

**Ejemplo** → [scripts/05_regresion_statsmodels.py](scripts/05_regresion_statsmodels.py)

---

### Puerta 2 · `06_clustering_kmeans.py`

**Qué es.** Agrupamiento de clientes con K-Means, eligiendo el número de grupos con el coeficiente de silueta.

**Sintaxis**

```python
from sklearn.cluster import KMeans
KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(X_estandarizado)
```

**Cómo funciona.** Resume cada cliente (compras, ventas, unidades, ticket), estandariza las variables para que ninguna domine por escala, prueba k = 2…6 y se queda con el de mayor silueta. Devuelve `clusters` (para relacionar con Clientes) y `centroides` (perfil de cada grupo).

**Cuándo no funciona**
- Sin estandarizar, la variable en pesos domina a las demás.
- K-Means supone grupos "redondos" y de tamaño parecido; con atípicos fuertes conviene quitarlos antes.

**Ejemplo** → [scripts/06_clustering_kmeans.py](scripts/06_clustering_kmeans.py)

---

### Puerta 2 · `07_pronostico_holt_winters.py`

**Qué es.** Pronóstico de ventas mensuales a 6 meses con suavizamiento exponencial (tendencia + estacionalidad).

**Sintaxis**

```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing
ExponentialSmoothing(serie, trend="add", seasonal="mul", seasonal_periods=12).fit().forecast(6)
```

**Cómo funciona.** Agrega por mes, ajusta el modelo y entrega una sola tabla `serie` con la columna `Tipo` (Real / Pronóstico) y bandas del 95 %, lista para un gráfico de líneas nativo.

**Cuándo no funciona**
- Con menos de 24 meses no hay suficientes ciclos para estacionalidad (el script la desactiva).
- No incorpora variables externas (precios, campañas); para eso un modelo de regresión o ARIMAX.

**Ejemplo** → [scripts/07_pronostico_holt_winters.py](scripts/07_pronostico_holt_winters.py)

---

### Puerta 3 · Objetos visuales (`visual_01` a `visual_04`)

**Qué es.** Gráficos de matplotlib/seaborn dentro del informe.

**Sintaxis**

```python
# Power BI escribe automáticamente:
# dataset = pandas.DataFrame(Campo1, Campo2, ...)
# dataset = dataset.drop_duplicates()
import matplotlib.pyplot as plt
...
plt.show()      # obligatorio: sin esto no se dibuja nada
```

**Cómo funciona.** Arrastras campos al visual; Power BI arma `dataset` con esos campos **agrupados y sin filas duplicadas** (como una tabla), ejecuta el script y muestra la imagen. Responde a segmentadores y filtros cruzados.

**Cuándo no funciona**
- Más de 150.000 filas: solo usa las primeras 150.000.
- Filas repetidas desaparecen por el agrupamiento: agrega un campo único (por ejemplo `IdVenta`) si necesitas todas.
- No es interactivo (sin tooltips ni clic).
- En el servicio solo funcionan paquetes soportados (matplotlib, numpy, pandas, scikit-learn, scipy, seaborn, statsmodels, entre otros).
- **Se retira en mayo de 2027** (ver aviso arriba).

| Script | Campos a arrastrar | Muestra |
|---|---|---|
| [visual_01_barras_matplotlib.py](scripts/visual_01_barras_matplotlib.py) | `Productos[Categoria]`, `[Ventas Totales]` | Barras ordenadas con etiquetas en millones |
| [visual_02_distribucion_seaborn.py](scripts/visual_02_distribucion_seaborn.py) | `Ventas[IdVenta]`, `Ventas[Monto]`, `Productos[Categoria]` | Histograma + densidad + diagrama de caja |
| [visual_03_correlacion_seaborn.py](scripts/visual_03_correlacion_seaborn.py) | `Ventas[IdVenta]` + columnas numéricas | Mapa de calor de correlaciones |
| [visual_04_regresion_seaborn.py](scripts/visual_04_regresion_seaborn.py) | `Calendario[AñoMes]`, `Clientes[Segmento]`, `[Ventas Totales]`, `[Unidades]` | Dispersión con recta de regresión por segmento |

---

## Probar un script fuera de Power BI

Antes de pegar un script en Power BI, pruébalo en VS Code o Jupyter simulando `dataset`:

```python
import pandas as pd
dataset = pd.read_csv(r"C:\ruta\biblioteca-dax-power-bi\datos\ventas.csv")
exec(open(r"C:\ruta\...\scripts\04_segmentacion_rfm.py", encoding="utf-8").read())
print(rfm.head())
```

## Fuentes

- Microsoft Learn - [Ejecutar scripts de Python en Power BI Desktop](https://learn.microsoft.com/es-es/power-bi/connect-data/desktop-python-scripts)
- Microsoft Learn - [Crear objetos visuales de Python](https://learn.microsoft.com/es-es/power-bi/connect-data/desktop-python-visuals) (incluye el aviso de retiro de mayo de 2027)
- Microsoft Learn - [Paquetes de Python admitidos en el servicio](https://learn.microsoft.com/es-es/power-bi/connect-data/service-python-packages-support)
