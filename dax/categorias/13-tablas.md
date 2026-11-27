# Manipulación de tablas

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Crean, transforman, combinan y comparan tablas, físicas (tablas calculadas) o virtuales (dentro de una medida).

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [ADDCOLUMNS](#addcolumns) | Agrega columnas calculadas a una tabla. | Intermedio | 4, 8, 10 |
| [SELECTCOLUMNS](#selectcolumns) | Crea una tabla solo con las columnas que se indiquen (y con los nombres que se elijan). | Intermedio | 8, 10 |
| [SUMMARIZE](#summarize) | Agrupa una tabla por una o más columnas (como GROUP BY). | Avanzado | 8, 10 |
| [SUMMARIZECOLUMNS](#summarizecolumns) | Agrupa y agrega en una sola función; es la que Power BI usa internamente para cada visual. | Avanzado | 8, 10 |
| [GROUPBY](#groupby) | Agrupa y agrega usando CURRENTGROUP(), sin transición de contexto. | Avanzado | 8 |
| [CURRENTGROUP](#currentgroup) | Dentro de GROUPBY, representa las filas del grupo actual. | Avanzado | 8 |
| [CROSSJOIN](#crossjoin) | Producto cartesiano - todas las combinaciones entre las filas de dos o más tablas. | Intermedio | 8 |
| [UNION](#union) | Apila tablas con la misma cantidad de columnas (como UNION ALL de SQL). | Intermedio | 8 |
| [INTERSECT](#intersect) | Filas que aparecen en ambas tablas (identificación de valores comunes). | Intermedio | 8 |
| [EXCEPT](#except) | Filas de la primera tabla que no están en la segunda. | Intermedio | 8 |
| [NATURALINNERJOIN](#naturalinnerjoin) | Une dos tablas por las columnas con el mismo nombre, conservando solo coincidencias (INNER JOIN). | Avanzado | 8 |
| [NATURALLEFTOUTERJOIN](#naturalleftouterjoin) | Une dos tablas conservando todas las filas de la izquierda (LEFT JOIN). | Avanzado | 8 |
| [GENERATE](#generate) | Para cada fila de la tabla 1, evalúa la tabla 2 y combina los resultados (como CROSS APPLY). | Avanzado | 8 |
| [GENERATEALL](#generateall) | Igual que GENERATE, pero conserva las filas de tabla1 aunque tabla2 quede vacía. | Avanzado | Complementaria |
| [GENERATESERIES](#generateseries) | Crea una tabla de una columna [Value] con una serie numérica. | Intermedio | 6, 8 |
| [DATATABLE](#datatable) | Crea una tabla escrita a mano, con nombres y tipos de columna. | Intermedio | 8 |
| [ROW](#row) | Crea una tabla de una sola fila con las columnas indicadas. | Básico | 8, 10 |
| [TOPN](#topn) | Devuelve las primeras N filas de una tabla según una expresión. | Intermedio | 3, 8, 10 |
| [ADDMISSINGITEMS](#addmissingitems) | Agrega a un resultado agrupado las combinaciones sin datos (para mostrar ceros o vacíos). | Avanzado | Complementaria |
| [FILTERS](#filters) | Devuelve los valores filtrados directamente en una columna. | Avanzado | Complementaria |
| [SUBSTITUTEWITHINDEX](#substitutewithindex) | Reemplaza columnas comunes entre dos tablas por un índice numérico. | Avanzado | Complementaria |

## Fichas

### ADDCOLUMNS

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 4, 8, 10

**Qué es.** Agrega columnas calculadas a una tabla.

**Sintaxis**

```dax
ADDCOLUMNS(<tabla>, "<nombre1>", <expresión1> [, "<nombre2>", <expresión2>, ...])
```

**Parámetros**

- **nombre**: entre comillas.
- **expresión**: evaluada en el contexto de fila de cada registro.

**Cómo funciona.** Mantiene todas las columnas originales y suma las nuevas. Si la expresión es una medida, hay transición de contexto.

**Cuándo no funciona**

- Si el nombre ya existe en la tabla, error.
- Usar columnas agregadas con SUMMARIZE (en vez de ADDCOLUMNS) puede dar resultados incorrectos: el patrón recomendado es ADDCOLUMNS(SUMMARIZE(...)).

**Ejemplo**

```dax
Resumen Categorías =
ADDCOLUMNS(
    VALUES(Productos[Categoria]),
    "Ventas", [Ventas Totales],
    "Margen %", [Margen %])
```

**Resultado.** Tabla con una fila por categoría y sus indicadores.

**Relacionadas:** [SELECTCOLUMNS](#selectcolumns) · [SUMMARIZE](#summarize) · [SUMMARIZECOLUMNS](#summarizecolumns)

[↑ volver al índice](#indice)

---

### SELECTCOLUMNS

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8, 10

**Qué es.** Crea una tabla solo con las columnas que se indiquen (y con los nombres que se elijan).

**Sintaxis**

```dax
SELECTCOLUMNS(<tabla>, "<nombre1>", <expresión1> [, ...])
```

**Parámetros**

- **expresión**: columna existente o cálculo.

**Cómo funciona.** Como un SELECT de SQL: proyecta y renombra.

**Cuándo no funciona**

- No elimina duplicados: envolver en DISTINCT si se necesita.

**Ejemplo**

```dax
Lista Clientes = SELECTCOLUMNS(Clientes, "Nombre", Clientes[Cliente], "Ciudad", Clientes[Ciudad])
```

**Resultado.** Tabla de dos columnas renombradas.

**Relacionadas:** [ADDCOLUMNS](#addcolumns) · [DISTINCT](02-filtro.md#distinct)

[↑ volver al índice](#indice)

---

### SUMMARIZE

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8, 10

**Qué es.** Agrupa una tabla por una o más columnas (como GROUP BY).

**Sintaxis**

```dax
SUMMARIZE(<tabla>, <columna_agrupar1> [, <columna_agrupar2>, ...])
```

**Parámetros**

- **columna_agrupar**: pueden ser de tablas relacionadas.

**Cómo funciona.** Devuelve las combinaciones existentes de las columnas. Para agregar métricas, envolver en ADDCOLUMNS.

**Cuándo no funciona**

- Agregar columnas calculadas dentro de SUMMARIZE está desaconsejado (resultados inesperados por el contexto).

**Ejemplo**

```dax
Ventas Ciudad Categoría =
ADDCOLUMNS(
    SUMMARIZE(Ventas, Clientes[Ciudad], Productos[Categoria]),
    "Total", [Ventas Totales])
```

**Resultado.** Una fila por cada combinación ciudad-categoría con ventas.

**Relacionadas:** [SUMMARIZECOLUMNS](#summarizecolumns) · [GROUPBY](#groupby) · [ADDCOLUMNS](#addcolumns)

[↑ volver al índice](#indice)

---

### SUMMARIZECOLUMNS

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Consulta · **Sesión:** 8, 10

**Qué es.** Agrupa y agrega en una sola función; es la que Power BI usa internamente para cada visual.

**Sintaxis**

```dax
SUMMARIZECOLUMNS(<columna_agrupar1> [, ...] [, <filtro>] [, "<nombre>", <expresión>, ...])
```

**Parámetros**

- **filtro**: tablas de filtro (por ejemplo TREATAS o FILTER).

**Cómo funciona.** Elimina automáticamente filas donde todas las expresiones son BLANK. Muy rápida.

**Cuándo no funciona**

- Históricamente no funcionaba dentro de medidas con transición de contexto; en versiones recientes sí, pero sigue siendo mejor en tablas calculadas y consultas.

**Ejemplo**

```dax
EVALUATE
SUMMARIZECOLUMNS(
    Calendario[Año], Productos[Categoria],
    "Ventas", [Ventas Totales])
```

**Resultado.** Lo mismo que vería una matriz Año × Categoría.

**Relacionadas:** [SUMMARIZE](#summarize) · [EVALUATE](16-consultas.md#evaluate) · [TREATAS](07-relaciones.md#treatas)

[↑ volver al índice](#indice)

---

### GROUPBY

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Agrupa y agrega usando CURRENTGROUP(), sin transición de contexto.

**Sintaxis**

```dax
GROUPBY(<tabla>, <columna_agrupar1> [, ...] [, "<nombre>", <iteradorX>(CURRENTGROUP(), <expresión>)])
```

**Parámetros**

- Las agregaciones deben ser iteradores sobre CURRENTGROUP().

**Cómo funciona.** Útil para agrupar tablas virtuales (resultado de otras funciones) donde SUMMARIZE no llega.

**Cuándo no funciona**

- No acepta medidas ni CALCULATE en las agregaciones.

**Ejemplo**

```dax
Máximo por Ciudad =
GROUPBY(Ventas, Clientes[Ciudad], "Venta Máx", MAXX(CURRENTGROUP(), Ventas[Monto]))
```

**Resultado.** La venta más grande de cada ciudad.

**Relacionadas:** [SUMMARIZE](#summarize) · [CURRENTGROUP](#currentgroup)

[↑ volver al índice](#indice)

---

### CURRENTGROUP

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Dentro de GROUPBY, representa las filas del grupo actual.

**Sintaxis**

```dax
CURRENTGROUP()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Se usa como tabla del iterador de agregación.

**Cuándo no funciona**

- Fuera de GROUPBY da error.

**Ejemplo**

```dax
GROUPBY(Ventas, Productos[Categoria], "Unidades", SUMX(CURRENTGROUP(), Ventas[Cantidad]))
```

**Resultado.** Unidades por categoría.

**Relacionadas:** [GROUPBY](#groupby)

[↑ volver al índice](#indice)

---

### CROSSJOIN

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Producto cartesiano - todas las combinaciones entre las filas de dos o más tablas.

**Sintaxis**

```dax
CROSSJOIN(<tabla1>, <tabla2> [, ...])
```

**Parámetros**

- Los nombres de columnas no deben repetirse.

**Cómo funciona.** Si una tabla tiene 10 filas y la otra 12, el resultado tiene 120.

**Cuándo no funciona**

- Con tablas grandes explota en tamaño.
- Columnas con el mismo nombre → error (renombrar con SELECTCOLUMNS).

**Ejemplo**

```dax
Plantilla Metas = CROSSJOIN(VALUES(Vendedores[Vendedor]), VALUES(Calendario[AñoMes]))
```

**Resultado.** Una fila por vendedor y mes para cargar metas.

**Relacionadas:** [GENERATE](#generate) · [NATURALINNERJOIN](#naturalinnerjoin)

[↑ volver al índice](#indice)

---

### UNION

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Apila tablas con la misma cantidad de columnas (como UNION ALL de SQL).

**Sintaxis**

```dax
UNION(<tabla1>, <tabla2> [, ...])
```

**Parámetros**

- Mismo número de columnas; se combinan por posición.

**Cómo funciona.** Conserva duplicados. Los nombres de columna los toma de la primera tabla.

**Cuándo no funciona**

- Si las columnas están en distinto orden, mezcla datos sin avisar.
- Para combinar archivos grandes es mejor "Anexar consultas" en Power Query.

**Ejemplo**

```dax
Ventas Total = UNION(Ventas2024, Ventas2025)
```

**Resultado.** Una sola tabla con ambos años.

**Relacionadas:** [INTERSECT](#intersect) · [EXCEPT](#except) · [DISTINCT](02-filtro.md#distinct)

[↑ volver al índice](#indice)

---

### INTERSECT

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Filas que aparecen en ambas tablas (identificación de valores comunes).

**Sintaxis**

```dax
INTERSECT(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Mismo número de columnas.

**Cómo funciona.** Compara filas completas. El orden de los argumentos importa si hay duplicados.

**Cuándo no funciona**

- Columnas en distinto orden o con distinto tipo → no encuentra coincidencias.

**Ejemplo**

```dax
Clientes Retenidos =
VAR Este = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2025)
VAR Anterior = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2024)
RETURN COUNTROWS(INTERSECT(Este, Anterior))
```

**Resultado.** Clientes que compraron en ambos años.

**Relacionadas:** [EXCEPT](#except) · [UNION](#union)

[↑ volver al índice](#indice)

---

### EXCEPT

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Filas de la primera tabla que no están en la segunda.

**Sintaxis**

```dax
EXCEPT(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Mismo número de columnas.

**Cómo funciona.** Diferencia de conjuntos; el orden importa.

**Cuándo no funciona**

- Invertir los argumentos da un resultado totalmente distinto (nuevos vs. perdidos).

**Ejemplo**

```dax
Clientes Nuevos =
VAR Este = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2025)
VAR Anterior = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2024)
RETURN COUNTROWS(EXCEPT(Este, Anterior))
```

**Resultado.** Clientes que compraron en 2025 pero no en 2024.

**Relacionadas:** [INTERSECT](#intersect) · [UNION](#union)

[↑ volver al índice](#indice)

---

### NATURALINNERJOIN

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Une dos tablas por las columnas con el mismo nombre, conservando solo coincidencias (INNER JOIN).

**Sintaxis**

```dax
NATURALINNERJOIN(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Las columnas de unión deben tener el mismo nombre y tipo, y provenir del mismo linaje o no tener linaje.

**Cómo funciona.** Detecta automáticamente las columnas en común.

**Cuándo no funciona**

- Con dos tablas físicas del modelo sin relación, suele fallar por el linaje: usar SELECTCOLUMNS para "romper" el linaje (por ejemplo `"Id", [Id] + 0`).

**Ejemplo**

```dax
Detalle =
NATURALINNERJOIN(
    SELECTCOLUMNS(Ventas, "IdProducto", Ventas[IdProducto] + 0, "Monto", Ventas[Monto]),
    SELECTCOLUMNS(Productos, "IdProducto", Productos[IdProducto] + 0, "Categoria", Productos[Categoria]))
```

**Resultado.** Tabla de ventas con la categoría, solo para productos existentes.

**Relacionadas:** [NATURALLEFTOUTERJOIN](#naturalleftouterjoin) · [SELECTCOLUMNS](#selectcolumns)

[↑ volver al índice](#indice)

---

### NATURALLEFTOUTERJOIN

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Une dos tablas conservando todas las filas de la izquierda (LEFT JOIN).

**Sintaxis**

```dax
NATURALLEFTOUTERJOIN(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Igual que NATURALINNERJOIN.

**Cómo funciona.** Las filas sin pareja quedan con BLANK en las columnas de la derecha.

**Cuándo no funciona**

- Mismo problema de linaje que NATURALINNERJOIN.

**Ejemplo**

```dax
Ventas Con Categoría =
NATURALLEFTOUTERJOIN(
    SELECTCOLUMNS(Ventas, "IdProducto", Ventas[IdProducto] + 0, "Monto", Ventas[Monto]),
    SELECTCOLUMNS(Productos, "IdProducto", Productos[IdProducto] + 0, "Categoria", Productos[Categoria]))
```

**Resultado.** Todas las ventas, con categoría vacía si el producto no existe.

**Relacionadas:** [NATURALINNERJOIN](#naturalinnerjoin)

[↑ volver al índice](#indice)

---

### GENERATE

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Para cada fila de la tabla 1, evalúa la tabla 2 y combina los resultados (como CROSS APPLY).

**Sintaxis**

```dax
GENERATE(<tabla1>, <tabla2_expr>)
```

**Parámetros**

- **tabla2_expr**: se evalúa en el contexto de cada fila de tabla1.

**Cómo funciona.** Útil para "top N por grupo" o expandir rangos de fechas.

**Cuándo no funciona**

- Las filas de tabla1 cuya tabla2 queda vacía desaparecen (para conservarlas usar GENERATEALL).

**Ejemplo**

```dax
Top 3 por Categoría =
GENERATE(
    VALUES(Productos[Categoria]),
    TOPN(3, CALCULATETABLE(VALUES(Productos[Producto])), [Ventas Totales]))
```

**Resultado.** Los 3 productos más vendidos de cada categoría.

**Relacionadas:** [GENERATEALL](#generateall) · [TOPN](#topn) · [CROSSJOIN](#crossjoin)

[↑ volver al índice](#indice)

---

### GENERATEALL

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** Complementaria

**Qué es.** Igual que GENERATE, pero conserva las filas de tabla1 aunque tabla2 quede vacía.

**Sintaxis**

```dax
GENERATEALL(<tabla1>, <tabla2_expr>)
```

**Parámetros**

- Igual que GENERATE.

**Cómo funciona.** Equivale a OUTER APPLY.

**Cuándo no funciona**

- Puede generar muchas filas con vacíos.

**Ejemplo**

```dax
Todas Categorías Top = GENERATEALL(VALUES(Productos[Categoria]), TOPN(1, CALCULATETABLE(VALUES(Productos[Producto])), [Ventas Totales]))
```

**Resultado.** Cada categoría con su producto top (o vacío).

**Relacionadas:** [GENERATE](#generate)

[↑ volver al índice](#indice)

---

### GENERATESERIES

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 6, 8

**Qué es.** Crea una tabla de una columna [Value] con una serie numérica.

**Sintaxis**

```dax
GENERATESERIES(<inicio>, <fin> [, <incremento>])
```

**Parámetros**

- **incremento**: por defecto 1; puede ser decimal.

**Cómo funciona.** Base de parámetros "¿Y si...?", tablas de amortización y secuencias.

**Cuándo no funciona**

- Incremento ≤ 0 → error. Si inicio > fin devuelve tabla vacía.

**Ejemplo**

```dax
Tabla Amortización =
ADDCOLUMNS(
    GENERATESERIES(1, 24),
    "Cuota",   -PMT(0.015, 24, 10000000),
    "Interés", -IPMT(0.015, [Value], 24, 10000000),
    "Capital", -PPMT(0.015, [Value], 24, 10000000))
```

**Resultado.** Tabla de amortización de 24 cuotas.

**Relacionadas:** [ADDCOLUMNS](#addcolumns) · [PMT](11-financieras.md#pmt) · [CALENDAR](09-fecha-hora.md#calendar)

[↑ volver al índice](#indice)

---

### DATATABLE

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Crea una tabla escrita a mano, con nombres y tipos de columna.

**Sintaxis**

```dax
DATATABLE("<col1>", <TIPO1>, "<col2>", <TIPO2>, { {v1, v2}, {v3, v4} })
```

**Parámetros**

- **TIPO**: `INTEGER`, `DOUBLE`, `STRING`, `BOOLEAN`, `CURRENCY`, `DATETIME`.
- Los valores deben ser constantes.

**Cómo funciona.** Para tablas de parámetros, metas o rangos pequeños.

**Cuándo no funciona**

- No acepta expresiones (como TODAY()), solo constantes.

**Ejemplo**

```dax
Rangos Edad =
DATATABLE("Rango", STRING, "Min", INTEGER, "Max", INTEGER,
    { {"18-25", 18, 25}, {"26-40", 26, 40}, {"41+", 41, 120} })
```

**Resultado.** Tabla de segmentación por edad.

**Relacionadas:** [Constructor de tabla { }](00-fundamentos.md#constructor-de-tabla--) · [ROW](#row)

[↑ volver al índice](#indice)

---

### ROW

`Manipulación de tablas` · **Nivel:** Básico · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Consulta · **Sesión:** 8, 10

**Qué es.** Crea una tabla de una sola fila con las columnas indicadas.

**Sintaxis**

```dax
ROW("<nombre1>", <expresión1> [, "<nombre2>", <expresión2>, ...])
```

**Parámetros**

- **expresión**: escalares (pueden ser medidas).

**Cómo funciona.** Muy usada en DAX Studio para probar medidas.

**Cuándo no funciona**

- Las expresiones deben devolver un solo valor.

**Ejemplo**

```dax
EVALUATE ROW("Ventas", [Ventas Totales], "Clientes", [Clientes Activos])
```

**Resultado.** Una fila con los dos indicadores.

**Relacionadas:** [EVALUATE](16-consultas.md#evaluate) · [DATATABLE](#datatable)

[↑ volver al índice](#indice)

---

### TOPN

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 3, 8, 10

**Qué es.** Devuelve las primeras N filas de una tabla según una expresión.

**Sintaxis**

```dax
TOPN(<n>, <tabla>, <orden_expr1> [, <ASC|DESC> [, ...]])
```

**Parámetros**

- **orden**: DESC (por defecto) para los mayores.

**Cómo funciona.** Si hay empates en el puesto N, devuelve todas las filas empatadas (puede dar más de N).

**Cuándo no funciona**

- Devuelve una tabla, no ordena el visual: el orden visible lo define el visual.

**Ejemplo**

```dax
Ventas Top 5 Productos =
CALCULATE([Ventas Totales], TOPN(5, ALL(Productos[Producto]), [Ventas Totales]))
```

**Resultado.** Ventas sumadas de los 5 productos más vendidos.

**Relacionadas:** [RANKX](08-iteradores.md#rankx) · [GENERATE](#generate) · [CONCATENATEX](03-texto.md#concatenatex)

[↑ volver al índice](#indice)

---

### ADDMISSINGITEMS

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Consulta · **Sesión:** Complementaria

**Qué es.** Agrega a un resultado agrupado las combinaciones sin datos (para mostrar ceros o vacíos).

**Sintaxis**

```dax
ADDMISSINGITEMS(<columna1> [, ...], <tabla_resumen>, <columna_agrupar1> [, ...])
```

**Parámetros**

- **tabla_resumen**: resultado de SUMMARIZECOLUMNS u otra agrupación.

**Cómo funciona.** La usa Power BI cuando se activa "Mostrar elementos sin datos".

**Cuándo no funciona**

- Rara vez se necesita escribirla a mano.

**Ejemplo**

```dax
EVALUATE
ADDMISSINGITEMS(Productos[Categoria],
    SUMMARIZECOLUMNS(Productos[Categoria], "V", [Ventas Totales]),
    Productos[Categoria])
```

**Resultado.** Todas las categorías, incluso sin ventas.

**Relacionadas:** [SUMMARIZECOLUMNS](#summarizecolumns)

[↑ volver al índice](#indice)

---

### FILTERS

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Devuelve los valores filtrados directamente en una columna.

**Sintaxis**

```dax
FILTERS(<columna>)
```

**Parámetros**

- **columna**: columna a inspeccionar.

**Cómo funciona.** Similar a VALUES, pero solo refleja filtros directos (no cruzados).

**Cuándo no funciona**

- Si no hay filtro directo devuelve todos los valores.

**Ejemplo**

```dax
Filtros Ciudad = CONCATENATEX(FILTERS(Clientes[Ciudad]), Clientes[Ciudad], ", ")
```

**Resultado.** Lista de ciudades seleccionadas en el segmentador.

**Relacionadas:** [VALUES](02-filtro.md#values) · [ISFILTERED](02-filtro.md#isfiltered)

[↑ volver al índice](#indice)

---

### SUBSTITUTEWITHINDEX

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** Complementaria

**Qué es.** Reemplaza columnas comunes entre dos tablas por un índice numérico.

**Sintaxis**

```dax
SUBSTITUTEWITHINDEX(<tabla>, "<nombre_índice>", <tabla_índices>, <orden_expr> [, <ASC|DESC>])
```

**Parámetros**

- **tabla_índices**: tabla con los valores a indexar.

**Cómo funciona.** Útil para preparar matrices o datos para gráficos personalizados.

**Cuándo no funciona**

- Las columnas comunes deben tener el mismo nombre.

**Ejemplo**

```dax
SUBSTITUTEWITHINDEX(Ventas, "IdxCat", VALUES(Productos[Categoria]), Productos[Categoria], ASC)
```

**Resultado.** Ventas con un índice numérico de categoría.

**Relacionadas:** [GENERATESERIES](#generateseries)

[↑ volver al índice](#indice)

---

