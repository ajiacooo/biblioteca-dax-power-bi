"""
API REST de Power BI con Python: listar, actualizar y consultar modelos.
-----------------------------------------------------------------------
Requisitos
  pip install msal requests
  Un registro de aplicación en Microsoft Entra ID (portal.azure.com) con:
    - Tipo: cliente público (Autenticación > "Permitir flujos de clientes públicos" = Sí)
    - Permisos delegados de "Power BI Service": Dataset.ReadWrite.All, Workspace.Read.All
  CLIENT_ID = el "Id. de aplicación (cliente)" de ese registro.

Uso
  python powerbi_api.py
  (la primera vez muestra un código: abrir https://microsoft.com/devicelogin y pegarlo)
"""
import time

import msal
import requests

CLIENT_ID = "00000000-0000-0000-0000-000000000000"   # <- tu registro de aplicación
TENANT = "organizations"                              # o el dominio de tu organización
SCOPES = ["https://analysis.windows.net/powerbi/api/.default"]
API = "https://api.powerbi.com/v1.0/myorg"


def obtener_token() -> str:
    """Inicia sesión con código de dispositivo y devuelve un token de acceso."""
    app = msal.PublicClientApplication(CLIENT_ID, authority=f"https://login.microsoftonline.com/{TENANT}")
    cuentas = app.get_accounts()
    resultado = app.acquire_token_silent(SCOPES, account=cuentas[0]) if cuentas else None
    if not resultado:
        flujo = app.initiate_device_flow(scopes=SCOPES)
        print(flujo["message"])                      # instrucciones para iniciar sesión
        resultado = app.acquire_token_by_device_flow(flujo)
    if "access_token" not in resultado:
        raise RuntimeError(resultado.get("error_description"))
    return resultado["access_token"]


def listar_areas(token: str) -> list[dict]:
    """GET /groups -> áreas de trabajo a las que tienes acceso."""
    r = requests.get(f"{API}/groups", headers={"Authorization": f"Bearer {token}"}, timeout=60)
    r.raise_for_status()
    return r.json()["value"]


def listar_modelos(token: str, area_id: str) -> list[dict]:
    """GET /groups/{id}/datasets -> modelos semánticos del área."""
    r = requests.get(f"{API}/groups/{area_id}/datasets", headers={"Authorization": f"Bearer {token}"}, timeout=60)
    r.raise_for_status()
    return r.json()["value"]


def actualizar_modelo(token: str, area_id: str, modelo_id: str, esperar: bool = True) -> str:
    """POST /refreshes -> lanza una actualización y (opcional) espera a que termine."""
    h = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API}/groups/{area_id}/datasets/{modelo_id}/refreshes", headers=h,
                      json={"notifyOption": "NoNotification"}, timeout=60)
    r.raise_for_status()                              # 202 = aceptada
    if not esperar:
        return "Solicitada"
    while True:
        time.sleep(15)
        historial = requests.get(f"{API}/groups/{area_id}/datasets/{modelo_id}/refreshes?$top=1",
                                 headers=h, timeout=60).json()["value"]
        estado = historial[0]["status"]               # Unknown = en curso, Completed, Failed
        if estado != "Unknown":
            return estado


def consultar_dax(token: str, modelo_id: str, consulta: str) -> list[dict]:
    """POST /executeQueries -> ejecuta una consulta DAX y devuelve las filas."""
    r = requests.post(f"{API}/datasets/{modelo_id}/executeQueries",
                      headers={"Authorization": f"Bearer {token}"},
                      json={"queries": [{"query": consulta}], "serializerSettings": {"includeNulls": True}},
                      timeout=120)
    r.raise_for_status()
    return r.json()["results"][0]["tables"][0]["rows"]


if __name__ == "__main__":
    token = obtener_token()
    for area in listar_areas(token):
        print(f"\nÁrea: {area['name']}  ({area['id']})")
        for modelo in listar_modelos(token, area["id"]):
            print(f"   Modelo: {modelo['name']}  ({modelo['id']})")

    # Ejemplo de consulta DAX (reemplaza el id del modelo)
    # filas = consultar_dax(token, "ID_DEL_MODELO",
    #     'EVALUATE SUMMARIZECOLUMNS(Calendario[Año], "Ventas", [Ventas Totales])')
    # import pandas as pd; print(pd.DataFrame(filas))
