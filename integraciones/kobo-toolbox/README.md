# Kobo Toolbox + Power BI

[← Integraciones](../README.md)

**Qué es.** Conectar las respuestas de un formulario de Kobo Toolbox (encuestas de campo) a Power BI para tener
un tablero que se actualiza a medida que llegan respuestas.

Hay dos caminos:

| Camino | Ventaja | Límite |
|---|---|---|
| **A. Exportación sincrónica (CSV/XLSX)** | Configuración con clics, columnas con etiquetas legibles | Hay que crear y guardar una configuración de exportación |
| **B. API v2 con token (script M)** | Todas las respuestas en JSON, paginadas; se controla todo en Power Query | Hay que limpiar nombres de columnas y grupos |

---

## Camino A · Exportación sincrónica

1. En Kobo: proyecto → **Datos → Descargas**, elegir formato (CSV o XLS), opciones (etiquetas, separador de grupos) y **guardar la configuración** de exportación.
2. Copiar el **enlace de exportación sincrónica** que Kobo muestra para esa configuración.
3. Power BI → **Obtener datos → Web** → pegar el enlace.
4. Autenticación: **Básica** con usuario y contraseña de Kobo (o el token, según indique Kobo).
5. Revisar tipos en Power Query y cargar.

**Cuándo no funciona.** Si se borra la configuración de exportación en Kobo, el enlace deja de existir.

---

## Camino B · API v2 con script M · [`kobo_api.m`](kobo_api.m)

**Qué es.** Consulta en Power Query que descarga todas las respuestas de un formulario desde `/api/v2/assets/{uid}/data.json`, página por página.

**Paso a paso**
1. En Kobo: **Configuración de la cuenta → Seguridad → Clave API** y copiar el token.
2. En Power BI: **Inicio → Administrar parámetros → Nuevo** `TokenKobo` (tipo texto) con el token.
3. **Nueva consulta → Consulta en blanco → Editor avanzado**, pegar [`kobo_api.m`](kobo_api.m) y cambiar `Activo` por el uid del formulario (la parte de la URL del proyecto, por ejemplo `aBcD1234EfGh5678`).
4. Si pregunta por credenciales del sitio, elegir **Anónimo** (el token ya va en el encabezado).
5. Expandir columnas anidadas (repeticiones) si las hay y cargar.

**Sintaxis clave**

```m
Web.Contents(Servidor, [
    RelativePath = "api/v2/assets/" & Activo & "/data.json",
    Query        = [start = "0", limit = "1000"],
    Headers      = [Authorization = "Token " & Token]
])
```

**Cómo funciona.** La API devuelve como máximo 1000 registros por solicitud; `List.Generate` aumenta `start` de 1000 en 1000 hasta que no llegan más resultados. Luego limpia los nombres de columnas que Kobo escribe como `grupo/pregunta`.

**Cuándo no funciona**
- Usar `kc.kobotoolbox.org` en lugar de `kf.kobotoolbox.org`: la API v2 vive en el subdominio **kf** (o `eu.kobotoolbox.org` en el servidor europeo).
- Grupos de repetición (`begin_repeat`) llegan como listas anidadas: expandirlas en una tabla aparte.
- El token queda guardado en el `.pbix`: no compartas el archivo con personas que no deban ver los datos; comparte el informe publicado.
- Si dos preguntas en distintos grupos tienen el mismo nombre, la limpieza de nombres crea columnas duplicadas: en ese caso quita el paso `Limpias`.

## Fuentes

- KoboToolbox - [Getting started with the API](https://support.kobotoolbox.org/api)
- KoboToolbox - [Synchronous exports](https://support.kobotoolbox.org/synchronous_exports.html)
- KoboToolbox Community - [Cambios en los límites de `/api/v2/assets/{uid}/data`](https://community.kobotoolbox.org/t/important-changes-to-api-v2-assets-uid-asset-data-result-limits/74610)
