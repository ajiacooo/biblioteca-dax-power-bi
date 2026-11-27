# Mapas: QGIS (y geopandas) + Power BI

[← Integraciones](../README.md)

**Qué es.** Preparar capas geográficas propias (departamentos, municipios, localidades de Bogotá, zonas de
estudio) en QGIS o con Python, y usarlas en los visuales de mapa de Power BI.

| Visual de Power BI | Qué necesita | Formato del archivo |
|---|---|---|
| **Azure Maps** (burbujas, mapa de calor) | Latitud y longitud por fila, o nombres de lugar | Columnas en la tabla |
| **Azure Maps → capa de referencia** | Polígonos para colorear | GeoJSON |
| **Mapa de formas** (*Shape map*) | Polígonos con un código que coincida con tus datos | TopoJSON |

---

## Ruta A · QGIS (con clics)

1. Cargar la capa (por ejemplo el Marco Geoestadístico Nacional del DANE, nivel departamento o municipio).
2. **Reproyectar a WGS84**: *Vectorial → Herramientas de gestión de datos → Reproyectar capa* → SRC `EPSG:4326`.
3. **Simplificar** para que pese poco: *Vectorial → Herramientas de geometría → Simplificar* (tolerancia 0,005–0,01 grados).
4. Dejar solo las columnas útiles (código DIVIPOLA y nombre): *Propiedades de la capa → Campos*.
5. **Exportar**: clic derecho en la capa → *Exportar → Guardar objetos como…* → formato **GeoJSON**.
6. Para el **Mapa de formas**, convertir a TopoJSON en [mapshaper.org](https://mapshaper.org): arrastrar el GeoJSON → *Export → TopoJSON*.
7. Para **centroides** (burbujas en Azure Maps): *Vectorial → Herramientas de geometría → Centroides*, luego en la calculadora de campos crear `Longitud = $x` y `Latitud = $y`, y exportar como CSV.

## Ruta B · Python con geopandas · [`preparar_mapa_geopandas.py`](preparar_mapa_geopandas.py)

**Qué es.** Script que hace los pasos 2 a 7 en una sola ejecución: reproyecta, simplifica, exporta GeoJSON y un CSV de centroides.

**Sintaxis clave**

```python
capa = gpd.read_file("capa.shp").to_crs(epsg=4326)
capa.geometry.simplify(0.01, preserve_topology=True)
capa.to_crs(epsg=9377).geometry.centroid.to_crs(epsg=4326)   # centroides calculados en metros
```

**Cómo funciona.** Los centroides se calculan en MAGNA-SIRGAS Origen Nacional (EPSG:9377, en metros) y luego se convierten a grados, que es lo correcto para Colombia; calcularlos directamente en grados da una advertencia y un resultado algo desplazado.

**Cuándo no funciona**
- Si la capa no tiene sistema de referencia definido, `to_crs` falla: asignarlo antes con `capa.set_crs(epsg=...)`.
- Tolerancias de simplificación muy altas deforman fronteras o eliminan islas (San Andrés).

---

## En Power BI

**Mapa de formas (Shape map)**
1. Activar el visual (si aparece como vista previa: *Archivo → Opciones → Características en versión preliminar*).
2. Poner en **Ubicación** la columna con el código o nombre (por ejemplo `Departamentos[Codigo]`) y en **Saturación de color** una medida (`[Ventas Totales]`).
3. *Formato → Forma del mapa → Agregar mapa* → cargar el `.json` TopoJSON.
4. En *Ver tipos de mapa* revisar que las claves del archivo coincidan con tus datos.

**Azure Maps**
- Burbujas: arrastrar `Latitud` y `Longitud` (con categoría de datos *Latitud*/*Longitud* en Herramientas de columna).
- Polígonos: *Formato → Capa de referencia* → cargar el GeoJSON.

**Cuándo no funciona**
- Códigos DIVIPOLA como número pierden el cero inicial ("05" → 5, Antioquia): guardarlos como **texto** en ambos lados.
- Nombres con y sin tilde ("Bogotá" vs "Bogota") no coinciden: unir por código, no por nombre.
- Archivos de varios MB hacen lento el informe: simplificar más.

## Fuentes

- Microsoft Learn - [Mapas de formas en Power BI](https://learn.microsoft.com/es-es/power-bi/visuals/desktop-shape-map)
- Microsoft Learn - [Objeto visual de Azure Maps](https://learn.microsoft.com/es-es/azure/azure-maps/power-bi-visual-get-started)
- DANE - [Geoportal (Marco Geoestadístico Nacional)](https://geoportal.dane.gov.co/)
