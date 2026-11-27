# Agregación

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Resumen una columna completa en un solo número (suma, promedio, conteo, mínimo, máximo). Trabajan sobre las filas visibles en el contexto de filtro actual.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [SUM](#sum) | Suma todos los números de una columna. | Básico | 1, 2 |
| [AVERAGE](#average) | Promedio aritmético de una columna numérica. | Básico | 1, 2, 7 |
| [AVERAGEA](#averagea) | Promedio que también considera valores no numéricos (texto cuenta como 0, VERDADERO como 1). | Intermedio | Complementaria |
| [MIN](#min) | Valor más pequeño de una columna, o el menor entre dos valores. | Básico | 1, 2, 7 |
| [MAX](#max) | Valor más grande de una columna, o el mayor entre dos valores. | Básico | 1, 2, 7 |
| [COUNT](#count) | Cuenta las celdas no vacías de una columna (números, fechas o texto). | Básico | 1, 2 |
| [COUNTA](#counta) | Cuenta celdas no vacías de cualquier tipo, incluidos VERDADERO/FALSO. | Básico | 1 |
| [COUNTROWS](#countrows) | Cuenta las filas de una tabla (física o virtual). | Básico | 1, 2, 8, 10 |
| [COUNTBLANK](#countblank) | Cuenta cuántas celdas vacías tiene una columna. | Básico | 1 |
| [DISTINCTCOUNT](#distinctcount) | Cuenta los valores distintos de una columna. | Básico | 1, 2, 10 |
| [DISTINCTCOUNTNOBLANK](#distinctcountnoblank) | Cuenta valores distintos sin contar el vacío. | Intermedio | Complementaria |
| [PRODUCT](#product) | Multiplica todos los números de una columna. | Intermedio | 6 |
| [APPROXIMATEDISTINCTCOUNT](#approximatedistinctcount) | Conteo de distintos aproximado, mucho más rápido en orígenes DirectQuery grandes. | Avanzado | Complementaria |

## Fichas

### SUM

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2

**Qué es.** Suma todos los números de una columna.

**Sintaxis**

```dax
SUM(<columna>)
```

**Parámetros**

- **columna**: columna numérica de una tabla.

**Cómo funciona.** Toma las filas visibles después de aplicar los filtros del visual y suma la columna. Es un atajo de SUMX(Tabla, Tabla[Columna]).

**Cuándo no funciona**

- Solo acepta una columna, no una expresión: `SUM(Ventas[Cantidad] * Ventas[Precio])` da error → usar SUMX.
- Columnas de texto: error de tipo. Revisar el tipo de dato en Power Query.
- Ignora celdas vacías; si toda la columna está vacía devuelve BLANK, no 0.

**Ejemplo**

```dax
Ventas Totales = SUM(Ventas[Monto])
```

**Resultado.** Total vendido, que se divide automáticamente por categoría, mes, ciudad, etc. según el visual.

**Relacionadas:** [SUMX](08-iteradores.md#sumx) · [CALCULATE](02-filtro.md#calculate) · [AVERAGE](#average)

[↑ volver al índice](#indice)

---

### AVERAGE

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2, 7

**Qué es.** Promedio aritmético de una columna numérica.

**Sintaxis**

```dax
AVERAGE(<columna>)
```

**Parámetros**

- **columna**: columna numérica.

**Cómo funciona.** Suma los valores no vacíos y divide por cuántos no vacíos hay. Los ceros sí cuentan; los BLANK no.

**Cuándo no funciona**

- No es el promedio "por cliente" o "por mes": promedia filas. Para promedio por grupo usar AVERAGEX sobre VALUES(...).
- No acepta expresiones (usar AVERAGEX).

**Ejemplo**

```dax
Precio Promedio = AVERAGE(Ventas[PrecioUnitario])
```

**Resultado.** Precio unitario promedio de las líneas de venta visibles.

**Relacionadas:** [AVERAGEX](08-iteradores.md#averagex) · [AVERAGEA](#averagea) · [MEDIAN](12-estadisticas.md#median)

[↑ volver al índice](#indice)

---

### AVERAGEA

`Agregación` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Promedio que también considera valores no numéricos (texto cuenta como 0, VERDADERO como 1).

**Sintaxis**

```dax
AVERAGEA(<columna>)
```

**Parámetros**

- **columna**: columna de cualquier tipo.

**Cómo funciona.** Convierte lógicos a 1/0 y texto a 0 antes de promediar; BLANK se ignora.

**Cuándo no funciona**

- En columnas numéricas da lo mismo que AVERAGE; solo tiene sentido en columnas mixtas o lógicas.

**Ejemplo**

```dax
% Pedidos Con Descuento = AVERAGEA(Ventas[TieneDescuento])
```

**Resultado.** Si la columna es VERDADERO/FALSO, devuelve la proporción de pedidos con descuento.

**Relacionadas:** [AVERAGE](#average) · [COUNTA](#counta)

[↑ volver al índice](#indice)

---

### MIN

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 1, 2, 7

**Qué es.** Valor más pequeño de una columna, o el menor entre dos valores.

**Sintaxis**

```dax
MIN(<columna>)
MIN(<valor1>, <valor2>)
```

**Parámetros**

- **columna**: numérica, fecha o texto.
- **valor1, valor2**: dos expresiones escalares.

**Cómo funciona.** Devuelve el mínimo de las filas visibles. Con dos argumentos actúa como un "el menor de".

**Cuándo no funciona**

- No acepta expresiones fila a fila (usar MINX).
- Con dos argumentos solo admite exactamente dos valores.

**Ejemplo**

```dax
Primera Venta = MIN(Ventas[Fecha])
```

**Resultado.** Fecha de la primera venta en el contexto (por cliente, por producto...).

**Relacionadas:** [MAX](#max) · [MINX](08-iteradores.md#minx) · [FIRSTDATE](10-inteligencia-tiempo.md#firstdate)

[↑ volver al índice](#indice)

---

### MAX

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 1, 2, 7

**Qué es.** Valor más grande de una columna, o el mayor entre dos valores.

**Sintaxis**

```dax
MAX(<columna>)
MAX(<valor1>, <valor2>)
```

**Parámetros**

- **columna**: numérica, fecha o texto.
- **valor1, valor2**: dos expresiones escalares.

**Cómo funciona.** Devuelve el máximo de las filas visibles. Muy usada para obtener "la última fecha del contexto".

**Cuándo no funciona**

- No acepta expresiones fila a fila (usar MAXX).

**Ejemplo**

```dax
Ventas Acumuladas =
VAR UltimaFecha = MAX(Calendario[Fecha])
RETURN
    CALCULATE([Ventas Totales], Calendario[Fecha] <= UltimaFecha, ALL(Calendario))
```

**Resultado.** Acumulado histórico hasta la fecha de cada celda.

**Relacionadas:** [MIN](#min) · [MAXX](08-iteradores.md#maxx) · [LASTDATE](10-inteligencia-tiempo.md#lastdate)

[↑ volver al índice](#indice)

---

### COUNT

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2

**Qué es.** Cuenta las celdas no vacías de una columna (números, fechas o texto).

**Sintaxis**

```dax
COUNT(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo excepto lógico (para lógicos usar COUNTA).

**Cómo funciona.** Recorre las filas visibles y cuenta las que tienen valor. No cuenta BLANK.

**Cuándo no funciona**

- Cuenta repetidos: si un cliente compró 3 veces, cuenta 3. Para únicos usar DISTINCTCOUNT.
- Si quiere contar filas de la tabla, COUNTROWS es más claro y más rápido.

**Ejemplo**

```dax
Líneas Con Descuento = COUNT(Ventas[Descuento])
```

**Resultado.** Número de líneas que tienen algún valor en Descuento.

**Relacionadas:** [COUNTA](#counta) · [COUNTROWS](#countrows) · [DISTINCTCOUNT](#distinctcount)

[↑ volver al índice](#indice)

---

### COUNTA

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1

**Qué es.** Cuenta celdas no vacías de cualquier tipo, incluidos VERDADERO/FALSO.

**Sintaxis**

```dax
COUNTA(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Igual que COUNT pero también acepta columnas lógicas.

**Cuándo no funciona**

- Una cadena vacía "" sí cuenta (no es BLANK).

**Ejemplo**

```dax
Clientes Con Correo = COUNTA(Clientes[Correo])
```

**Resultado.** Clientes que tienen correo registrado.

**Relacionadas:** [COUNT](#count) · [COUNTBLANK](#countblank)

[↑ volver al índice](#indice)

---

### COUNTROWS

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2, 8, 10

**Qué es.** Cuenta las filas de una tabla (física o virtual).

**Sintaxis**

```dax
COUNTROWS([<tabla>])
```

**Parámetros**

- **tabla**: tabla del modelo o expresión de tabla (FILTER, VALUES...). Si se omite, usa la tabla de inicio de la medida.

**Cómo funciona.** Cuenta las filas visibles en el contexto. Al aceptar tablas virtuales, combina muy bien con FILTER y VALUES para contar cosas que cumplen condiciones.

**Cuándo no funciona**

- Si la tabla está vacía devuelve BLANK, no 0 (usar `+ 0` o COALESCE si se necesita el cero).

**Ejemplo**

```dax
Número de Ventas = COUNTROWS(Ventas)
Ventas Grandes = COUNTROWS(FILTER(Ventas, Ventas[Monto] > 1000000))
```

**Resultado.** Cantidad de transacciones, y cuántas superan el millón.

**Relacionadas:** [COUNT](#count) · [FILTER](02-filtro.md#filter) · [VALUES](02-filtro.md#values)

[↑ volver al índice](#indice)

---

### COUNTBLANK

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1

**Qué es.** Cuenta cuántas celdas vacías tiene una columna.

**Sintaxis**

```dax
COUNTBLANK(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Útil para auditar calidad de datos: cuántos registros llegaron sin un campo.

**Cuándo no funciona**

- Un 0 o una cadena "" no cuentan como vacío.

**Ejemplo**

```dax
Ventas Sin Cliente = COUNTBLANK(Ventas[IdCliente])
```

**Resultado.** Número de ventas a las que les falta el cliente.

**Relacionadas:** [COUNTA](#counta) · [ISBLANK](05-informacion.md#isblank)

[↑ volver al índice](#indice)

---

### DISTINCTCOUNT

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2, 10

**Qué es.** Cuenta los valores distintos de una columna.

**Sintaxis**

```dax
DISTINCTCOUNT(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Cuenta valores únicos visibles. Si hay vacíos, el BLANK cuenta como un valor más.

**Cuándo no funciona**

- Incluye el BLANK como valor distinto; para excluirlo usar DISTINCTCOUNTNOBLANK.
- En tablas muy grandes puede ser lento; ver APPROXIMATEDISTINCTCOUNT en DirectQuery.

**Ejemplo**

```dax
Clientes Activos = DISTINCTCOUNT(Ventas[IdCliente])
```

**Resultado.** Clientes únicos que compraron en el periodo filtrado.

**Relacionadas:** [DISTINCTCOUNTNOBLANK](#distinctcountnoblank) · [COUNTROWS](#countrows) · [VALUES](02-filtro.md#values)

[↑ volver al índice](#indice)

---

### DISTINCTCOUNTNOBLANK

`Agregación` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Cuenta valores distintos sin contar el vacío.

**Sintaxis**

```dax
DISTINCTCOUNTNOBLANK(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Igual a DISTINCTCOUNT pero excluye BLANK del conteo.

**Cuándo no funciona**

- Si la columna nunca tiene vacíos, da lo mismo que DISTINCTCOUNT.

**Ejemplo**

```dax
Vendedores Asignados = DISTINCTCOUNTNOBLANK(Ventas[IdVendedor])
```

**Resultado.** Vendedores únicos, sin contar las ventas sin vendedor.

**Relacionadas:** [DISTINCTCOUNT](#distinctcount)

[↑ volver al índice](#indice)

---

### PRODUCT

`Agregación` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Multiplica todos los números de una columna.

**Sintaxis**

```dax
PRODUCT(<columna>)
```

**Parámetros**

- **columna**: numérica.

**Cómo funciona.** Útil para encadenar factores de crecimiento (1 + tasa) y obtener un crecimiento compuesto.

**Cuándo no funciona**

- Si hay tasas en formato 5 en vez de 0.05 el resultado explota.
- Los BLANK se ignoran.

**Ejemplo**

```dax
Factor Inflación Acumulado = PRODUCT(Inflacion[Factor])   -- Factor = 1 + tasa mensual
```

**Resultado.** Por ejemplo 1.093 = 9.3 % de inflación acumulada en el periodo.

**Relacionadas:** [PRODUCTX](08-iteradores.md#productx) · [GEOMEAN](12-estadisticas.md#geomean)

[↑ volver al índice](#indice)

---

### APPROXIMATEDISTINCTCOUNT

`Agregación` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Conteo de distintos aproximado, mucho más rápido en orígenes DirectQuery grandes.

**Sintaxis**

```dax
APPROXIMATEDISTINCTCOUNT(<columna>)
```

**Parámetros**

- **columna**: columna del origen en DirectQuery.

**Cómo funciona.** Delega en la base de datos un algoritmo aproximado (tipo HyperLogLog); el error suele ser menor a 2 %.

**Cuándo no funciona**

- Solo funciona con orígenes que lo soportan (Azure SQL, Synapse, Databricks...). En modo Importación da lo mismo que DISTINCTCOUNT o no está disponible.

**Ejemplo**

```dax
Usuarios Aprox = APPROXIMATEDISTINCTCOUNT(Eventos[IdUsuario])
```

**Resultado.** Número aproximado de usuarios únicos en millones de eventos.

**Relacionadas:** [DISTINCTCOUNT](#distinctcount)

[↑ volver al índice](#indice)

---

