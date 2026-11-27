# API REST de Power BI (con Python)

[← Integraciones](../README.md)

**Qué es.** Un conjunto de direcciones web (endpoints) para manejar el servicio de Power BI desde código:
listar áreas de trabajo, lanzar actualizaciones, revisar su historial y **ejecutar consultas DAX** sobre un modelo
publicado y recibir el resultado como datos.

**Para qué sirve**
- Actualizar un modelo justo cuando termina un proceso de carga (y no a una hora fija).
- Sacar resultados de medidas DAX hacia Python (pandas) para otro análisis.
- Auditar qué modelos existen y cuándo se actualizaron.

---

## Paso a paso

1. **Registrar una aplicación** en [portal.azure.com](https://portal.azure.com) → *Microsoft Entra ID → Registros de aplicaciones → Nuevo registro*.
2. En **Autenticación**, activar *Permitir flujos de clientes públicos*.
3. En **Permisos de API → Agregar → Power BI Service → Permisos delegados**: `Dataset.ReadWrite.All` y `Workspace.Read.All`.
4. Copiar el **Id. de aplicación (cliente)** en `CLIENT_ID` del script.
5. Instalar dependencias: `python -m pip install msal requests`.
6. Ejecutar `python scripts/powerbi_api.py`, abrir [microsoft.com/devicelogin](https://microsoft.com/devicelogin) y pegar el código que aparece.

> En cuentas institucionales, crear registros de aplicación o conceder permisos puede requerir a un administrador.
> Si no tienes permisos, pide al área de TI que registre la aplicación o usa [Power Automate](../power-automate/README.md), que no requiere registro.

---

## Fichas de las funciones del script

Todas están en [`scripts/powerbi_api.py`](scripts/powerbi_api.py).

### `obtener_token()`

**Qué es.** Inicio de sesión con código de dispositivo (MSAL) que devuelve el token para llamar a la API.

**Sintaxis**

```python
app = msal.PublicClientApplication(CLIENT_ID, authority="https://login.microsoftonline.com/organizations")
flujo = app.initiate_device_flow(scopes=["https://analysis.windows.net/powerbi/api/.default"])
token = app.acquire_token_by_device_flow(flujo)["access_token"]
```

**Cómo funciona.** Muestra un código, tú inicias sesión en el navegador con tu cuenta y MSAL recibe el token (válido ~1 hora).

**Cuándo no funciona.** Error `AADSTS7000218`: falta activar *flujos de clientes públicos*. Error de consentimiento: el administrador no ha aprobado los permisos.

---

### `actualizar_modelo(token, area_id, modelo_id)`

**Qué es.** Lanza una actualización del modelo semántico y espera el resultado.

**Sintaxis**

```http
POST https://api.powerbi.com/v1.0/myorg/groups/{area_id}/datasets/{modelo_id}/refreshes
```

**Cómo funciona.** La API responde `202` (aceptada) y la actualización corre en segundo plano; el script consulta el historial cada 15 s hasta que el estado deja de ser `Unknown`.

**Cuándo no funciona**
- Con licencia Pro hay un máximo de **8 actualizaciones al día** por modelo (48 en Premium/Fabric).
- Si el modelo usa orígenes locales sin puerta de enlace configurada, la actualización termina en `Failed`.

---

### `consultar_dax(token, modelo_id, consulta)`

**Qué es.** Ejecuta una consulta DAX (`EVALUATE ...`) sobre un modelo publicado y devuelve filas.

**Sintaxis**

```http
POST https://api.powerbi.com/v1.0/myorg/datasets/{modelo_id}/executeQueries
{ "queries": [ { "query": "EVALUATE ..." } ] }
```

**Cómo funciona.** El resultado llega como lista de diccionarios; `pd.DataFrame(filas)` lo vuelve tabla. Los nombres de columna llegan como `Calendario[Año]` o `[Ventas]`.

**Cuándo no funciona**
- Máximo 100.000 filas o 1.000.000 de valores por consulta.
- El administrador del inquilino debe tener habilitada la opción *API de ejecución de consultas de modelo semántico*.
- No funciona con modelos que usan seguridad RLS en ciertos escenarios de entidad de servicio.

**Ejemplo**

```python
filas = consultar_dax(token, "ID_DEL_MODELO",
    'EVALUATE SUMMARIZECOLUMNS(Calendario[Año], "Ventas", [Ventas Totales])')
```

## Fuentes

- Microsoft Learn - [API REST de Power BI](https://learn.microsoft.com/es-es/rest/api/power-bi/)
- Microsoft Learn - [Datasets - Execute Queries](https://learn.microsoft.com/es-es/rest/api/power-bi/datasets/execute-queries)
- [MSAL para Python](https://learn.microsoft.com/es-es/entra/msal/python/)
