# DAX Studio (y la vista de consultas DAX)

[← Integraciones](../README.md) · Sesión 10 del curso

**Qué es.** Una herramienta gratuita para escribir y ejecutar **consultas** DAX contra un modelo de Power BI,
medir su rendimiento y analizar el tamaño del modelo. Power BI Desktop trae además la **vista de consultas DAX**
(icono de tabla con `DAX` a la izquierda), que permite gran parte de lo mismo sin instalar nada.

| Necesito… | Vista de consultas DAX (Desktop) | DAX Studio |
|---|---|---|
| Probar una medida sin crearla | ✅ | ✅ |
| Pasar medidas probadas al modelo | ✅ "Actualizar modelo" | ❌ (solo lectura) |
| Medir tiempos (motor de fórmulas vs. motor de almacenamiento) | Básico | ✅ *Server Timings* |
| Ver el tamaño de cada columna (VertiPaq Analyzer) | ❌ | ✅ *View Metrics* |
| Exportar resultados grandes a CSV/Excel | Limitado | ✅ |
| Conectarse a modelos publicados (Premium/Fabric) | ❌ | ✅ vía XMLA |

---

## Paso a paso

1. Descargar e instalar desde [daxstudio.org](https://daxstudio.org/) (instalador para todos los usuarios, así aparece en *Herramientas externas* de Power BI).
2. Abrir el `.pbix` en Power BI Desktop.
3. Cinta **Herramientas externas → DAX Studio** (se conecta solo). Otra vía: abrir DAX Studio → *Power BI / SSDT Model* → elegir el archivo abierto.
4. Escribir una consulta que empiece por `EVALUATE` y ejecutar con **F5**.
5. Para medir rendimiento: botón **Server Timings** → ejecutar → revisar pestaña *Server Timings* (duración total, FE = motor de fórmulas, SE = motor de almacenamiento, número de consultas SE).
6. Para el tamaño del modelo: **Advanced → View Metrics** → pestaña *VertiPaq Analyzer* (ordenar columnas por tamaño y cardinalidad).
7. Para exportar: **Output → File** y elegir CSV o Excel antes de ejecutar.
8. Para dar formato legible: **Format Query** (F6), que usa DAX Formatter.

---

## Fichas

### EVALUATE · ejecutar una consulta

**Qué es.** La instrucción que devuelve una tabla en DAX Studio.

**Sintaxis**

```dax
EVALUATE <expresión de tabla>
ORDER BY <columna> [ASC|DESC]
```

**Cómo funciona.** Todo lo que devuelva una tabla sirve: `Productos`, `FILTER(...)`, `SUMMARIZECOLUMNS(...)`, `ROW(...)`, `{ [Medida] }`. Varios `EVALUATE` generan varias pestañas de resultados.

**Cuándo no funciona.** Si la expresión devuelve un escalar (`EVALUATE [Ventas Totales]`) da error: usar `EVALUATE { [Ventas Totales] }`.

**Ejemplo** → [consultas/01_probar_medidas.dax](consultas/01_probar_medidas.dax)

---

### DEFINE MEASURE · probar medidas antes de crearlas

**Qué es.** Medidas que existen solo durante la consulta.

**Sintaxis**

```dax
DEFINE
    MEASURE Tabla[Nombre] = <expresión>
EVALUATE ...
```

**Cómo funciona.** Si la medida ya existe en el modelo, la definición de la consulta la sobrescribe temporalmente; así se comparan dos versiones sin romper el informe.

**Cuándo no funciona.** La tabla indicada (`Tabla[...]`) debe existir en el modelo. En DAX Studio los cambios **no** se guardan en el `.pbix`; en la vista de consultas DAX de Desktop sí, con *Actualizar modelo*.

**Ejemplo** → [consultas/01_probar_medidas.dax](consultas/01_probar_medidas.dax)

---

### Auditoría de calidad

**Qué es.** Una consulta con varias comprobaciones: ventas sin producto o cliente, montos negativos, envíos antes de la venta y rango de fechas del calendario vs. hechos.

**Cómo funciona.** Usa `ROW` con `COUNTROWS(FILTER(...))` y `RELATED` para detectar relaciones rotas.

**Cuándo no funciona.** `RELATED` exige que la relación exista y esté activa.

**Ejemplo** → [consultas/02_auditar_calidad.dax](consultas/02_auditar_calidad.dax)

---

### Server Timings · comparar rendimiento

**Qué es.** Medición del tiempo que tarda una consulta, separando el motor de fórmulas (FE, un solo hilo) y el de almacenamiento (SE, multihilo y con caché).

**Cómo funciona.** Se activa *Server Timings*, se ejecuta y se mira: duración total, % SE vs. FE y número de consultas SE. Regla práctica: más tiempo en FE o muchas consultas SE pequeñas suelen indicar iteradores costosos o `FILTER` sobre tablas completas.

**Cuándo no funciona.** La caché engaña: usar **Clear Cache** (o el modo *Clear cache then run*) antes de cada medición.

**Ejemplo** → [consultas/03_comparar_versiones_medida.dax](consultas/03_comparar_versiones_medida.dax) compara `FILTER(Ventas, …)` contra un filtro de columna con `KEEPFILTERS`.

---

### Documentar el modelo con INFO

**Qué es.** Consultas con `INFO.VIEW.MEASURES()` e `INFO.VIEW.RELATIONSHIPS()` que listan medidas, fórmulas y relaciones.

**Cómo funciona.** Se exporta el resultado a Excel y queda un diccionario de datos del modelo.

**Cuándo no funciona.** En versiones antiguas de Power BI Desktop las funciones `INFO.VIEW` no existen: actualizar Desktop.

**Ejemplo** → [consultas/04_documentar_modelo.dax](consultas/04_documentar_modelo.dax)

---

## DAX Editor (SQLBI)

La guía del curso menciona *DAX Editor* de SQLBI: era una extensión de Visual Studio para editar medidas en un archivo de texto. Hoy está descontinuada y su función la cubren la **vista de consultas DAX** y la **vista TMDL** de Power BI Desktop, además de [Tabular Editor](../tabular-editor/README.md).

## Fuentes

- [DAX Studio - documentación](https://daxstudio.org/docs/intro/)
- Microsoft Learn - [Vista de consultas DAX](https://learn.microsoft.com/es-es/power-bi/transform-model/dax-query-view)
