# Funciones de ventana

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Funciones modernas para moverse entre filas ordenadas - fila anterior, siguiente, ventana móvil, numeración y ranking - con particiones, como las funciones de ventana de SQL.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [OFFSET](#offset) | Devuelve la fila que está a una distancia dada de la fila actual (anterior, siguiente...). | Avanzado | 5 |
| [WINDOW](#window) | Devuelve un rango de filas (ventana) relativo o absoluto a la fila actual. | Avanzado | 5 |
| [INDEX](#index) | Devuelve la fila en una posición absoluta (primera, última, n-ésima). | Avanzado | Complementaria |
| [RANK](#rank) | Ranking moderno por orden y partición. | Avanzado | 7 |
| [ROWNUMBER](#rownumber) | Numeración consecutiva única por orden y partición. | Avanzado | Complementaria |
| [ORDERBY](#orderby) | Define el orden de las filas dentro de una función de ventana. | Avanzado | 5 |
| [PARTITIONBY](#partitionby) | Divide las filas en grupos donde la función de ventana se reinicia. | Avanzado | 5 |
| [MATCHBY](#matchby) | Indica qué columnas identifican de forma única la fila actual en funciones de ventana. | Avanzado | Complementaria |

## Fichas

### OFFSET

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida, Cálculo visual · **Sesión:** 5

**Qué es.** Devuelve la fila que está a una distancia dada de la fila actual (anterior, siguiente...).

**Sintaxis**

```dax
OFFSET(<delta> [, <relación>] [, ORDERBY(...)] [, <blanks>] [, PARTITIONBY(...)] [, MATCHBY(...)])
```

**Parámetros**

- **delta**: -1 = fila anterior, 1 = siguiente.
- **relación**: tabla sobre la que se mueve (por ejemplo ALLSELECTED(Calendario[AñoMes])).
- **ORDERBY**: orden de las filas.
- **PARTITIONBY**: reinicia por grupo (por ejemplo por año).

**Cómo funciona.** Se usa como filtro de CALCULATE. Funciona con cualquier columna ordenable, no solo fechas.

**Cuándo no funciona**

- Si la relación no incluye la columna del visual, el resultado puede ser vacío o confuso.
- En la primera fila de la partición devuelve vacío (no hay anterior).

**Ejemplo**

```dax
Ventas Mes Previo (OFFSET) =
CALCULATE(
    [Ventas Totales],
    OFFSET(-1, ALLSELECTED(Calendario[AñoMes]), ORDERBY(Calendario[AñoMes], ASC)))
```

**Resultado.** Ventas del mes anterior, en cualquier visual por AñoMes.

**Relacionadas:** [WINDOW](#window) · [INDEX](#index) · [DATEADD](10-inteligencia-tiempo.md#dateadd) · [ORDERBY](#orderby)

[↑ volver al índice](#indice)

---

### WINDOW

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida, Cálculo visual · **Sesión:** 5

**Qué es.** Devuelve un rango de filas (ventana) relativo o absoluto a la fila actual.

**Sintaxis**

```dax
WINDOW(<desde> [, REL|ABS], <hasta> [, REL|ABS] [, <relación>] [, ORDERBY(...)] [, <blanks>] [, PARTITIONBY(...)])
```

**Parámetros**

- **desde / hasta**: posiciones; con REL son relativas a la fila actual, con ABS son absolutas (1 = primera).

**Cómo funciona.** Permite promedios móviles y acumulados sobre cualquier orden.

**Cuándo no funciona**

- Requiere que el orden no tenga empates para un resultado determinístico.

**Ejemplo**

```dax
Acumulado del Año (WINDOW) =
CALCULATE([Ventas Totales],
    WINDOW(1, ABS, 0, REL,
        ALLSELECTED(Calendario[Año], Calendario[AñoMes]),
        ORDERBY(Calendario[AñoMes]),
        PARTITIONBY(Calendario[Año])))
```

**Resultado.** Acumulado que se reinicia cada año.

**Relacionadas:** [OFFSET](#offset) · [DATESINPERIOD](10-inteligencia-tiempo.md#datesinperiod) · [TOTALYTD](10-inteligencia-tiempo.md#totalytd)

[↑ volver al índice](#indice)

---

### INDEX

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Devuelve la fila en una posición absoluta (primera, última, n-ésima).

**Sintaxis**

```dax
INDEX(<posición> [, <relación>] [, ORDERBY(...)] [, <blanks>] [, PARTITIONBY(...)])
```

**Parámetros**

- **posición**: 1 = primera, -1 = última.

**Cómo funciona.** Útil para "mejor mes" o "último mes con datos".

**Cuándo no funciona**

- Si hay empates en el orden, el resultado puede no ser único.

**Ejemplo**

```dax
Mejor Mes Nombre =
MAXX(
    INDEX(1, ALLSELECTED(Calendario[AñoMes]), ORDERBY([Ventas Totales], DESC)),
    Calendario[AñoMes])
```

**Resultado.** El AñoMes con más ventas.

**Relacionadas:** [OFFSET](#offset) · [TOPN](13-tablas.md#topn) · [MAXX](08-iteradores.md#maxx)

[↑ volver al índice](#indice)

---

### RANK

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Cálculo visual · **Sesión:** 7

**Qué es.** Ranking moderno por orden y partición.

**Sintaxis**

```dax
RANK([<empates>] [, <relación>] [, ORDERBY(...)] [, <blanks>] [, PARTITIONBY(...)])
```

**Parámetros**

- **empates**: SKIP (por defecto) o DENSE.

**Cómo funciona.** Similar a RANKX pero con particiones nativas (ranking dentro de cada categoría).

**Cuándo no funciona**

- El ORDERBY debe ir sobre columnas o expresiones de la relación.

**Ejemplo**

```dax
Ranking en Categoría =
RANK(DENSE,
    ALLSELECTED(Productos[Categoria], Productos[Producto]),
    ORDERBY([Ventas Totales], DESC),
    PARTITIONBY(Productos[Categoria]))
```

**Resultado.** 1, 2, 3... dentro de cada categoría.

**Relacionadas:** [RANKX](08-iteradores.md#rankx) · [ROWNUMBER](#rownumber)

[↑ volver al índice](#indice)

---

### ROWNUMBER

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Cálculo visual · **Sesión:** Complementaria

**Qué es.** Numeración consecutiva única por orden y partición.

**Sintaxis**

```dax
ROWNUMBER([<relación>] [, ORDERBY(...)] [, <blanks>] [, PARTITIONBY(...)])
```

**Parámetros**

- Igual que RANK, sin empates.

**Cómo funciona.** Nunca repite números; si hay empates da error a menos que el orden sea único.

**Cuándo no funciona**

- Orden con empates → error "no se puede determinar un orden único".

**Ejemplo**

```dax
Número Fila = ROWNUMBER(ALLSELECTED(Clientes[Cliente]), ORDERBY(Clientes[Cliente]))
```

**Resultado.** 1, 2, 3...

**Relacionadas:** [RANK](#rank)

[↑ volver al índice](#indice)

---

### ORDERBY

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Modificador · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Define el orden de las filas dentro de una función de ventana.

**Sintaxis**

```dax
ORDERBY(<expresión1> [, ASC|DESC] [, <expresión2> [, ASC|DESC]] ...)
```

**Parámetros**

- **expresión**: columna o medida.

**Cómo funciona.** Solo se usa como argumento de OFFSET, WINDOW, INDEX, RANK y ROWNUMBER.

**Cuándo no funciona**

- Fuera de esas funciones da error.

**Ejemplo**

```dax
ORDERBY(Calendario[AñoMes], ASC)
```

**Resultado.** Ordena por mes ascendente.

**Relacionadas:** [PARTITIONBY](#partitionby) · [OFFSET](#offset)

[↑ volver al índice](#indice)

---

### PARTITIONBY

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Modificador · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Divide las filas en grupos donde la función de ventana se reinicia.

**Sintaxis**

```dax
PARTITIONBY(<columna1> [, <columna2>, ...])
```

**Parámetros**

- **columna**: debe estar en la relación.

**Cómo funciona.** Como PARTITION BY en SQL.

**Cuándo no funciona**

- Solo dentro de funciones de ventana.

**Ejemplo**

```dax
PARTITIONBY(Calendario[Año])
```

**Resultado.** El cálculo se reinicia cada año.

**Relacionadas:** [ORDERBY](#orderby) · [MATCHBY](#matchby)

[↑ volver al índice](#indice)

---

### MATCHBY

`Funciones de ventana` · **Nivel:** Avanzado · **Devuelve:** Modificador · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Indica qué columnas identifican de forma única la fila actual en funciones de ventana.

**Sintaxis**

```dax
MATCHBY(<columna1> [, ...])
```

**Parámetros**

- **columna**: llaves de la fila.

**Cómo funciona.** Se necesita cuando DAX no puede deducir la fila actual (tablas sin llave única).

**Cuándo no funciona**

- Solo dentro de funciones de ventana.

**Ejemplo**

```dax
MATCHBY(Ventas[IdVenta])
```

**Resultado.** Identifica cada venta por su Id.

**Relacionadas:** [PARTITIONBY](#partitionby)

[↑ volver al índice](#indice)

---

