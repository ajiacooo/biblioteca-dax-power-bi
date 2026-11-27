# R + Power BI

[← Integraciones](../README.md) · Sesión 9 del curso

R entra a Power BI por las mismas **tres puertas** que Python:

| Puerta | Dónde está | Qué recibe | Qué devuelve | Úsala para |
|---|---|---|---|---|
| **1. Origen de datos** | Obtener datos → Más… → *Script de R* | Nada | Cada `data.frame` = una tabla | Leer archivos o fuentes con paquetes de R |
| **2. Paso de Power Query** | Transformar → *Ejecutar script de R* | `dataset` | El `data.frame` que elijas | Modelos (`lm`, `glm`), pruebas de hipótesis, `dplyr` |
| **3. Objeto visual** | Visualizaciones → *Objeto visual de R* | `dataset` | Un gráfico (`print(p)`) | `ggplot2` y gráficos estadísticos |

> ⚠️ **Los objetos visuales de R y Python se retiran en mayo de 2027** (dejan de funcionar en el servicio y salen
> de las versiones nuevas de Desktop). **Los scripts de R en Power Query (puertas 1 y 2) no se ven afectados.**

---

## Paso a paso: configurar el entorno

### 1. Instalar R (y opcionalmente RStudio)

1. Descargar R para Windows desde [CRAN](https://cran.r-project.org/bin/windows/base/) e instalarlo con las opciones por defecto (64 bits).
2. *(Opcional)* Instalar [RStudio Desktop](https://posit.co/download/rstudio-desktop/) para probar los scripts antes de llevarlos a Power BI.

### 2. Instalar los paquetes

Abrir R o RStudio y ejecutar:

```r
install.packages(c("ggplot2", "dplyr"))
```

> Los paquetes deben instalarse en la **misma** instalación de R que use Power BI.

### 3. Conectar Power BI con R

1. **Archivo → Opciones y configuración → Opciones → Scripts de R**.
2. En *Directorios particulares de R detectados* elegir la versión instalada (por ejemplo `C:\Program Files\R\R-4.4.1`).
3. *(Opcional)* En *IDE de R detectados* elegir RStudio: así el botón ↗ del editor de visuales abre el script con los datos cargados.
4. Aceptar y reiniciar Power BI Desktop.

### 4. Probar que funciona

**Obtener datos → Más… → Script de R**:

```r
prueba <- data.frame(x = 1:3, y = c(10, 20, 30))
```

Si aparece la tabla `prueba` en el Navegador, todo está listo.

### 5. Errores frecuentes de la configuración

- **"No se encontró ninguna instalación de R"**: revisar la ruta del paso 3.
- **"there is no package called 'ggplot2'"**: el paquete se instaló en otra versión de R, o sin permisos de administrador. Instalar abriendo R como administrador.
- **Tildes raras** (`categor<U+00ED>a`) en títulos: guardar el script en UTF-8 o escribir sin tildes en los textos del gráfico.
- **Formula.Firewall** al combinar orígenes: *Opciones → Archivo actual → Privacidad → Ignorar los niveles de privacidad* (solo en trabajo local).

---

## Fichas de los scripts

Todos los scripts están en [`scripts/`](scripts/) y se probaron con el [modelo de ejemplo](../../datos/README.md).

### Puerta 1 · `01_obtener_datos.R`

**Qué es.** Origen de datos que lee los CSV con R base y crea una tabla resumen por categoría.

**Sintaxis**

```r
nombre_tabla <- read.csv("C:/ruta/archivo.csv", encoding = "UTF-8")
```

**Cómo funciona.** Power BI ejecuta el script en tu R local y muestra en el Navegador todos los `data.frame` resultantes. `rm()` elimina las variables que no deben aparecer.

**Cuándo no funciona**
- Rutas con `\` simples: en R se escribe `/` o `\\`.
- Rutas relativas: usar rutas absolutas.
- Actualización en el servicio: requiere **puerta de enlace en modo personal** con R instalado.

**Ejemplo** → [scripts/01_obtener_datos.R](scripts/01_obtener_datos.R)

---

### Puerta 2 · `02_transformar_dplyr.R`

**Qué es.** Paso de Power Query que resume ventas por cliente y mes, y calcula variación y promedio móvil con `dplyr`.

**Sintaxis**

```r
library(dplyr)
resultado <- dataset %>% group_by(...) %>% summarise(...) %>% mutate(...) %>% as.data.frame()
```

**Cómo funciona.** `dataset` es la tabla del paso anterior; `lag()` trae el valor del periodo previo del mismo cliente (equivalente a `OFFSET` o `PREVIOUS` en DAX). Al final se convierte a `data.frame` normal porque Power BI no lee bien los `tibble` agrupados.

**Cuándo no funciona**
- Si no se hace `ungroup()` y `as.data.frame()`, Power BI puede no reconocer la salida.
- Operadores lógicos: en R `!` tiene menor precedencia que `+`; por eso `(!is.na(x))` va entre paréntesis.

**Ejemplo** → [scripts/02_transformar_dplyr.R](scripts/02_transformar_dplyr.R)

---

### Puerta 2 · `03_regresion_lm.R`

**Qué es.** Regresión lineal con `lm()` que devuelve coeficientes e indicadores de ajuste como tablas.

**Sintaxis**

```r
modelo <- lm(y ~ x1 + x2, data = df)
summary(modelo)$coefficients   # matriz: estimación, error, t, p
confint(modelo)                # intervalos del 95 %
```

**Cómo funciona.** Estima `log(Cantidad) ~ log(Precio) + Descuento + Diciembre`; el coeficiente del precio es una elasticidad (≈ -0,15 con los datos de ejemplo, igual que en la versión de [Python](../python/README.md)). Las tablas `coeficientes` y `ajuste` se muestran con visuales nativos de tabla o tarjeta.

**Cuándo no funciona**
- `log()` de ceros o negativos → `-Inf`/`NaN`: se filtran antes.
- Es estático: no cambia con segmentadores (para eso [`LINESTX`](../../dax/categorias/12-estadisticas.md#linestx)).

**Ejemplo** → [scripts/03_regresion_lm.R](scripts/03_regresion_lm.R)

---

### Puerta 2 · `04_pruebas_estadisticas.R`

**Qué es.** Cuatro pruebas de hipótesis resumidas en una sola tabla con su conclusión al 5 %.

**Sintaxis**

```r
t.test(y ~ grupo, data = df)            # t de Welch
summary(aov(y ~ factor, data = df))     # ANOVA
chisq.test(table(df$a, df$b))           # independencia
shapiro.test(x)                         # normalidad (máx. 5000 datos)
```

**Cómo funciona.** Recibe una tabla con monto, segmento, ciudad y categoría (se arma en Power Query con *Combinar consultas*), corre las pruebas y devuelve estadístico y valor p. Con los datos de ejemplo, solo Shapiro-Wilk rechaza H0: el monto **no** es normal.

**Cuándo no funciona**
- `shapiro.test` falla con más de 5000 observaciones (el script toma una muestra).
- `t.test` con fórmula exige exactamente dos grupos (por eso se filtra Persona y Empresa).
- Chi-cuadrado avisa si hay celdas con frecuencia esperada < 5.

**Ejemplo** → [scripts/04_pruebas_estadisticas.R](scripts/04_pruebas_estadisticas.R)

---

### Puerta 3 · Objetos visuales con `ggplot2`

**Qué es.** Gráficos de `ggplot2` dentro del informe.

**Sintaxis**

```r
# Power BI escribe automáticamente:
# dataset <- data.frame(Campo1, Campo2, ...)
# dataset <- unique(dataset)
library(ggplot2)
p <- ggplot(dataset, aes(x = ..., y = ...)) + geom_...()
print(p)        # obligatorio
```

**Cómo funciona.** Los campos que arrastras forman `dataset` (agrupado y sin duplicados). El gráfico se redibuja con cada filtro o segmentador, pero es una imagen estática.

**Cuándo no funciona**
- Sin `print(p)` el visual queda en blanco.
- Más de 150.000 filas: solo se usan las primeras.
- Filas repetidas se eliminan: incluir un campo único (por ejemplo `IdVenta`) si se necesitan todas.
- En el servicio solo funcionan los paquetes de R admitidos (ggplot2 y dplyr sí lo están).
- **Se retira en mayo de 2027.**

| Script | Campos a arrastrar | Muestra |
|---|---|---|
| [visual_01_ggplot_barras.R](scripts/visual_01_ggplot_barras.R) | `Clientes[Ciudad]`, `Productos[Categoria]`, `[Ventas Totales]` | Barras apiladas al 100 % |
| [visual_02_ggplot_densidad.R](scripts/visual_02_ggplot_densidad.R) | `Ventas[IdVenta]`, `Ventas[Monto]`, `Clientes[Segmento]` | Densidades por segmento en escala log |
| [visual_03_ggplot_dispersion.R](scripts/visual_03_ggplot_dispersion.R) | `Productos[Producto]`, `Productos[Precio]`, `[Unidades]` | Dispersión con recta MCO e intervalo |
| [visual_04_ggplot_serie.R](scripts/visual_04_ggplot_serie.R) | `Calendario[Fecha]`, `[Ventas Totales]` | Serie semanal con tendencia LOESS |

---

## Python o R: ¿cuál uso?

| Si necesitas… | Mejor opción |
|---|---|
| Pruebas estadísticas clásicas y econometría con salida estándar | R (`lm`, `t.test`, `aov`) |
| Machine learning (clustering, clasificación) | Python (`scikit-learn`) |
| Consumir APIs web y limpiar JSON | Python (`requests`, `pandas`) |
| Gráficos estadísticos con poco código | R (`ggplot2`) |
| Que funcione igual después de mayo de 2027 | Cualquiera de los dos **en Power Query**, y visuales nativos de Power BI |

## Fuentes

- Microsoft Learn - [Ejecutar scripts de R en Power BI Desktop](https://learn.microsoft.com/es-es/power-bi/connect-data/desktop-r-scripts)
- Microsoft Learn - [Crear objetos visuales de R](https://learn.microsoft.com/es-es/power-bi/create-reports/desktop-r-visuals)
- Microsoft Learn - [Paquetes de R admitidos en el servicio](https://learn.microsoft.com/es-es/power-bi/connect-data/service-r-packages-support)
