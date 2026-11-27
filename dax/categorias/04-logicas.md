# Lógicas y condicionales

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Toman decisiones: si se cumple una condición, devuelven un resultado; si no, otro. Base de segmentaciones, semáforos y banderas.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [IF](#if) | Evalúa una condición y devuelve un valor si es verdadera y otro si es falsa. | Básico | 3, 7 |
| [IF.EAGER](#ifeager) | Igual que IF pero evalúa ambas ramas antes de decidir. | Avanzado | Complementaria |
| [SWITCH](#switch) | Compara una expresión contra una lista de valores y devuelve el resultado del primero que coincida. | Intermedio | 3, 7 |
| [AND](#and) | VERDADERO si las dos condiciones son verdaderas. | Básico | 3 |
| [OR](#or) | VERDADERO si al menos una de las dos condiciones es verdadera. | Básico | 3 |
| [NOT](#not) | Invierte un valor lógico. | Básico | 3 |
| [IFERROR](#iferror) | Devuelve un valor alterno si la expresión da error. | Básico | 3 |
| [COALESCE](#coalesce) | Devuelve el primer argumento que no esté vacío. | Intermedio | 3 |
| [TRUE](#true) | Devuelve el valor lógico VERDADERO. | Básico | 3 |
| [FALSE](#false) | Devuelve el valor lógico FALSO. | Básico | Complementaria |

## Fichas

### IF

`Lógicas y condicionales` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 3, 7

**Qué es.** Evalúa una condición y devuelve un valor si es verdadera y otro si es falsa.

**Sintaxis**

```dax
IF(<condición>, <valor_si_verdadero> [, <valor_si_falso>])
```

**Parámetros**

- **condición**: expresión que da VERDADERO/FALSO.
- **valor_si_falso**: si se omite, devuelve BLANK.

**Cómo funciona.** Solo evalúa la rama que corresponde (evaluación perezosa), lo que evita errores en la otra rama.

**Cuándo no funciona**

- Si las dos ramas devuelven tipos distintos (número y texto), el resultado será de tipo variante y puede fallar en gráficos.
- Muchos IF anidados se vuelven ilegibles: usar SWITCH(TRUE(), ...).

**Ejemplo**

```dax
Estado Meta = IF([Ventas Totales] >= [Meta], "Cumplida", "Pendiente")
```

**Resultado.** Texto según el cumplimiento de cada vendedor o mes.

**Relacionadas:** [SWITCH](#switch) · [IF.EAGER](#ifeager) · [IFERROR](#iferror)

[↑ volver al índice](#indice)

---

### IF.EAGER

`Lógicas y condicionales` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Igual que IF pero evalúa ambas ramas antes de decidir.

**Sintaxis**

```dax
IF.EAGER(<condición>, <valor_si_verdadero> [, <valor_si_falso>])
```

**Parámetros**

- Igual que IF.

**Cómo funciona.** En algunos modelos produce un plan de consulta más eficiente cuando ambas ramas comparten cálculos.

**Cuándo no funciona**

- Si una rama produce error (por ejemplo, divide por cero), el error aparece aunque esa rama no se elija.

**Ejemplo**

```dax
Ventas Ajustadas = IF.EAGER([Ventas Totales] > 0, [Ventas Totales] * 1.1, [Ventas Totales])
```

**Resultado.** Mismo resultado que IF; diferencia solo de rendimiento (medir en DAX Studio).

**Relacionadas:** [IF](#if)

[↑ volver al índice](#indice)

---

### SWITCH

`Lógicas y condicionales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 3, 7

**Qué es.** Compara una expresión contra una lista de valores y devuelve el resultado del primero que coincida.

**Sintaxis**

```dax
SWITCH(<expresión>, <valor1>, <resultado1> [, <valor2>, <resultado2>, ...] [, <otro_caso>])

-- Patrón para rangos
SWITCH(TRUE(), <condición1>, <resultado1>, <condición2>, <resultado2>, <otro_caso>)
```

**Parámetros**

- **expresión**: lo que se compara.
- **valor / resultado**: pares.
- **otro_caso**: resultado por defecto.

**Cómo funciona.** Con `TRUE()` como expresión, evalúa condiciones en orden y se detiene en la primera verdadera; ideal para rangos.

**Cuándo no funciona**

- El orden importa: si la primera condición es `> 0`, nunca llegará a `> 1000`.
- Todos los resultados deberían ser del mismo tipo.

**Ejemplo**

```dax
Rango Cliente =
SWITCH(TRUE(),
    [Ventas Totales] >= 10000000, "A",
    [Ventas Totales] >= 3000000,  "B",
    "C")
```

**Resultado.** Clasificación ABC de clientes.

**Relacionadas:** [IF](#if) · [TRUE](#true)

[↑ volver al índice](#indice)

---

### AND

`Lógicas y condicionales` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** 3

**Qué es.** VERDADERO si las dos condiciones son verdaderas.

**Sintaxis**

```dax
AND(<condición1>, <condición2>)
```

**Parámetros**

- Exactamente dos condiciones.

**Cómo funciona.** Equivale al operador `&&`.

**Cuándo no funciona**

- Con tres condiciones da error; usar `&&` o anidar AND.

**Ejemplo**

```dax
Cliente Ideal = AND(Clientes[Edad] < 35, Clientes[Segmento] = "Empresa")
```

**Resultado.** VERDADERO/FALSO por cliente.

**Relacionadas:** [OR](#or) · [NOT](#not) · [Operadores DAX](00-fundamentos.md#operadores-dax)

[↑ volver al índice](#indice)

---

### OR

`Lógicas y condicionales` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** 3

**Qué es.** VERDADERO si al menos una de las dos condiciones es verdadera.

**Sintaxis**

```dax
OR(<condición1>, <condición2>)
```

**Parámetros**

- Exactamente dos condiciones.

**Cómo funciona.** Equivale al operador `||`.

**Cuándo no funciona**

- Con tres condiciones da error; usar `||` o IN.

**Ejemplo**

```dax
Fin de Semana = OR(WEEKDAY(Calendario[Fecha], 2) = 6, WEEKDAY(Calendario[Fecha], 2) = 7)
```

**Resultado.** VERDADERO sábados y domingos.

**Relacionadas:** [AND](#and) · `IN` · [NOT](#not)

[↑ volver al índice](#indice)

---

### NOT

`Lógicas y condicionales` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** 3

**Qué es.** Invierte un valor lógico.

**Sintaxis**

```dax
NOT(<condición>)
```

**Parámetros**

- **condición**: expresión booleana.

**Cómo funciona.** VERDADERO pasa a FALSO y viceversa. Muy usada como `NOT(ISBLANK(...))` o `NOT ... IN {...}`.

**Cuándo no funciona**

- NOT(BLANK()) devuelve VERDADERO, lo que puede sorprender.

**Ejemplo**

```dax
Ventas Fuera de Bogotá =
CALCULATE([Ventas Totales], NOT Clientes[Ciudad] IN {"Bogotá"})
```

**Resultado.** Ventas de todas las ciudades excepto Bogotá.

**Relacionadas:** [AND](#and) · [OR](#or) · [ISBLANK](05-informacion.md#isblank)

[↑ volver al índice](#indice)

---

### IFERROR

`Lógicas y condicionales` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 3

**Qué es.** Devuelve un valor alterno si la expresión da error.

**Sintaxis**

```dax
IFERROR(<expresión>, <valor_si_error>)
```

**Parámetros**

- **valor_si_error**: debe ser del mismo tipo que la expresión.

**Cómo funciona.** Atrapa errores de conversión, división, búsqueda, etc.

**Cuándo no funciona**

- Esconde problemas de datos; y es más lenta que prevenir el error (por ejemplo DIVIDE en vez de IFERROR(a/b, 0)).

**Ejemplo**

```dax
Año Seguro = IFERROR(VALUE(LEFT(Ventas[Periodo], 4)), BLANK())
```

**Resultado.** El año como número, o vacío si el periodo viene mal escrito.

**Relacionadas:** [DIVIDE](06-matematicas.md#divide) · [ISERROR](05-informacion.md#iserror)

[↑ volver al índice](#indice)

---

### COALESCE

`Lógicas y condicionales` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 3

**Qué es.** Devuelve el primer argumento que no esté vacío.

**Sintaxis**

```dax
COALESCE(<expresión1>, <expresión2> [, ...])
```

**Parámetros**

- Dos o más expresiones del mismo tipo.

**Cómo funciona.** Forma corta de `IF(ISBLANK(a), b, a)`. Muy usada para mostrar 0 en vez de vacío.

**Cuándo no funciona**

- Mostrar 0 hace que aparezcan todas las combinaciones vacías en tablas (por ejemplo, todos los productos en todos los meses).

**Ejemplo**

```dax
Ventas Con Cero = COALESCE([Ventas Totales], 0)
```

**Resultado.** 0 donde antes había celda vacía.

**Relacionadas:** [BLANK](00-fundamentos.md#blank) · [ISBLANK](05-informacion.md#isblank) · [IF](#if)

[↑ volver al índice](#indice)

---

### TRUE

`Lógicas y condicionales` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** 3

**Qué es.** Devuelve el valor lógico VERDADERO.

**Sintaxis**

```dax
TRUE()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Su uso más común es como primer argumento de SWITCH para evaluar rangos.

**Cuándo no funciona**

- Escribir `TRUE` sin paréntesis también funciona en DAX moderno, pero es mejor ser explícito.

**Ejemplo**

```dax
Tramo = SWITCH(TRUE(), Clientes[Edad] < 25, "Joven", Clientes[Edad] < 60, "Adulto", "Mayor")
```

**Resultado.** Grupo etario por cliente.

**Relacionadas:** [FALSE](#false) · [SWITCH](#switch)

[↑ volver al índice](#indice)

---

### FALSE

`Lógicas y condicionales` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve el valor lógico FALSO.

**Sintaxis**

```dax
FALSE()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Para banderas o filtros fijos.

**Cuándo no funciona**

- No tiene casos de error comunes.

**Ejemplo**

```dax
Activo Por Defecto = FALSE()
```

**Resultado.** FALSO en todas las filas.

**Relacionadas:** [TRUE](#true)

[↑ volver al índice](#indice)

---

