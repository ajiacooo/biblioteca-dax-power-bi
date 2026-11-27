# Excel + Power BI

[← Integraciones](../README.md)

Excel y Power BI se conectan en las dos direcciones:

| Dirección | Cómo | Para qué |
|---|---|---|
| Excel → Power BI | Obtener datos → Libro de Excel | Usar hojas como origen |
| Power BI → Excel | **Analizar en Excel** / Obtener datos de Power BI en Excel | Tablas dinámicas sobre las medidas DAX del modelo publicado |
| Power BI → Excel | Fórmulas de cubo (**VALORCUBO**) | Reportes con formato libre que leen las medidas |
| Power Query ↔ Power Query | Copiar consultas M | Reutilizar la misma limpieza en Excel y Power BI |

---

## 1. Excel como origen: preparar bien el archivo

**Qué es.** Leer un libro de Excel con **Obtener datos → Libro de Excel**.

**Paso a paso**
1. En Excel, convertir cada rango en **Tabla** (Ctrl + T) y darle nombre (*Diseño de tabla → Nombre*).
2. En Power BI, **Obtener datos → Libro de Excel**, elegir las **tablas** (icono de tabla), no las hojas.
3. Revisar tipos en Power Query.

**Cuándo no funciona**
- Celdas combinadas, títulos encima de los datos y totales al final: Power Query los lee como filas basura.
- Hojas en lugar de tablas: si alguien agrega filas fuera del rango, se pierden o se cuelan.
- Archivo abierto y bloqueado por otro usuario en red: la actualización falla.
- Si el archivo está en OneDrive/SharePoint, conectar por la **URL de SharePoint** (no por la ruta de la carpeta sincronizada) para que el servicio actualice sin puerta de enlace.

---

## 2. Analizar en Excel (tablas dinámicas sobre el modelo)

**Qué es.** Una tabla dinámica de Excel conectada en vivo al modelo semántico publicado: usa sus relaciones y **medidas DAX**.

**Paso a paso**
1. Publicar el informe en el servicio de Power BI.
2. En el servicio, en el modelo semántico: **Exportar → Analizar en Excel** (o en Excel: **Datos → Obtener datos → Desde Power Platform → Desde Power BI**).
3. Abrir el archivo descargado y **Habilitar edición / contenido**.
4. Arrastrar medidas a *Valores* y columnas a *Filas* y *Columnas*.

**Cuándo no funciona**
- Requiere licencia Pro/PPU (o capacidad Premium/Fabric) y Excel de escritorio para Windows o Mac actualizado.
- Las columnas numéricas del modelo no se pueden "sumar" en la tabla dinámica: hay que crear **medidas** en DAX.
- Sin conexión a internet no actualiza.

---

## 3. Fórmulas de cubo (reportes con formato libre)

**Qué es.** Funciones de Excel que leen un valor del modelo; permiten armar un reporte celda por celda.
En Excel en español se llaman **VALORCUBO** y **MIEMBROCUBO** (en inglés, CUBEVALUE y CUBEMEMBER).

**Sintaxis**

```excel
=VALORCUBO(conexión; miembro1; miembro2; ...)
=MIEMBROCUBO(conexión; "[Tabla].[Columna].&[valor]")
```

**Cómo funciona.** Lo más fácil: crear una tabla dinámica con *Analizar en Excel* y luego **Analizar tabla dinámica → Herramientas OLAP → Convertir en fórmulas**. Excel reemplaza la tabla por fórmulas como:

```excel
=VALORCUBO("Modelo"; "[Measures].[Ventas Totales]"; "[Calendario].[Año].&[2025]")
=VALORCUBO("Modelo"; "[Measures].[Ventas Totales]"; $A5; C$4)      ' $A5 y C$4 contienen MIEMBROCUBO
```

**Cuándo no funciona**
- El nombre de la conexión (primer argumento) debe coincidir exactamente con el de *Datos → Consultas y conexiones*.
- Con el separador regional de Colombia los argumentos van con `;`.
- Si renombran una medida en Power BI, la fórmula devuelve `#N/A`.

---

## 4. Reutilizar Power Query entre Excel y Power BI

**Qué es.** El lenguaje M es el mismo en ambos programas.

**Paso a paso**
1. En Excel: **Datos → Obtener datos → Iniciar el Editor de Power Query** → seleccionar la consulta → **Editor avanzado** → copiar.
2. En Power BI: **Nueva consulta → Consulta en blanco → Editor avanzado** → pegar.
3. Ajustar solo el paso `Fuente` (en Excel suele ser `Excel.CurrentWorkbook()`, que no existe en Power BI; cambiar por `Excel.Workbook(File.Contents("ruta"))`).

Las funciones de la carpeta [power-query-m](../power-query-m/README.md) funcionan igual en Excel.

## Fuentes

- Microsoft Learn - [Analizar en Excel](https://learn.microsoft.com/es-es/power-bi/collaborate-share/service-analyze-in-excel)
