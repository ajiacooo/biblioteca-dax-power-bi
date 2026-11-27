# Integraciones de Power BI

[← Inicio del repositorio](../README.md)

Instructivos paso a paso, con código replicable, para conectar Power BI con lenguajes de programación y otros programas.
Cada script tiene la misma ficha que las funciones DAX: **qué es, sintaxis, cómo funciona, cuándo no funciona y ejemplo**.

## Lenguajes de programación (sesión 9)

| Integración | Qué se puede hacer | Scripts |
|---|---|---|
| [**Python**](python/README.md) | Obtener datos de APIs, limpieza con pandas, RFM, regresión, K-Means, pronósticos, gráficos con matplotlib/seaborn | 7 de Power Query + 4 visuales |
| [**R**](r/README.md) | Transformación con dplyr, regresión con `lm`, pruebas de hipótesis, gráficos con ggplot2 | 4 de Power Query + 4 visuales |
| [**Fabric · Semantic Link**](fabric-semantic-link/README.md) | Evaluar medidas DAX desde notebooks de Python (la alternativa a los visuales de Python/R que se retiran en 2027) | 1 notebook |

## Herramientas de DAX (sesión 10)

| Integración | Qué se puede hacer | Archivos |
|---|---|---|
| [**DAX Studio**](dax-studio/README.md) | Consultas, pruebas de medidas, rendimiento (Server Timings), tamaño del modelo | 4 consultas `.dax` |
| [**Tabular Editor**](tabular-editor/README.md) | Crear medidas en lote, formatos, grupos de cálculo, diccionario de medidas | 3 scripts C# |

## Orígenes de datos y otros programas

| Integración | Qué se puede hacer | Archivos |
|---|---|---|
| [**Power Query (M)**](power-query-m/README.md) | Funciones reutilizables: calendario, limpieza de texto, APIs paginadas, combinar carpetas | 4 funciones `.m` |
| [**Excel**](excel/README.md) | Excel como origen, Analizar en Excel, fórmulas de cubo, reutilizar Power Query | - |
| [**Bases de datos SQL**](sql/README.md) | PostgreSQL / SQL Server, modelo estrella con vistas, Importar vs. DirectQuery, plegado de consultas | 1 `.sql` + 1 `.m` |
| [**Kobo Toolbox**](kobo-toolbox/README.md) | Tableros de encuestas de campo con la API v2 o exportaciones sincrónicas | 1 `.m` |
| [**Google Sheets**](google-sheets/README.md) | Hojas de Google y respuestas de Google Forms como origen | 1 `.m` |
| [**Mapas (QGIS / geopandas)**](mapas-qgis/README.md) | Capas propias para Mapa de formas y Azure Maps | 1 `.py` |

## Automatización y trabajo en equipo

| Integración | Qué se puede hacer | Archivos |
|---|---|---|
| [**Power Automate**](power-automate/README.md) | Botón en el informe que ejecuta flujos, actualizar al cambiar un archivo, alertas | - |
| [**API REST (Python)**](api-rest/README.md) | Actualizar modelos, consultar DAX desde Python, auditar áreas de trabajo | 1 `.py` |
| [**Git y GitHub (.pbip)**](git-pbip/README.md) | Versionar informes y medidas como texto (TMDL) | `.gitignore` |

## ¿Cuál uso?

- **Necesito traer datos de una API** → primero [Power Query M](power-query-m/README.md#fnapipaginada) (se actualiza en el servicio sin puerta de enlace); si la API es compleja, [Python](python/README.md).
- **Necesito un modelo estadístico o de ML** → [Python](python/README.md) o [R](r/README.md) como paso de Power Query; si el resultado debe cambiar con los filtros, buscar el equivalente DAX ([`LINESTX`](../dax/categorias/12-estadisticas.md#linestx), [`PERCENTILEX.INC`](../dax/categorias/12-estadisticas.md#percentilexinc)…).
- **Necesito un gráfico que Power BI no tiene** → visual de Python/R solo para uso temporal (se retiran en mayo de 2027); a futuro, visuales personalizados de AppSource o notebooks de Fabric.
- **Necesito revisar por qué una medida es lenta** → [DAX Studio](dax-studio/README.md).
- **Necesito crear 30 medidas parecidas** → [Tabular Editor](tabular-editor/README.md) o la vista TMDL.
