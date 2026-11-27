# Relaciones

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Aprovechan (o modifican) las relaciones del modelo para traer datos de otra tabla, activar relaciones inactivas o cambiar la dirección del filtro.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [RELATED](#related) | Trae un valor de la tabla del lado "uno" de una relación (de la dimensión a la tabla de hechos). | Básico | 3, 8 |
| [RELATEDTABLE](#relatedtable) | Devuelve las filas relacionadas del lado "muchos" (de la dimensión hacia los hechos). | Intermedio | 3 |
| [USERELATIONSHIP](#userelationship) | Activa una relación inactiva solo durante un cálculo. | Avanzado | 3, 4 |
| [CROSSFILTER](#crossfilter) | Cambia la dirección del filtro de una relación (o la desactiva) durante un cálculo. | Avanzado | 3 |
| [TREATAS](#treatas) | Aplica los valores de una tabla como filtro sobre columnas de otra tabla, como si existiera una relación. | Avanzado | 3, 8 |

## Fichas

### RELATED

`Relaciones` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada, Iterador · **Sesión:** 3, 8

**Qué es.** Trae un valor de la tabla del lado "uno" de una relación (de la dimensión a la tabla de hechos).

**Sintaxis**

```dax
RELATED(<columna>)
```

**Parámetros**

- **columna**: columna de la tabla relacionada (lado uno).

**Cómo funciona.** Necesita contexto de fila: en una columna calculada de Ventas, o dentro de un iterador como SUMX(Ventas, ...). Sigue la relación de muchos a uno y devuelve el valor de la fila correspondiente.

**Cuándo no funciona**

- Si no existe relación activa entre las tablas: error "la columna no existe o no tiene relación".
- En dirección contraria (de la dimensión hacia los hechos) no funciona: usar RELATEDTABLE.
- En una medida sin iterador no hay contexto de fila: error.

**Ejemplo**

```dax
-- Columna en Ventas
Categoría = RELATED(Productos[Categoria])

-- Medida con iterador
Ventas a Precio Lista = SUMX(Ventas, Ventas[Cantidad] * RELATED(Productos[Precio]))
```

**Resultado.** La categoría en cada venta; y el valor de las ventas a precio de catálogo.

**Relacionadas:** [RELATEDTABLE](#relatedtable) · [LOOKUPVALUE](02-filtro.md#lookupvalue) · [SUMX](08-iteradores.md#sumx)

[↑ volver al índice](#indice)

---

### RELATEDTABLE

`Relaciones` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Columna calculada, Iterador · **Sesión:** 3

**Qué es.** Devuelve las filas relacionadas del lado "muchos" (de la dimensión hacia los hechos).

**Sintaxis**

```dax
RELATEDTABLE(<tabla>)
```

**Parámetros**

- **tabla**: tabla del lado muchos.

**Cómo funciona.** Equivale a CALCULATETABLE(tabla) con transición de contexto; se combina con COUNTROWS o SUMX.

**Cuándo no funciona**

- Devuelve una tabla: en una columna hay que envolverla en COUNTROWS, SUMX, etc.

**Ejemplo**

```dax
-- Columna en Clientes
Compras del Cliente = COUNTROWS(RELATEDTABLE(Ventas))
Total Comprado = SUMX(RELATEDTABLE(Ventas), Ventas[Monto])
```

**Resultado.** Número de compras y total comprado por cada cliente.

**Relacionadas:** [RELATED](#related) · [COUNTROWS](01-agregacion.md#countrows) · [CALCULATETABLE](02-filtro.md#calculatetable)

[↑ volver al índice](#indice)

---

### USERELATIONSHIP

`Relaciones` · **Nivel:** Avanzado · **Devuelve:** Modificador · **Se usa en:** Medida · **Sesión:** 3, 4

**Qué es.** Activa una relación inactiva solo durante un cálculo.

**Sintaxis**

```dax
CALCULATE(<expresión>, USERELATIONSHIP(<columna1>, <columna2>))
```

**Parámetros**

- **columna1, columna2**: las dos columnas de la relación inactiva (línea punteada en la vista de modelo).

**Cómo funciona.** Un modelo solo puede tener una relación activa entre dos tablas. Si Ventas tiene FechaPedido y FechaEnvio, se activa una y la otra queda inactiva; USERELATIONSHIP la usa temporalmente.

**Cuándo no funciona**

- La relación debe existir en el modelo (aunque esté inactiva); si no existe, error.
- No se puede usar cuando hay seguridad a nivel de fila (RLS) definida en la tabla donde vive la medida.
- Solo dentro de CALCULATE / CALCULATETABLE.

**Ejemplo**

```dax
Ventas por Fecha Envío =
CALCULATE([Ventas Totales], USERELATIONSHIP(Ventas[FechaEnvio], Calendario[Fecha]))
```

**Resultado.** Las ventas ubicadas en el mes en que se enviaron, no en el que se pidieron.

**Relacionadas:** [CALCULATE](02-filtro.md#calculate) · [CROSSFILTER](#crossfilter) · [TREATAS](#treatas)

[↑ volver al índice](#indice)

---

### CROSSFILTER

`Relaciones` · **Nivel:** Avanzado · **Devuelve:** Modificador · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Cambia la dirección del filtro de una relación (o la desactiva) durante un cálculo.

**Sintaxis**

```dax
CALCULATE(<expresión>, CROSSFILTER(<columna1>, <columna2>, <dirección>))
```

**Parámetros**

- **dirección**: `ONEWAY`, `BOTH` o `NONE`.

**Cómo funciona.** Permite filtrado bidireccional solo en la medida que lo necesita, sin activarlo en todo el modelo.

**Cuándo no funciona**

- Activar BOTH puede crear ambigüedad si hay varios caminos entre tablas.

**Ejemplo**

```dax
Productos Comprados por Cliente =
CALCULATE(DISTINCTCOUNT(Productos[IdProducto]),
    CROSSFILTER(Ventas[IdProducto], Productos[IdProducto], BOTH))
```

**Resultado.** Al filtrar un cliente, cuenta solo los productos que ese cliente compró.

**Relacionadas:** [USERELATIONSHIP](#userelationship) · [CALCULATE](02-filtro.md#calculate)

[↑ volver al índice](#indice)

---

### TREATAS

`Relaciones` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 3, 8

**Qué es.** Aplica los valores de una tabla como filtro sobre columnas de otra tabla, como si existiera una relación.

**Sintaxis**

```dax
TREATAS(<expresión_tabla>, <columna1> [, <columna2>, ...])
```

**Parámetros**

- **expresión_tabla**: valores a usar como filtro.
- **columna**: columnas destino (tantas como columnas tenga la tabla).

**Cómo funciona.** Crea una "relación virtual". Útil para tablas de metas o presupuestos con distinta granularidad.

**Cuándo no funciona**

- El número de columnas debe coincidir.
- Si los tipos de datos no coinciden (texto vs número), no filtra nada.

**Ejemplo**

```dax
Meta del Periodo =
CALCULATE(SUM(Metas[Meta]), TREATAS(VALUES(Calendario[AñoMes]), Metas[AñoMes]))
```

**Resultado.** La meta respeta el filtro de fecha aunque Metas no esté relacionada con Calendario.

**Relacionadas:** [USERELATIONSHIP](#userelationship) · [LOOKUPVALUE](02-filtro.md#lookupvalue) · [VALUES](02-filtro.md#values)

[↑ volver al índice](#indice)

---

