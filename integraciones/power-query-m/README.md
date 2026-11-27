# Power Query (lenguaje M)

[← Integraciones](../README.md) · Sesión 1 del curso (proceso ETL)

**Qué es.** M es el lenguaje detrás de cada paso de Power Query. Todo lo que haces con clics queda escrito en M
(ver **Inicio → Editor avanzado**). Escribirlo a mano permite crear **funciones reutilizables** que se copian entre
archivos de Power BI y también funcionan en Power Query de **Excel**.

**DAX vs. M en una línea:** M prepara los datos antes de cargarlos (ETL); DAX calcula sobre los datos ya cargados.
Si un cálculo no depende de los filtros del informe, casi siempre es mejor hacerlo en M.

---

## Paso a paso: crear y usar una función personalizada

1. Power Query → **Nuevo origen → Consulta en blanco**.
2. **Editor avanzado** → borrar todo y pegar el código de una función de la carpeta [`funciones/`](funciones/).
3. Renombrar la consulta con el nombre de la función (por ejemplo `fnCalendario`).
4. Usarla:
   - Con parámetros escalares: seleccionarla → escribir los valores → **Invocar** (crea una tabla nueva).
   - Fila por fila: en otra tabla, **Agregar columna → Invocar función personalizada**.
5. **Cerrar y aplicar**.

---

## Fichas de las funciones

### `fnCalendario`

**Qué es.** Genera una tabla calendario completa (año, mes, nombre del mes en español, trimestre, AñoMes, día de la semana, fin de semana).

**Sintaxis**

```m
fnCalendario(#date(2024, 1, 1), #date(2025, 12, 31))
```

**Cómo funciona.** `List.Dates` crea la lista de días y cada `Table.AddColumn` agrega un atributo con su tipo de dato. Es la alternativa en M a [`CALENDAR` + `ADDCOLUMNS`](../../dax/categorias/09-fecha-hora.md#calendar).

**Cuándo no funciona**
- Si `FechaFin` es anterior a `FechaInicio`, `List.Dates` recibe un número negativo y da error.
- Sigue siendo necesario **marcarla como tabla de fechas** en Power BI.

**Ejemplo** → [funciones/fnCalendario.m](funciones/fnCalendario.m)

---

### `fnLimpiarTexto`

**Qué es.** Limpia textos: quita espacios no separables (carácter 160), caracteres de control, espacios dobles, y deja Tipo Título.

**Sintaxis**

```m
Table.TransformColumns(PasoAnterior, {{"Ciudad", fnLimpiarTexto, type text}})
```

**Cómo funciona.** Encadena `Text.Replace`, `Text.Clean`, `Text.Split` + `List.Select` (para quitar vacíos) y `Text.Proper`.

**Cuándo no funciona**
- `Text.Proper` cambia siglas: "UNAL" → "Unal". Quita ese paso si tus datos tienen siglas.
- No quita tildes (no siempre conviene).

**Ejemplo** → [funciones/fnLimpiarTexto.m](funciones/fnLimpiarTexto.m)

---

### `fnApiPaginada`

**Qué es.** Descarga todas las páginas de una API de datos abiertos tipo Socrata (como datos.gov.co) y las une en una tabla.

**Sintaxis**

```m
fnApiPaginada("https://www.datos.gov.co", "resource/32sa-8pi3.json", 1000)   // TRM histórica
```

**Cómo funciona.** `List.Generate` pide páginas de `TamanoPagina` filas aumentando `$offset` hasta que la API devuelve una lista vacía. La URL base fija + `RelativePath` + `Query` permite que el servicio de Power BI la actualice sin puerta de enlace.

**Cuándo no funciona**
- Si se arma la URL completa concatenando texto (`Web.Contents(url & "?$offset=" & ...)`), el servicio la marca como "origen dinámico" y no actualiza.
- APIs con otro esquema de paginación (por `next` o por página) requieren ajustar el generador (ver [Kobo Toolbox](../kobo-toolbox/README.md)).

**Ejemplo** → [funciones/fnApiPaginada.m](funciones/fnApiPaginada.m)

---

### `fnCombinarCarpeta`

**Qué es.** Une todos los CSV de una carpeta en una sola tabla e indica de qué archivo viene cada fila.

**Sintaxis**

```m
fnCombinarCarpeta("C:\Datos\ventas_mensuales")
```

**Cómo funciona.** `Folder.Files` lista los archivos, `Csv.Document` los lee (UTF-8, código 65001) y `Table.ExpandTableColumn` los apila usando las columnas del primer archivo.

**Cuándo no funciona**
- Si los archivos tienen columnas distintas, solo se expanden las del primero.
- Archivos abiertos en Excel o temporales (`~$archivo`) pueden dar error: filtrarlos.

**Ejemplo** → [funciones/fnCombinarCarpeta.m](funciones/fnCombinarCarpeta.m)

---

### Parámetros (rutas y servidores cambiables)

**Qué es.** Valores con nombre que se usan en las consultas, por ejemplo la carpeta de datos.

**Pasos.** **Inicio → Administrar parámetros → Nuevo**: nombre `CarpetaDatos`, tipo *Texto*, valor `C:\...\datos`. En la consulta, reemplazar la ruta escrita por el parámetro:

```m
Fuente = Csv.Document(File.Contents(CarpetaDatos & "\ventas.csv"), [Delimiter = ",", Encoding = 65001])
```

**Cuándo no funciona.** Al publicar, si la ruta es local, el servicio necesita una puerta de enlace con acceso a esa carpeta.

## Fuentes

- Microsoft Learn - [Referencia de funciones de Power Query M](https://learn.microsoft.com/es-es/powerquery-m/power-query-m-function-reference)
- Microsoft Learn - [Funciones personalizadas](https://learn.microsoft.com/es-es/power-query/custom-function)
