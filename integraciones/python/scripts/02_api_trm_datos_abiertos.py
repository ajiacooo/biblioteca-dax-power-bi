# =====================================================================
# 02 · Traer datos de una API pública: TRM diaria (datos.gov.co)
# ---------------------------------------------------------------------
# Dónde    : Obtener datos > Script de Python
# Qué hace : consulta la API Socrata del portal de datos abiertos de
#            Colombia (conjunto 32sa-8pi3, TRM histórica) y devuelve una
#            tabla Fecha | TRM lista para relacionar con el calendario.
# Salida   : DataFrame `trm`
# Ojo      : requiere internet y el paquete requests. En el servicio de
#            Power BI, la actualización de scripts de Python exige una
#            puerta de enlace en modo personal.
# =====================================================================
import pandas as pd
import requests

URL = "https://www.datos.gov.co/resource/32sa-8pi3.json"
params = {
    "$select": "valor, vigenciadesde, vigenciahasta",
    "$where": "vigenciadesde >= '2024-01-01T00:00:00'",
    "$order": "vigenciadesde ASC",
    "$limit": 5000,
}
respuesta = requests.get(URL, params=params, timeout=60)
respuesta.raise_for_status()
crudo = pd.DataFrame(respuesta.json())

# Una TRM aplica a un rango de fechas (p. ej. fines de semana): se expande a un valor por día
crudo["valor"] = crudo["valor"].astype(float)
crudo["vigenciadesde"] = pd.to_datetime(crudo["vigenciadesde"]).dt.normalize()
crudo["vigenciahasta"] = pd.to_datetime(crudo["vigenciahasta"]).dt.normalize()

filas = []
for _, r in crudo.iterrows():
    for dia in pd.date_range(r["vigenciadesde"], r["vigenciahasta"], freq="D"):
        filas.append({"Fecha": dia, "TRM": r["valor"]})

trm = pd.DataFrame(filas).drop_duplicates("Fecha", keep="last").sort_values("Fecha").reset_index(drop=True)

del URL, params, respuesta, crudo, filas
