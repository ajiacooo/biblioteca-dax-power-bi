# =====================================================================
# Preparar capas geográficas para Power BI con geopandas
# ---------------------------------------------------------------------
# Qué hace : 1) lee un shapefile/GeoJSON (por ejemplo, departamentos de
#               Colombia del Marco Geoestadístico del DANE),
#            2) lo reproyecta a WGS84 (EPSG:4326) y simplifica la
#               geometría para que el archivo pese poco,
#            3) exporta GeoJSON para el visual "Mapa de formas" (Shape map)
#               y un CSV de centroides (lat/long) para Azure Maps.
# Uso      : python -m pip install geopandas
#            python preparar_mapa_geopandas.py
# =====================================================================
from pathlib import Path

import geopandas as gpd

ENTRADA = Path(r"C:\mapas\MGN_DPTO_POLITICO.shp")   # <- tu capa (shp, gpkg o geojson)
SALIDA = Path(r"C:\mapas\salida")
CODIGO = "DPTO_CCDGO"                                # <- columna con el código (DIVIPOLA)
NOMBRE = "DPTO_CNMBR"                                # <- columna con el nombre
TOLERANCIA = 0.01                                    # grados; más alto = más simple y liviano

SALIDA.mkdir(parents=True, exist_ok=True)
capa = gpd.read_file(ENTRADA).to_crs(epsg=4326)
capa = capa[[CODIGO, NOMBRE, "geometry"]].rename(columns={CODIGO: "Codigo", NOMBRE: "Nombre"})

# Geometría simplificada para el Mapa de formas
simple = capa.copy()
simple["geometry"] = simple.geometry.simplify(TOLERANCIA, preserve_topology=True)
simple.to_file(SALIDA / "departamentos.geojson", driver="GeoJSON")

# Centroides para Azure Maps (se calculan en una proyección métrica y se vuelven a grados)
centros = capa.to_crs(epsg=9377).geometry.centroid.to_crs(epsg=4326)   # 9377 = MAGNA-SIRGAS Origen Nacional
capa.assign(Latitud=centros.y, Longitud=centros.x).drop(columns="geometry") \
    .to_csv(SALIDA / "centroides_departamentos.csv", index=False, encoding="utf-8")

print("Listo:", list(SALIDA.iterdir()))
