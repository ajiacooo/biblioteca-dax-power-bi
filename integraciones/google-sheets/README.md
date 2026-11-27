# Google Sheets + Power BI

[← Integraciones](../README.md)

**Qué es.** Usar una hoja de cálculo de Google (por ejemplo, las respuestas de un Google Forms o un registro que
llena un equipo) como origen de datos de Power BI.

| Camino | Cuándo usarlo |
|---|---|
| **A. Conector Google Sheets** de Power BI | La hoja es privada y tienes cuenta de Google con acceso |
| **B. Enlace de exportación CSV** (script M) | La hoja puede compartirse como "cualquier persona con el enlace" y quieres que se actualice en el servicio sin complicaciones |

---

## Camino A · Conector

1. **Obtener datos → Servicios en línea → Google Sheets**.
2. Pegar la URL completa de la hoja.
3. Iniciar sesión con la cuenta de Google y elegir las pestañas en el Navegador.

**Cuándo no funciona.** Algunas organizaciones bloquean el inicio de sesión de Google desde Power BI; y la actualización programada en el servicio puede pedir volver a iniciar sesión.

---

## Camino B · Exportación CSV · [`google_sheets_csv.m`](google_sheets_csv.m)

**Qué es.** Consulta M que descarga una pestaña de la hoja como CSV usando la URL de exportación de Google.

**Paso a paso**
1. En Google Sheets: **Compartir → Cualquier persona con el enlace → Lector**.
2. Copiar el **ID** de la URL (entre `/d/` y `/edit`) y el **gid** de la pestaña (al final, `#gid=0`).
3. Power BI → **Consulta en blanco → Editor avanzado** → pegar el script y reemplazar `Id` y `Gid`.
4. Autenticación: **Anónimo**.

**Sintaxis clave**

```m
Web.Contents("https://docs.google.com", [
    RelativePath = "spreadsheets/d/" & Id & "/export",
    Query        = [format = "csv", gid = Gid]
])
```

**Cómo funciona.** Google genera el CSV de la pestaña en el momento; `Csv.Document` lo lee en UTF-8 y se promueven encabezados. Al usar URL base fija + `RelativePath`, el servicio de Power BI puede actualizarlo sin puerta de enlace.

**Cuándo no funciona**
- Si la hoja no está compartida por enlace, Google devuelve una página de inicio de sesión (HTML) y Power BI muestra columnas raras.
- Celdas combinadas o filas de título encima de los encabezados.
- Cualquier persona con el enlace puede ver los datos: **no usar con información sensible** (para eso, camino A).

## Fuentes

- Microsoft Learn - [Conector de Google Sheets](https://learn.microsoft.com/es-es/power-query/connectors/google-sheets)
