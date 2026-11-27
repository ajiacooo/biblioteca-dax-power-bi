# Cálculos visuales

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Funciones que solo existen dentro de un cálculo visual (botón "Nuevo cálculo" en un visual). Operan sobre la cuadrícula del visual, no sobre el modelo, y simplifican acumulados, promedios móviles y comparaciones.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [RUNNINGSUM](#runningsum) | Suma acumulada a lo largo de un eje del visual. | Intermedio | 5 |
| [MOVINGAVERAGE](#movingaverage) | Promedio móvil de n elementos en el eje del visual. | Intermedio | 5 |
| [PREVIOUS](#previous) | Valor de la fila anterior en el visual. | Intermedio | 5 |
| [NEXT](#next) | Valor de la fila siguiente en el visual. | Intermedio | Complementaria |
| [FIRST](#first) | Valor de la primera fila del eje. | Intermedio | Complementaria |
| [LAST](#last) | Valor de la última fila del eje. | Intermedio | Complementaria |
| [COLLAPSE](#collapse) | Evalúa una expresión en el nivel padre de la jerarquía del visual. | Avanzado | Complementaria |
| [COLLAPSEALL](#collapseall) | Evalúa una expresión en el total general del eje. | Avanzado | Complementaria |
| [EXPAND](#expand) | Evalúa una expresión en el nivel hijo (más detallado) y la agrega. | Avanzado | Complementaria |
| [LOOKUP](#lookup) | Busca el valor de una expresión en otra celda de la cuadrícula del visual. | Avanzado | Complementaria |

## Fichas

### RUNNINGSUM

`Cálculos visuales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** 5

**Qué es.** Suma acumulada a lo largo de un eje del visual.

**Sintaxis**

```dax
RUNNINGSUM(<columna> [, <eje>] [, <blanks>] [, <reset>])
```

**Parámetros**

- **columna**: un campo del visual (por ejemplo [Ventas Totales]).
- **eje**: ROWS (por defecto), COLUMNS, ROWS COLUMNS, COLUMNS ROWS.
- **reset**: HIGHESTPARENT, LOWESTPARENT o un número de nivel para reiniciar.

**Cómo funciona.** Recorre las filas del visual en el orden mostrado y va sumando.

**Cuándo no funciona**

- No se puede reutilizar en otros visuales (vive solo en ese visual).
- Si se ordena el visual por otra columna, el acumulado cambia.

**Ejemplo**

```dax
Acumulado = RUNNINGSUM([Ventas Totales])
Acumulado por Año = RUNNINGSUM([Ventas Totales], HIGHESTPARENT)
```

**Resultado.** Acumulado continuo y acumulado que se reinicia en cada año de la jerarquía.

**Relacionadas:** [MOVINGAVERAGE](#movingaverage) · [TOTALYTD](10-inteligencia-tiempo.md#totalytd) · [WINDOW](14-ventana.md#window)

[↑ volver al índice](#indice)

---

### MOVINGAVERAGE

`Cálculos visuales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** 5

**Qué es.** Promedio móvil de n elementos en el eje del visual.

**Sintaxis**

```dax
MOVINGAVERAGE(<columna>, <tamaño_ventana> [, <incluir_actual>] [, <eje>] [, <blanks>] [, <reset>])
```

**Parámetros**

- **tamaño_ventana**: número de filas.
- **incluir_actual**: VERDADERO por defecto.

**Cómo funciona.** Suaviza series de tiempo para ver tendencia.

**Cuándo no funciona**

- Las primeras filas promedian menos elementos (no hay suficientes anteriores).

**Ejemplo**

```dax
Promedio Móvil 3 = MOVINGAVERAGE([Ventas Totales], 3)
```

**Resultado.** Promedio de los últimos 3 meses visibles.

**Relacionadas:** [RUNNINGSUM](#runningsum) · [DATESINPERIOD](10-inteligencia-tiempo.md#datesinperiod)

[↑ volver al índice](#indice)

---

### PREVIOUS

`Cálculos visuales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** 5

**Qué es.** Valor de la fila anterior en el visual.

**Sintaxis**

```dax
PREVIOUS(<columna> [, <pasos>] [, <eje>] [, <blanks>] [, <reset>])
```

**Parámetros**

- **pasos**: por defecto 1.

**Cómo funciona.** Variaciones período a período sin escribir inteligencia de tiempo.

**Cuándo no funciona**

- En la primera fila devuelve vacío.

**Ejemplo**

```dax
Variación vs Anterior = [Ventas Totales] - PREVIOUS([Ventas Totales])
```

**Resultado.** Cambio respecto a la fila anterior.

**Relacionadas:** [NEXT](#next) · [OFFSET](14-ventana.md#offset)

[↑ volver al índice](#indice)

---

### NEXT

`Cálculos visuales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** Complementaria

**Qué es.** Valor de la fila siguiente en el visual.

**Sintaxis**

```dax
NEXT(<columna> [, <pasos>] [, <eje>] [, <blanks>] [, <reset>])
```

**Parámetros**

- **pasos**: por defecto 1.

**Cómo funciona.** Contrapartida de PREVIOUS.

**Cuándo no funciona**

- En la última fila devuelve vacío.

**Ejemplo**

```dax
Siguiente = NEXT([Ventas Totales])
```

**Resultado.** Valor de la siguiente fila.

**Relacionadas:** [PREVIOUS](#previous)

[↑ volver al índice](#indice)

---

### FIRST

`Cálculos visuales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** Complementaria

**Qué es.** Valor de la primera fila del eje.

**Sintaxis**

```dax
FIRST(<columna> [, <eje>] [, <blanks>] [, <reset>])
```

**Parámetros**

- **reset**: para reiniciar por nivel.

**Cómo funciona.** Útil para índices base 100.

**Cuándo no funciona**

- Depende del orden del visual.

**Ejemplo**

```dax
Índice Base 100 = DIVIDE([Ventas Totales], FIRST([Ventas Totales])) * 100
```

**Resultado.** 100 en el primer mes y la evolución relativa después.

**Relacionadas:** [LAST](#last)

[↑ volver al índice](#indice)

---

### LAST

`Cálculos visuales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** Complementaria

**Qué es.** Valor de la última fila del eje.

**Sintaxis**

```dax
LAST(<columna> [, <eje>] [, <blanks>] [, <reset>])
```

**Parámetros**

- Igual que FIRST.

**Cómo funciona.** Comparar cada fila con el último valor.

**Cuándo no funciona**

- Depende del orden del visual.

**Ejemplo**

```dax
vs Último = [Ventas Totales] - LAST([Ventas Totales])
```

**Resultado.** Diferencia contra el último periodo visible.

**Relacionadas:** [FIRST](#first)

[↑ volver al índice](#indice)

---

### COLLAPSE

`Cálculos visuales` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** Complementaria

**Qué es.** Evalúa una expresión en el nivel padre de la jerarquía del visual.

**Sintaxis**

```dax
COLLAPSE(<expresión>, <eje> [, <niveles>])
```

**Parámetros**

- **niveles**: cuántos niveles subir. COLLAPSEALL sube hasta el total.

**Cómo funciona.** Porcentaje del padre en una matriz sin ALL ni ISINSCOPE.

**Cuándo no funciona**

- Solo en cálculos visuales.

**Ejemplo**

```dax
% del Padre = DIVIDE([Ventas Totales], COLLAPSE([Ventas Totales], ROWS))
% del Total = DIVIDE([Ventas Totales], COLLAPSEALL([Ventas Totales], ROWS))
```

**Resultado.** Participación de cada fila sobre su padre y sobre el total.

**Relacionadas:** [COLLAPSEALL](#collapseall) · [EXPAND](#expand) · [ISINSCOPE](05-informacion.md#isinscope)

[↑ volver al índice](#indice)

---

### COLLAPSEALL

`Cálculos visuales` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** Complementaria

**Qué es.** Evalúa una expresión en el total general del eje.

**Sintaxis**

```dax
COLLAPSEALL(<expresión>, <eje>)
```

**Parámetros**

- **eje**: ROWS o COLUMNS.

**Cómo funciona.** Denominador del "% del total".

**Cuándo no funciona**

- Solo en cálculos visuales.

**Ejemplo**

```dax
% Total = DIVIDE([Ventas Totales], COLLAPSEALL([Ventas Totales], ROWS))
```

**Resultado.** Participación sobre el total.

**Relacionadas:** [COLLAPSE](#collapse)

[↑ volver al índice](#indice)

---

### EXPAND

`Cálculos visuales` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** Complementaria

**Qué es.** Evalúa una expresión en el nivel hijo (más detallado) y la agrega.

**Sintaxis**

```dax
EXPAND(<eje> [, <niveles>])                  -- devuelve el contexto hijo (para iteradores)
EXPAND(<expresión>, <eje> [, <niveles>])     -- evalúa la expresión en ese contexto
```

**Parámetros**

- EXPANDALL baja hasta el nivel más detallado.

**Cómo funciona.** Por ejemplo, promedio de los meses dentro de cada año en una matriz.

**Cuándo no funciona**

- Solo en cálculos visuales.

**Ejemplo**

```dax
Promedio de Meses = AVERAGEX(EXPAND(ROWS), [Ventas Totales])
```

**Resultado.** En la fila del año, el promedio de sus meses.

**Relacionadas:** [COLLAPSE](#collapse) · `EXPANDALL`

[↑ volver al índice](#indice)

---

### LOOKUP

`Cálculos visuales` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Cálculo visual · **Sesión:** Complementaria

**Qué es.** Busca el valor de una expresión en otra celda de la cuadrícula del visual.

**Sintaxis**

```dax
LOOKUP(<expresión>, <columna1>, <valor1> [, ...])
```

**Parámetros**

- **columna / valor**: coordenadas de la celda buscada.

**Cómo funciona.** Compara contra una categoría fija (por ejemplo, contra Bogotá). LOOKUPWITHTOTALS también busca en totales.

**Cuándo no funciona**

- Si la coordenada no está en el visual, devuelve vacío.

**Ejemplo**

```dax
vs Bogotá = [Ventas Totales] - LOOKUP([Ventas Totales], [Ciudad], "Bogotá")
```

**Resultado.** Diferencia de cada ciudad frente a Bogotá.

**Relacionadas:** [LOOKUPVALUE](02-filtro.md#lookupvalue)

[↑ volver al índice](#indice)

---

