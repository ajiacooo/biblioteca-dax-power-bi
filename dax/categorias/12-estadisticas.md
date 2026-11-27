# Estadísticas

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Tendencia central, dispersión, percentiles, distribuciones de probabilidad, intervalos de confianza y regresión lineal directamente en el modelo.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [MEDIAN](#median) | Valor central de una columna. | Básico | 7 |
| [PERCENTILE.INC](#percentileinc) | Percentil k de una columna, con k entre 0 y 1 (incluidos). | Intermedio | 7 |
| [PERCENTILE.EXC](#percentileexc) | Percentil k, con k estrictamente entre 0 y 1. | Intermedio | 7 |
| [PERCENTILEX.INC](#percentilexinc) | Percentil de una expresión evaluada por fila. | Avanzado | 7 |
| [STDEV.S](#stdevs) | Desviación estándar muestral (divide por n - 1). | Intermedio | 7 |
| [STDEV.P](#stdevp) | Desviación estándar poblacional (divide por n). | Intermedio | 7 |
| [STDEVX.S](#stdevxs) | Desviación estándar muestral de una expresión evaluada por fila. | Avanzado | 7 |
| [STDEVX.P](#stdevxp) | Desviación estándar poblacional de una expresión por fila. | Avanzado | Complementaria |
| [VAR.S](#vars) | Varianza muestral. | Intermedio | 7 |
| [VAR.P](#varp) | Varianza poblacional. | Intermedio | 7 |
| [VARX.S](#varxs) | Varianza muestral de una expresión por fila. | Avanzado | Complementaria |
| [GEOMEAN](#geomean) | Media geométrica de una columna. | Intermedio | 7 |
| [GEOMEANX](#geomeanx) | Media geométrica de una expresión por fila. | Avanzado | Complementaria |
| [NORM.DIST](#normdist) | Distribución normal para una media y desviación dadas. | Avanzado | 7 |
| [NORM.INV](#norminv) | Inversa de la normal - el valor x que deja una probabilidad acumulada dada. | Avanzado | 7 |
| [NORM.S.DIST](#normsdist) | Distribución normal estándar (media 0, desviación 1). | Avanzado | 7 |
| [NORM.S.INV](#normsinv) | Inversa de la normal estándar (valor z crítico). | Avanzado | 7 |
| [T.DIST](#tdist) | Distribución t de Student (cola izquierda). | Avanzado | 7 |
| [T.INV.2T](#tinv2t) | Valor t crítico de dos colas. | Avanzado | 7 |
| [T.INV](#tinv) | Inversa de la t de Student de cola izquierda. | Avanzado | Complementaria |
| [CONFIDENCE.NORM](#confidencenorm) | Margen de error de un intervalo de confianza para la media, con la normal. | Avanzado | 7 |
| [CONFIDENCE.T](#confidencet) | Margen de error de un intervalo de confianza con la t de Student. | Avanzado | 7 |
| [POISSON.DIST](#poissondist) | Probabilidad de un número de eventos en un intervalo, dado un promedio. | Avanzado | Complementaria |
| [EXPON.DIST](#expondist) | Distribución exponencial (tiempo entre eventos). | Avanzado | Complementaria |
| [RANK.EQ](#rankeq) | Posición de un número dentro de una columna. | Intermedio | 7 |
| [LINEST](#linest) | Regresión lineal por mínimos cuadrados entre columnas del modelo. | Avanzado | 7 |
| [LINESTX](#linestx) | Regresión lineal sobre expresiones evaluadas por fila. | Avanzado | 7 |
| [SAMPLE](#sample) | Devuelve una muestra de n filas de una tabla. | Avanzado | 7, 8 |
| [Moda y correlación (no existen en DAX)](#moda-y-correlación-no-existen-en-dax) | DAX no trae MODE (moda) ni CORREL (correlación) como en Excel. Se construyen con iteradores, y para la correlación también existe la medida rápida "Coeficiente de correlación". | Avanzado | 7 |

## Fichas

### MEDIAN

`Estadísticas` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Valor central de una columna.

**Sintaxis**

```dax
MEDIAN(<columna>)
```

**Parámetros**

- **columna**: numérica.

**Cómo funciona.** Ordena los valores visibles y toma el del medio (o el promedio de los dos centrales).

**Cuándo no funciona**

- Ignora BLANK; no acepta expresiones (usar MEDIANX).

**Ejemplo**

```dax
Monto Mediano = MEDIAN(Ventas[Monto])
```

**Resultado.** Si el promedio es mucho mayor que la mediana, hay ventas atípicas grandes (sesgo a la derecha).

**Relacionadas:** [MEDIANX](08-iteradores.md#medianx) · [AVERAGE](01-agregacion.md#average) · [PERCENTILE.INC](#percentileinc)

[↑ volver al índice](#indice)

---

### PERCENTILE.INC

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Percentil k de una columna, con k entre 0 y 1 (incluidos).

**Sintaxis**

```dax
PERCENTILE.INC(<columna>, <k>)
```

**Parámetros**

- **k**: 0.25 = primer cuartil, 0.5 = mediana, 0.9 = percentil 90.

**Cómo funciona.** Interpola entre valores. Equivale a PERCENTIL.INC de Excel.

**Cuándo no funciona**

- k fuera de [0, 1] → error.

**Ejemplo**

```dax
Q1 = PERCENTILE.INC(Ventas[Monto], 0.25)
Q3 = PERCENTILE.INC(Ventas[Monto], 0.75)
Límite Atípico = [Q3] + 1.5 * ([Q3] - [Q1])
```

**Resultado.** Umbral del método de rango intercuartílico para detectar atípicos.

**Relacionadas:** [PERCENTILE.EXC](#percentileexc) · [PERCENTILEX.INC](#percentilexinc) · [MEDIAN](#median)

[↑ volver al índice](#indice)

---

### PERCENTILE.EXC

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Percentil k, con k estrictamente entre 0 y 1.

**Sintaxis**

```dax
PERCENTILE.EXC(<columna>, <k>)
```

**Parámetros**

- **k**: entre 0 y 1, sin incluir extremos.

**Cómo funciona.** Usa otra regla de interpolación; en muestras pequeñas da valores algo distintos a .INC.

**Cuándo no funciona**

- Con pocos datos, k muy cercanos a 0 o 1 dan error.

**Ejemplo**

```dax
P90 Exc = PERCENTILE.EXC(Ventas[Monto], 0.9)
```

**Resultado.** Percentil 90.

**Relacionadas:** [PERCENTILE.INC](#percentileinc)

[↑ volver al índice](#indice)

---

### PERCENTILEX.INC

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Percentil de una expresión evaluada por fila.

**Sintaxis**

```dax
PERCENTILEX.INC(<tabla>, <expresión>, <k>)
```

**Parámetros**

- **tabla**: granularidad (por cliente, por mes...).

**Cómo funciona.** Por ejemplo, el percentil 80 de las ventas por cliente. Existe también PERCENTILEX.EXC.

**Cuándo no funciona**

- k fuera de rango → error.

**Ejemplo**

```dax
Umbral Top 20 % Clientes =
PERCENTILEX.INC(VALUES(Clientes[IdCliente]), [Ventas Totales], 0.8)
```

**Resultado.** Venta mínima para estar en el 20 % de mejores clientes.

**Relacionadas:** [PERCENTILE.INC](#percentileinc) · [MEDIANX](08-iteradores.md#medianx)

[↑ volver al índice](#indice)

---

### STDEV.S

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Desviación estándar muestral (divide por n - 1).

**Sintaxis**

```dax
STDEV.S(<columna>)
```

**Parámetros**

- **columna**: numérica.

**Cómo funciona.** Mide qué tanto se alejan los datos de su promedio. Úsela cuando los datos son una muestra.

**Cuándo no funciona**

- Con un solo dato da error (n - 1 = 0).
- No acepta expresiones (usar STDEVX.S).

**Ejemplo**

```dax
Desv Monto = STDEV.S(Ventas[Monto])
Coef Variación = DIVIDE([Desv Monto], AVERAGE(Ventas[Monto]))
```

**Resultado.** Un CV mayor a 1 indica ventas muy dispersas.

**Relacionadas:** [STDEV.P](#stdevp) · [STDEVX.S](#stdevxs) · [VAR.S](#vars)

[↑ volver al índice](#indice)

---

### STDEV.P

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Desviación estándar poblacional (divide por n).

**Sintaxis**

```dax
STDEV.P(<columna>)
```

**Parámetros**

- **columna**: numérica.

**Cómo funciona.** Cuando los datos son toda la población (todas las sedes, todos los meses del periodo).

**Cuándo no funciona**

- Con datos muestrales subestima la dispersión.

**Ejemplo**

```dax
Desv Población = STDEV.P(Sedes[Ventas])
```

**Resultado.** Desviación de todas las sedes.

**Relacionadas:** [STDEV.S](#stdevs) · [STDEVX.P](#stdevxp)

[↑ volver al índice](#indice)

---

### STDEVX.S

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Desviación estándar muestral de una expresión evaluada por fila.

**Sintaxis**

```dax
STDEVX.S(<tabla>, <expresión>)
```

**Parámetros**

- **tabla**: granularidad.

**Cómo funciona.** Por ejemplo, volatilidad de las ventas mensuales. Existe también STDEVX.P.

**Cuándo no funciona**

- Menos de dos filas → error.

**Ejemplo**

```dax
Volatilidad Mensual = STDEVX.S(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Qué tanto varían las ventas de un mes a otro.

**Relacionadas:** [STDEV.S](#stdevs) · [AVERAGEX](08-iteradores.md#averagex)

[↑ volver al índice](#indice)

---

### STDEVX.P

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Desviación estándar poblacional de una expresión por fila.

**Sintaxis**

```dax
STDEVX.P(<tabla>, <expresión>)
```

**Parámetros**

- Igual que STDEVX.S.

**Cómo funciona.** Divide por n.

**Cuándo no funciona**

- Tabla vacía → BLANK.

**Ejemplo**

```dax
Desv Sedes = STDEVX.P(VALUES(Sedes[IdSede]), [Ventas Totales])
```

**Resultado.** Dispersión entre sedes.

**Relacionadas:** [STDEVX.S](#stdevxs)

[↑ volver al índice](#indice)

---

### VAR.S

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Varianza muestral.

**Sintaxis**

```dax
VAR.S(<columna>)
```

**Parámetros**

- **columna**: numérica.

**Cómo funciona.** Desviación estándar al cuadrado. Existen también VAR.P, VARX.S y VARX.P.

**Cuándo no funciona**

- Está en unidades al cuadrado: difícil de interpretar directamente.

**Ejemplo**

```dax
Varianza Monto = VAR.S(Ventas[Monto])
```

**Resultado.** Varianza de los montos.

**Relacionadas:** [STDEV.S](#stdevs) · [VAR.P](#varp) · [VARX.S](#varxs)

[↑ volver al índice](#indice)

---

### VAR.P

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Varianza poblacional.

**Sintaxis**

```dax
VAR.P(<columna>)
```

**Parámetros**

- **columna**: numérica.

**Cómo funciona.** Divide por n.

**Cuándo no funciona**

- Con muestras subestima la varianza.

**Ejemplo**

```dax
Varianza Pob = VAR.P(Sedes[Ventas])
```

**Resultado.** Varianza poblacional.

**Relacionadas:** [VAR.S](#vars)

[↑ volver al índice](#indice)

---

### VARX.S

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Varianza muestral de una expresión por fila.

**Sintaxis**

```dax
VARX.S(<tabla>, <expresión>)
```

**Parámetros**

- **tabla / expresión**: como STDEVX.S.

**Cómo funciona.** Base para medir riesgo de portafolios.

**Cuándo no funciona**

- Menos de dos filas → error.

**Ejemplo**

```dax
Varianza Retornos = VARX.S(Retornos, Retornos[RetornoMensual])
```

**Resultado.** Varianza de los retornos.

**Relacionadas:** [VAR.S](#vars) · [STDEVX.S](#stdevxs)

[↑ volver al índice](#indice)

---

### GEOMEAN

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Media geométrica de una columna.

**Sintaxis**

```dax
GEOMEAN(<columna>)
```

**Parámetros**

- **columna**: valores positivos.

**Cómo funciona.** Raíz n-ésima del producto; es el promedio correcto para tasas de crecimiento.

**Cuándo no funciona**

- Valores ≤ 0 → error. Para tasas usar factores (1 + tasa).

**Ejemplo**

```dax
Crecimiento Promedio = GEOMEAN(Crecimiento[Factor]) - 1
```

**Resultado.** Tasa promedio compuesta por periodo.

**Relacionadas:** [GEOMEANX](#geomeanx) · [PRODUCT](01-agregacion.md#product) · [RRI](11-financieras.md#rri)

[↑ volver al índice](#indice)

---

### GEOMEANX

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Media geométrica de una expresión por fila.

**Sintaxis**

```dax
GEOMEANX(<tabla>, <expresión>)
```

**Parámetros**

- **expresión**: debe dar valores positivos.

**Cómo funciona.** Igual a GEOMEAN con iteración.

**Cuándo no funciona**

- Valores ≤ 0 → error.

**Ejemplo**

```dax
Retorno Promedio = GEOMEANX(Retornos, 1 + Retornos[RetornoMensual]) - 1
```

**Resultado.** Retorno mensual promedio compuesto.

**Relacionadas:** [GEOMEAN](#geomean) · [PRODUCTX](08-iteradores.md#productx)

[↑ volver al índice](#indice)

---

### NORM.DIST

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 7

**Qué es.** Distribución normal para una media y desviación dadas.

**Sintaxis**

```dax
NORM.DIST(<x>, <media>, <desv_estándar>, <acumulada>)
```

**Parámetros**

- **acumulada**: VERDADERO = probabilidad acumulada P(X ≤ x); FALSO = densidad.

**Cómo funciona.** Permite estimar probabilidades bajo supuesto de normalidad.

**Cuándo no funciona**

- desv_estándar ≤ 0 → error.
- Si los datos están muy sesgados (ingresos, ventas) el supuesto de normalidad falla.

**Ejemplo**

```dax
Prob Superar Meta =
1 - NORM.DIST([Meta], AVERAGE(Ventas[Monto]), STDEV.S(Ventas[Monto]), TRUE)
```

**Resultado.** Probabilidad estimada de que una venta supere la meta.

**Relacionadas:** [NORM.INV](#norminv) · [NORM.S.DIST](#normsdist)

[↑ volver al índice](#indice)

---

### NORM.INV

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Inversa de la normal - el valor x que deja una probabilidad acumulada dada.

**Sintaxis**

```dax
NORM.INV(<probabilidad>, <media>, <desv_estándar>)
```

**Parámetros**

- **probabilidad**: entre 0 y 1.

**Cómo funciona.** Útil para simulaciones con RAND y para umbrales (Valor en Riesgo).

**Cuándo no funciona**

- Probabilidad 0 o 1 → error.

**Ejemplo**

```dax
VaR 95 = NORM.INV(0.05, [Retorno Promedio], [Volatilidad])
```

**Resultado.** Pérdida que solo se supera el 5 % de las veces.

**Relacionadas:** [NORM.DIST](#normdist) · [NORM.S.INV](#normsinv) · [RAND](06-matematicas.md#rand)

[↑ volver al índice](#indice)

---

### NORM.S.DIST

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Distribución normal estándar (media 0, desviación 1).

**Sintaxis**

```dax
NORM.S.DIST(<z>, <acumulada>)
```

**Parámetros**

- **z**: valor estandarizado.

**Cómo funciona.** Para valores p de pruebas z.

**Cuándo no funciona**

- Requiere estandarizar antes: z = (x - media) / desviación.

**Ejemplo**

```dax
Valor p Dos Colas = 2 * (1 - NORM.S.DIST(ABS([Estadístico Z]), TRUE))
```

**Resultado.** Valor p de una prueba z bilateral.

**Relacionadas:** [NORM.S.INV](#normsinv) · [NORM.DIST](#normdist)

[↑ volver al índice](#indice)

---

### NORM.S.INV

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Inversa de la normal estándar (valor z crítico).

**Sintaxis**

```dax
NORM.S.INV(<probabilidad>)
```

**Parámetros**

- **probabilidad**: entre 0 y 1.

**Cómo funciona.** NORM.S.INV(0.975) = 1.96.

**Cuándo no funciona**

- Probabilidad 0 o 1 → error.

**Ejemplo**

```dax
Z Crítico 95 = NORM.S.INV(0.975)
```

**Resultado.** 1.96.

**Relacionadas:** [NORM.S.DIST](#normsdist) · [CONFIDENCE.NORM](#confidencenorm)

[↑ volver al índice](#indice)

---

### T.DIST

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Distribución t de Student (cola izquierda).

**Sintaxis**

```dax
T.DIST(<x>, <grados_libertad>, <acumulada>)
```

**Parámetros**

- **grados_libertad**: normalmente n - 1.

**Cómo funciona.** Para pruebas con muestras pequeñas. Existen T.DIST.2T (dos colas) y T.DIST.RT (cola derecha).

**Cuándo no funciona**

- Grados de libertad < 1 → error.

**Ejemplo**

```dax
Valor p t = T.DIST.2T(ABS([Estadístico t]), COUNTROWS(Ventas) - 1)
```

**Resultado.** Valor p bilateral.

**Relacionadas:** [T.INV](#tinv) · [T.INV.2T](#tinv2t) · [CONFIDENCE.T](#confidencet)

[↑ volver al índice](#indice)

---

### T.INV.2T

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Valor t crítico de dos colas.

**Sintaxis**

```dax
T.INV.2T(<probabilidad>, <grados_libertad>)
```

**Parámetros**

- **probabilidad**: nivel de significancia (0.05 para 95 %).

**Cómo funciona.** Se usa para construir intervalos de confianza con t.

**Cuándo no funciona**

- Probabilidad fuera de (0, 1] → error.

**Ejemplo**

```dax
t Crítico = T.INV.2T(0.05, 29)
```

**Resultado.** 2.045 para n = 30.

**Relacionadas:** [T.DIST](#tdist) · [CONFIDENCE.T](#confidencet)

[↑ volver al índice](#indice)

---

### T.INV

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Inversa de la t de Student de cola izquierda.

**Sintaxis**

```dax
T.INV(<probabilidad>, <grados_libertad>)
```

**Parámetros**

- **probabilidad**: entre 0 y 1.

**Cómo funciona.** Para pruebas de una cola.

**Cuándo no funciona**

- Probabilidad 0 o 1 → error.

**Ejemplo**

```dax
t Una Cola = T.INV(0.95, 29)
```

**Resultado.** 1.699.

**Relacionadas:** [T.INV.2T](#tinv2t)

[↑ volver al índice](#indice)

---

### CONFIDENCE.NORM

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Margen de error de un intervalo de confianza para la media, con la normal.

**Sintaxis**

```dax
CONFIDENCE.NORM(<alfa>, <desv_estándar>, <tamaño>)
```

**Parámetros**

- **alfa**: 0.05 para 95 %.

**Cómo funciona.** z × desv / raíz(n). El intervalo es media ± margen.

**Cuándo no funciona**

- Con muestras pequeñas (n < 30) es mejor CONFIDENCE.T.

**Ejemplo**

```dax
Margen Error = CONFIDENCE.NORM(0.05, STDEV.S(Ventas[Monto]), COUNTROWS(Ventas))
IC Inferior = AVERAGE(Ventas[Monto]) - [Margen Error]
```

**Resultado.** Límites del intervalo del 95 % para el monto promedio.

**Relacionadas:** [CONFIDENCE.T](#confidencet) · [NORM.S.INV](#normsinv)

[↑ volver al índice](#indice)

---

### CONFIDENCE.T

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Margen de error de un intervalo de confianza con la t de Student.

**Sintaxis**

```dax
CONFIDENCE.T(<alfa>, <desv_estándar>, <tamaño>)
```

**Parámetros**

- **tamaño**: mínimo 2.

**Cómo funciona.** t crítico × desv / raíz(n).

**Cuándo no funciona**

- tamaño = 1 → error.

**Ejemplo**

```dax
Margen Error t = CONFIDENCE.T(0.05, STDEV.S(Encuesta[Ingreso]), COUNTROWS(Encuesta))
```

**Resultado.** Margen del 95 % para el ingreso promedio.

**Relacionadas:** [CONFIDENCE.NORM](#confidencenorm) · [T.INV.2T](#tinv2t)

[↑ volver al índice](#indice)

---

### POISSON.DIST

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Probabilidad de un número de eventos en un intervalo, dado un promedio.

**Sintaxis**

```dax
POISSON.DIST(<x>, <media>, <acumulada>)
```

**Parámetros**

- **x**: número de eventos.

**Cómo funciona.** Modela llegadas (clientes por hora, reclamos por día).

**Cuándo no funciona**

- x o media negativos → error.

**Ejemplo**

```dax
Prob 0 Reclamos = POISSON.DIST(0, [Reclamos Promedio Día], FALSE)
```

**Resultado.** Probabilidad de un día sin reclamos.

**Relacionadas:** [EXPON.DIST](#expondist)

[↑ volver al índice](#indice)

---

### EXPON.DIST

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Distribución exponencial (tiempo entre eventos).

**Sintaxis**

```dax
EXPON.DIST(<x>, <lambda>, <acumulada>)
```

**Parámetros**

- **lambda**: tasa de eventos por unidad de tiempo.

**Cómo funciona.** P(tiempo de espera ≤ x).

**Cuándo no funciona**

- lambda ≤ 0 → error.

**Ejemplo**

```dax
Prob Atender en 5 min = EXPON.DIST(5, 0.2, TRUE)
```

**Resultado.** 0.63.

**Relacionadas:** [POISSON.DIST](#poissondist)

[↑ volver al índice](#indice)

---

### RANK.EQ

`Estadísticas` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 7

**Qué es.** Posición de un número dentro de una columna.

**Sintaxis**

```dax
RANK.EQ(<valor>, <columna> [, <orden>])
```

**Parámetros**

- **orden**: 0 o DESC = mayor primero (por defecto); 1 o ASC = menor primero.

**Cómo funciona.** Ranking simple en columnas calculadas; para medidas usar RANKX o RANK.

**Cuándo no funciona**

- No responde a filtros (es de columna).

**Ejemplo**

```dax
Puesto Precio = RANK.EQ(Productos[Precio], Productos[Precio])
```

**Resultado.** 1 para el producto más caro.

**Relacionadas:** [RANKX](08-iteradores.md#rankx) · [RANK](14-ventana.md#rank)

[↑ volver al índice](#indice)

---

### LINEST

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 7

**Qué es.** Regresión lineal por mínimos cuadrados entre columnas del modelo.

**Sintaxis**

```dax
LINEST(<columna_y>, <columna_x1> [, <columna_x2>, ...] [, <constante>])
```

**Parámetros**

- **constante**: VERDADERO (por defecto) estima intercepto.

**Cómo funciona.** Devuelve una fila con Slope1, Slope2..., Intercept, errores estándar, CoefficientOfDetermination (R²), StandardError, FStatistic, DegreesOfFreedom, RegressionSumOfSquares y ResidualSumOfSquares.

**Cuándo no funciona**

- Todas las columnas deben ser de la misma tabla (para expresiones o varias tablas, LINESTX).
- Multicolinealidad perfecta → error.

**Ejemplo**

```dax
Pendiente Precio =
MAXX(LINEST(Ventas[Cantidad], Ventas[PrecioUnitario]), [Slope1])
```

**Resultado.** Cuántas unidades cambia la cantidad por cada peso de precio (una "elasticidad" lineal).

**Relacionadas:** [LINESTX](#linestx) · [SELECTCOLUMNS](13-tablas.md#selectcolumns)

[↑ volver al índice](#indice)

---

### LINESTX

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 7

**Qué es.** Regresión lineal sobre expresiones evaluadas por fila.

**Sintaxis**

```dax
LINESTX(<tabla>, <expresión_y>, <expresión_x1> [, ...] [, <constante>])
```

**Parámetros**

- **tabla**: granularidad de las observaciones.

**Cómo funciona.** Igual que LINEST, pero permite usar medidas (por ejemplo, ventas vs. inversión en publicidad por mes).

**Cuándo no funciona**

- Con pocas observaciones los coeficientes no son confiables (revisar R² y errores estándar).

**Ejemplo**

```dax
Regresión Mensual =
LINESTX(VALUES(Calendario[AñoMes]), [Ventas Totales], [Gasto Publicidad])

R2 =
MAXX(LINESTX(VALUES(Calendario[AñoMes]), [Ventas Totales], [Gasto Publicidad]), [CoefficientOfDetermination])
```

**Resultado.** Tabla de coeficientes y el R² como medida.

**Relacionadas:** [LINEST](#linest) · [VALUES](02-filtro.md#values)

[↑ volver al índice](#indice)

---

### SAMPLE

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 7, 8

**Qué es.** Devuelve una muestra de n filas de una tabla.

**Sintaxis**

```dax
SAMPLE(<n>, <tabla>, <orden_expr> [, <ASC|DESC> [, ...]])
```

**Parámetros**

- **orden_expr**: define el orden sobre el que se toma la muestra equiespaciada.

**Cómo funciona.** Toma filas repartidas uniformemente según el orden (no es aleatoria pura).

**Cuándo no funciona**

- Para muestra aleatoria ordenar por una columna con RAND().

**Ejemplo**

```dax
Muestra 100 = SAMPLE(100, Ventas, Ventas[Fecha], ASC)
```

**Resultado.** 100 ventas distribuidas a lo largo del tiempo.

**Relacionadas:** [TOPN](13-tablas.md#topn) · [RAND](06-matematicas.md#rand)

[↑ volver al índice](#indice)

---

### Moda y correlación (no existen en DAX)

`Estadísticas` · **Nivel:** Avanzado · **Devuelve:** Concepto · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** DAX no trae MODE (moda) ni CORREL (correlación) como en Excel. Se construyen con iteradores, y para la correlación también existe la medida rápida "Coeficiente de correlación".

**Sintaxis**

```dax
-- Moda: el valor más frecuente
MINX(
    TOPN(1, ADDCOLUMNS(VALUES(<columna>), "@Frecuencia", CALCULATE(COUNTROWS(<tabla>))), [@Frecuencia], DESC),
    <columna>)

-- Correlación de Pearson entre dos columnas
VAR MX = AVERAGE(<x>)  VAR MY = AVERAGE(<y>)
RETURN DIVIDE(SUMX(<tabla>, (<x> - MX) * (<y> - MY)),
              SQRT(SUMX(<tabla>, (<x> - MX) ^ 2)) * SQRT(SUMX(<tabla>, (<y> - MY) ^ 2)))
```

**Parámetros**

- **columna / tabla**: la variable y la tabla donde se cuentan las frecuencias.
- **x, y**: columnas numéricas de la misma tabla.

**Cómo funciona.** La moda arma una tabla virtual de valores con su frecuencia y se queda con el primero (TOPN); MINX resuelve empates devolviendo el menor. La correlación aplica la fórmula de Pearson con SUMX, así responde a filtros y segmentadores.

**Cuándo no funciona**

- Si hay empate en la moda, TOPN trae varias filas: MINX elige la menor (cambiar por MAXX o CONCATENATEX para mostrarlas todas).
- La correlación con muy pocas filas visibles (por ejemplo, un solo producto) no es interpretable.
- Correlación no es causalidad: complementar con el gráfico de dispersión.

**Ejemplo**

```dax
Moda Cantidad =
MINX(
    TOPN(1, ADDCOLUMNS(VALUES(Ventas[Cantidad]), "@Frecuencia", CALCULATE(COUNTROWS(Ventas))), [@Frecuencia], DESC),
    Ventas[Cantidad])

Correlación Precio-Cantidad =
VAR MX = AVERAGE(Ventas[PrecioUnitario])
VAR MY = AVERAGE(Ventas[Cantidad])
VAR Cov = SUMX(Ventas, (Ventas[PrecioUnitario] - MX) * (Ventas[Cantidad] - MY))
VAR SX = SQRT(SUMX(Ventas, (Ventas[PrecioUnitario] - MX) ^ 2))
VAR SY = SQRT(SUMX(Ventas, (Ventas[Cantidad] - MY) ^ 2))
RETURN DIVIDE(Cov, SX * SY)
```

**Resultado.** Con los datos de ejemplo la moda de Cantidad es 1 (1.119 ventas) y la correlación precio-cantidad es -0.36: a mayor precio, menos unidades por venta.

**Relacionadas:** [TOPN](13-tablas.md#topn) · [ADDCOLUMNS](13-tablas.md#addcolumns) · [SUMX](08-iteradores.md#sumx) · [MEDIAN](#median) · [STDEV.S](#stdevs) · [LINEST](#linest)

[↑ volver al índice](#indice)

---

