# Iteradores (funciones X)

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Recorren una tabla fila por fila, evalúan una expresión en cada fila y luego agregan los resultados. Son la respuesta cuando la agregación simple no alcanza (multiplicar columnas, promediar por grupo, rankings).

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [SUMX](#sumx) | Suma el resultado de una expresión evaluada en cada fila de una tabla. | Intermedio | 3, 4 |
| [AVERAGEX](#averagex) | Promedio de una expresión evaluada por fila. | Intermedio | 3, 5, 10 |
| [MINX](#minx) | Mínimo de una expresión evaluada por fila. | Intermedio | 3 |
| [MAXX](#maxx) | Máximo de una expresión evaluada por fila. | Intermedio | 3 |
| [COUNTX](#countx) | Cuenta las filas donde la expresión da un valor no vacío. | Intermedio | 3 |
| [COUNTAX](#countax) | Como COUNTX, pero también cuenta resultados lógicos y de texto. | Intermedio | Complementaria |
| [PRODUCTX](#productx) | Multiplica el resultado de una expresión evaluada por fila. | Intermedio | 6 |
| [RANKX](#rankx) | Devuelve la posición de un elemento dentro de una lista, según una expresión. | Avanzado | 3, 7 |
| [MEDIANX](#medianx) | Mediana de una expresión evaluada por fila. | Intermedio | 7 |

## Fichas

### SUMX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3, 4

**Qué es.** Suma el resultado de una expresión evaluada en cada fila de una tabla.

**Sintaxis**

```dax
SUMX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla**: tabla o expresión de tabla a recorrer.
- **expresión**: cálculo por fila (puede usar RELATED y medidas).

**Cómo funciona.** Crea un contexto de fila para cada registro, calcula la expresión y suma todo. Si la expresión es una medida, se produce transición de contexto (cada fila se vuelve filtro).

**Cuándo no funciona**

- Iterar tablas de millones de filas con expresiones complejas o medidas puede ser lento.
- Si se pasa una columna en vez de una tabla, error.

**Ejemplo**

```dax
Ventas Calculadas = SUMX(Ventas, Ventas[Cantidad] * Ventas[PrecioUnitario])

Ventas por Mes Positivas =
SUMX(VALUES(Calendario[AñoMes]), MAX([Ventas Totales], 0))
```

**Resultado.** Ingresos línea a línea; y suma mensual sin meses negativos.

**Relacionadas:** [SUM](01-agregacion.md#sum) · [AVERAGEX](#averagex) · [RELATED](07-relaciones.md#related)

[↑ volver al índice](#indice)

---

### AVERAGEX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3, 5, 10

**Qué es.** Promedio de una expresión evaluada por fila.

**Sintaxis**

```dax
AVERAGEX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla**: granularidad del promedio (por fila, por cliente, por mes...).
- **expresión**: valor por fila.

**Cómo funciona.** La tabla define "promedio de qué": AVERAGEX(VALUES(Calendario[Mes]), [Ventas Totales]) es venta promedio mensual.

**Cuándo no funciona**

- Los BLANK no cuentan en el denominador: meses sin ventas no bajan el promedio (puede ser o no lo deseado).

**Ejemplo**

```dax
Venta Promedio Mensual = AVERAGEX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Promedio de las ventas de los meses visibles.

**Relacionadas:** [AVERAGE](01-agregacion.md#average) · [SUMX](#sumx) · [VALUES](02-filtro.md#values)

[↑ volver al índice](#indice)

---

### MINX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Mínimo de una expresión evaluada por fila.

**Sintaxis**

```dax
MINX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla / expresión**: como en SUMX.

**Cómo funciona.** Encuentra el peor mes, el cliente con menor compra, etc.

**Cuándo no funciona**

- Ignora BLANK: si un mes no tuvo ventas no aparece como mínimo.

**Ejemplo**

```dax
Peor Mes = MINX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Ventas del mes más bajo del periodo.

**Relacionadas:** [MIN](01-agregacion.md#min) · [MAXX](#maxx)

[↑ volver al índice](#indice)

---

### MAXX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Máximo de una expresión evaluada por fila.

**Sintaxis**

```dax
MAXX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla / expresión**: como en SUMX.

**Cómo funciona.** Encuentra el mejor valor de un grupo.

**Cuándo no funciona**

- Devuelve el valor, no "quién" lo tuvo; para el nombre combinar con TOPN o CONCATENATEX.

**Ejemplo**

```dax
Mejor Mes = MAXX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Ventas del mes más alto.

**Relacionadas:** [MAX](01-agregacion.md#max) · [MINX](#minx) · [TOPN](13-tablas.md#topn)

[↑ volver al índice](#indice)

---

### COUNTX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Cuenta las filas donde la expresión da un valor no vacío.

**Sintaxis**

```dax
COUNTX(<tabla>, <expresión>)
```

**Parámetros**

- **expresión**: si da BLANK, la fila no cuenta.

**Cómo funciona.** Útil para contar grupos que cumplen algo devolviendo BLANK en los que no.

**Cuándo no funciona**

- FALSO y 0 sí cuentan (no son BLANK). Para contar condiciones es más claro COUNTROWS(FILTER(...)).

**Ejemplo**

```dax
Meses Con Ventas = COUNTX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Meses que tuvieron al menos una venta.

**Relacionadas:** [COUNTROWS](01-agregacion.md#countrows) · [COUNTAX](#countax) · [FILTER](02-filtro.md#filter)

[↑ volver al índice](#indice)

---

### COUNTAX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Como COUNTX, pero también cuenta resultados lógicos y de texto.

**Sintaxis**

```dax
COUNTAX(<tabla>, <expresión>)
```

**Parámetros**

- Igual que COUNTX.

**Cómo funciona.** Cuenta resultados no vacíos de cualquier tipo.

**Cuándo no funciona**

- Cuenta FALSO, así que no sirve para contar condiciones verdaderas.

**Ejemplo**

```dax
Clientes Con Teléfono = COUNTAX(Clientes, Clientes[Telefono])
```

**Resultado.** Clientes con teléfono registrado.

**Relacionadas:** [COUNTX](#countx) · [COUNTA](01-agregacion.md#counta)

[↑ volver al índice](#indice)

---

### PRODUCTX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Multiplica el resultado de una expresión evaluada por fila.

**Sintaxis**

```dax
PRODUCTX(<tabla>, <expresión>)
```

**Parámetros**

- **expresión**: factor por fila.

**Cómo funciona.** Rentabilidad compuesta a partir de retornos periódicos.

**Cuándo no funciona**

- Un solo cero anula todo el producto.

**Ejemplo**

```dax
Retorno Compuesto = PRODUCTX(Retornos, 1 + Retornos[RetornoMensual]) - 1
```

**Resultado.** Rentabilidad acumulada del periodo.

**Relacionadas:** [PRODUCT](01-agregacion.md#product) · [GEOMEANX](12-estadisticas.md#geomeanx)

[↑ volver al índice](#indice)

---

### RANKX

`Iteradores (funciones X)` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 3, 7

**Qué es.** Devuelve la posición de un elemento dentro de una lista, según una expresión.

**Sintaxis**

```dax
RANKX(<tabla>, <expresión> [, <valor> [, <orden> [, <empates>]]])
```

**Parámetros**

- **tabla**: universo contra el que se compara (normalmente ALL(...) o ALLSELECTED(...)).
- **expresión**: lo que se ordena.
- **orden**: `DESC` (por defecto, mayor = 1) o `ASC`.
- **empates**: `SKIP` (1,1,3) o `DENSE` (1,1,2).

**Cómo funciona.** Evalúa la expresión para cada fila del universo, la evalúa para el elemento actual y cuenta cuántos lo superan.

**Cuándo no funciona**

- Si la tabla no usa ALL, cada fila solo se compara consigo misma y todo da 1.
- En el total también da 1 (o un número sin sentido): ocultar con ISINSCOPE o HASONEVALUE.
- Decimales muy parecidos pueden generar empates inesperados; redondear.

**Ejemplo**

```dax
Ranking Producto =
IF(ISINSCOPE(Productos[Producto]),
    RANKX(ALL(Productos[Producto]), [Ventas Totales], , DESC, DENSE))
```

**Resultado.** 1 para el producto más vendido, 2 el siguiente...

**Relacionadas:** [RANK](14-ventana.md#rank) · [TOPN](13-tablas.md#topn) · [ALL](02-filtro.md#all) · [ISINSCOPE](05-informacion.md#isinscope)

[↑ volver al índice](#indice)

---

### MEDIANX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Mediana de una expresión evaluada por fila.

**Sintaxis**

```dax
MEDIANX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla / expresión**: como en SUMX.

**Cómo funciona.** Valor central, robusto ante datos atípicos.

**Cuándo no funciona**

- Ignora BLANK.

**Ejemplo**

```dax
Venta Mediana por Cliente = MEDIANX(VALUES(Clientes[IdCliente]), [Ventas Totales])
```

**Resultado.** La venta del cliente "del medio".

**Relacionadas:** [MEDIAN](12-estadisticas.md#median) · [AVERAGEX](#averagex)

[↑ volver al índice](#indice)

---

