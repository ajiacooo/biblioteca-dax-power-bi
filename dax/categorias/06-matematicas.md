# Matemáticas y trigonometría

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Operaciones numéricas: división segura, redondeos, potencias, logaritmos y números aleatorios.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [DIVIDE](#divide) | División segura que no falla cuando el denominador es cero o vacío. | Básico | 2, 3, 5, 10 |
| [ROUND](#round) | Redondea un número a un número de decimales. | Básico | 2, 6 |
| [ROUNDUP](#roundup) | Redondea siempre hacia arriba (alejándose de cero). | Básico | Complementaria |
| [ROUNDDOWN](#rounddown) | Redondea siempre hacia abajo (hacia cero). | Básico | Complementaria |
| [MROUND](#mround) | Redondea al múltiplo más cercano de un número. | Intermedio | Complementaria |
| [INT](#int) | Redondea hacia abajo al entero más cercano. | Básico | Complementaria |
| [TRUNC](#trunc) | Corta los decimales sin redondear. | Básico | Complementaria |
| [MOD](#mod) | Devuelve el residuo de una división. | Básico | 8 |
| [QUOTIENT](#quotient) | Parte entera de una división. | Básico | Complementaria |
| [ABS](#abs) | Valor absoluto (sin signo). | Básico | 7 |
| [SIGN](#sign) | Devuelve 1 si es positivo, -1 si es negativo y 0 si es cero. | Básico | Complementaria |
| [POWER](#power) | Eleva un número a una potencia. | Básico | 6 |
| [SQRT](#sqrt) | Raíz cuadrada. | Básico | 7 |
| [EXP](#exp) | Número e elevado a una potencia. | Intermedio | 6, 7 |
| [LN](#ln) | Logaritmo natural. | Intermedio | 7 |
| [LOG](#log) | Logaritmo en la base indicada. | Intermedio | Complementaria |
| [LOG10](#log10) | Logaritmo en base 10. | Intermedio | Complementaria |
| [CEILING](#ceiling) | Redondea hacia arriba al múltiplo indicado. | Básico | Complementaria |
| [FLOOR](#floor) | Redondea hacia abajo al múltiplo indicado. | Básico | Complementaria |
| [RAND](#rand) | Número aleatorio entre 0 y 1. | Intermedio | 7 |
| [RANDBETWEEN](#randbetween) | Entero aleatorio entre dos valores. | Intermedio | 7, 8 |
| [PI](#pi) | Devuelve el número π (3.14159...). | Básico | Complementaria |

## Fichas

### DIVIDE

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 2, 3, 5, 10

**Qué es.** División segura que no falla cuando el denominador es cero o vacío.

**Sintaxis**

```dax
DIVIDE(<numerador>, <denominador> [, <resultado_alterno>])
```

**Parámetros**

- **resultado_alterno**: qué devolver si el denominador es 0 o BLANK (por defecto BLANK).

**Cómo funciona.** Revisa el denominador antes de dividir. Es la forma recomendada de calcular porcentajes y razones.

**Cuándo no funciona**

- Si el numerador es BLANK el resultado es BLANK aunque el denominador sea válido.
- En columnas calculadas con millones de filas, `/` puede ser algo más rápido si se garantiza que no hay ceros.

**Ejemplo**

```dax
Margen % = DIVIDE([Ventas Totales] - [Costo Total], [Ventas Totales])
```

**Resultado.** 0.32 (32 %) o vacío si no hubo ventas.

**Relacionadas:** [Operadores DAX](00-fundamentos.md#operadores-dax) · [IFERROR](04-logicas.md#iferror)

[↑ volver al índice](#indice)

---

### ROUND

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 2, 6

**Qué es.** Redondea un número a un número de decimales.

**Sintaxis**

```dax
ROUND(<número>, <decimales>)
```

**Parámetros**

- **decimales**: positivo (decimales), 0 (entero) o negativo (decenas, centenas, miles).

**Cómo funciona.** Redondeo aritmético (0.5 sube).

**Cuándo no funciona**

- Redondear en cada fila y luego sumar no da lo mismo que redondear el total: decidir dónde redondear.

**Ejemplo**

```dax
Ventas Millones = ROUND([Ventas Totales] / 1000000, 1)
Precio a Miles = ROUND(Productos[Precio], -3)
```

**Resultado.** 12.3 millones; 45678 → 46000.

**Relacionadas:** [ROUNDUP](#roundup) · [ROUNDDOWN](#rounddown) · [MROUND](#mround) · [INT](#int)

[↑ volver al índice](#indice)

---

### ROUNDUP

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Redondea siempre hacia arriba (alejándose de cero).

**Sintaxis**

```dax
ROUNDUP(<número>, <decimales>)
```

**Parámetros**

- Igual que ROUND.

**Cómo funciona.** 2.1 → 3 con 0 decimales.

**Cuándo no funciona**

- Con negativos "arriba" significa alejarse de cero: -2.1 → -3.

**Ejemplo**

```dax
Cajas Necesarias = ROUNDUP(Ventas[Cantidad] / 12, 0)
```

**Resultado.** 25 unidades → 3 cajas.

**Relacionadas:** [ROUND](#round) · [CEILING](#ceiling)

[↑ volver al índice](#indice)

---

### ROUNDDOWN

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Redondea siempre hacia abajo (hacia cero).

**Sintaxis**

```dax
ROUNDDOWN(<número>, <decimales>)
```

**Parámetros**

- Igual que ROUND.

**Cómo funciona.** 2.9 → 2 con 0 decimales.

**Cuándo no funciona**

- Con negativos va hacia cero: -2.9 → -2.

**Ejemplo**

```dax
Años Completos = ROUNDDOWN(YEARFRAC(Clientes[FechaRegistro], TODAY()), 0)
```

**Resultado.** Antigüedad del cliente en años cumplidos.

**Relacionadas:** [ROUND](#round) · [TRUNC](#trunc) · [INT](#int)

[↑ volver al índice](#indice)

---

### MROUND

`Matemáticas y trigonometría` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Redondea al múltiplo más cercano de un número.

**Sintaxis**

```dax
MROUND(<número>, <múltiplo>)
```

**Parámetros**

- **múltiplo**: por ejemplo 50, 100, 0.05.

**Cómo funciona.** Útil para precios "redondos" o rangos de igual tamaño.

**Cuándo no funciona**

- Número y múltiplo deben tener el mismo signo; si no, error.

**Ejemplo**

```dax
Precio Comercial = MROUND(Productos[Precio], 900)
```

**Resultado.** 45320 → 45000 (múltiplo de 900 más cercano).

**Relacionadas:** [ROUND](#round) · [CEILING](#ceiling) · [FLOOR](#floor)

[↑ volver al índice](#indice)

---

### INT

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Redondea hacia abajo al entero más cercano.

**Sintaxis**

```dax
INT(<número>)
```

**Parámetros**

- **número**: valor a convertir.

**Cómo funciona.** 3.7 → 3; -3.2 → -4 (siempre hacia abajo).

**Cuándo no funciona**

- Con negativos no es lo mismo que TRUNC.

**Ejemplo**

```dax
Edad = INT(YEARFRAC(Clientes[FechaNacimiento], TODAY()))
```

**Resultado.** Edad en años cumplidos.

**Relacionadas:** [TRUNC](#trunc) · [ROUNDDOWN](#rounddown)

[↑ volver al índice](#indice)

---

### TRUNC

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Corta los decimales sin redondear.

**Sintaxis**

```dax
TRUNC(<número> [, <decimales>])
```

**Parámetros**

- **decimales**: por defecto 0.

**Cómo funciona.** 3.79 → 3.7 con 1 decimal; -3.2 → -3.

**Cuándo no funciona**

- No redondea: 2.999 → 2.

**Ejemplo**

```dax
Tasa Truncada = TRUNC(Prestamos[Tasa], 4)
```

**Resultado.** 0.12345 → 0.1234.

**Relacionadas:** [INT](#int) · [ROUNDDOWN](#rounddown)

[↑ volver al índice](#indice)

---

### MOD

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 8

**Qué es.** Devuelve el residuo de una división.

**Sintaxis**

```dax
MOD(<número>, <divisor>)
```

**Parámetros**

- **divisor**: no puede ser 0.

**Cómo funciona.** Sirve para pares/impares, ciclos y agrupar en bloques.

**Cuándo no funciona**

- Divisor 0 → error.

**Ejemplo**

```dax
Semana Par = MOD(WEEKNUM(Calendario[Fecha]), 2) = 0
```

**Resultado.** VERDADERO en semanas pares.

**Relacionadas:** [QUOTIENT](#quotient)

[↑ volver al índice](#indice)

---

### QUOTIENT

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Parte entera de una división.

**Sintaxis**

```dax
QUOTIENT(<numerador>, <denominador>)
```

**Parámetros**

- **denominador**: distinto de cero.

**Cómo funciona.** 17 / 5 → 3.

**Cuándo no funciona**

- Denominador 0 → error.

**Ejemplo**

```dax
Docenas = QUOTIENT(Ventas[Cantidad], 12)
```

**Resultado.** Docenas completas vendidas.

**Relacionadas:** [MOD](#mod) · [INT](#int)

[↑ volver al índice](#indice)

---

### ABS

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 7

**Qué es.** Valor absoluto (sin signo).

**Sintaxis**

```dax
ABS(<número>)
```

**Parámetros**

- **número**: cualquier número.

**Cómo funciona.** -5 → 5. Muy usada para errores de pronóstico (MAE) y desviaciones.

**Cuándo no funciona**

- Pierde el sentido de la dirección (sobre o bajo la meta).

**Ejemplo**

```dax
Error Absoluto = ABS([Ventas Totales] - [Pronóstico])
```

**Resultado.** Diferencia sin signo entre real y pronóstico.

**Relacionadas:** [SIGN](#sign)

[↑ volver al índice](#indice)

---

### SIGN

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve 1 si es positivo, -1 si es negativo y 0 si es cero.

**Sintaxis**

```dax
SIGN(<número>)
```

**Parámetros**

- **número**: valor a evaluar.

**Cómo funciona.** Útil para colores condicionales y conteos de subidas/bajadas.

**Cuándo no funciona**

- BLANK se trata como 0.

**Ejemplo**

```dax
Dirección = SIGN([Variación])
```

**Resultado.** 1, 0 o -1.

**Relacionadas:** [ABS](#abs)

[↑ volver al índice](#indice)

---

### POWER

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Eleva un número a una potencia.

**Sintaxis**

```dax
POWER(<base>, <exponente>)
<base> ^ <exponente>
```

**Parámetros**

- **exponente**: puede ser decimal (raíces) o negativo.

**Cómo funciona.** Base de interés compuesto y tasas equivalentes.

**Cuándo no funciona**

- Base negativa con exponente decimal → error.

**Ejemplo**

```dax
Tasa Mensual Equivalente = POWER(1 + [Tasa Efectiva Anual], 1 / 12) - 1
```

**Resultado.** 12 % EA → 0.949 % mensual.

**Relacionadas:** [SQRT](#sqrt) · [EXP](#exp) · [EFFECT](11-financieras.md#effect)

[↑ volver al índice](#indice)

---

### SQRT

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 7

**Qué es.** Raíz cuadrada.

**Sintaxis**

```dax
SQRT(<número>)
```

**Parámetros**

- **número**: no negativo.

**Cómo funciona.** Necesaria para errores estándar y desviaciones calculadas a mano.

**Cuándo no funciona**

- Número negativo → error.

**Ejemplo**

```dax
Error Estándar = DIVIDE(STDEV.S(Ventas[Monto]), SQRT(COUNTROWS(Ventas)))
```

**Resultado.** Error estándar del monto promedio.

**Relacionadas:** [POWER](#power) · [STDEV.S](12-estadisticas.md#stdevs)

[↑ volver al índice](#indice)

---

### EXP

`Matemáticas y trigonometría` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6, 7

**Qué es.** Número e elevado a una potencia.

**Sintaxis**

```dax
EXP(<número>)
```

**Parámetros**

- **número**: exponente.

**Cómo funciona.** Capitalización continua y para deshacer logaritmos (modelos log-lineales).

**Cuándo no funciona**

- Exponentes muy grandes desbordan.

**Ejemplo**

```dax
Valor Continuo = [Capital] * EXP([Tasa] * [Años])
```

**Resultado.** Capital con interés compuesto continuo.

**Relacionadas:** [LN](#ln) · [POWER](#power)

[↑ volver al índice](#indice)

---

### LN

`Matemáticas y trigonometría` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 7

**Qué es.** Logaritmo natural.

**Sintaxis**

```dax
LN(<número>)
```

**Parámetros**

- **número**: mayor que cero.

**Cómo funciona.** Para log-retornos y transformar variables sesgadas (ingreso, ventas).

**Cuándo no funciona**

- Cero o negativo → error. Filtrar o sumar una constante antes.

**Ejemplo**

```dax
Log Retorno = LN(DIVIDE([Precio Hoy], [Precio Ayer]))
```

**Resultado.** Retorno logarítmico diario.

**Relacionadas:** [EXP](#exp) · [LOG](#log) · [LOG10](#log10)

[↑ volver al índice](#indice)

---

### LOG

`Matemáticas y trigonometría` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Logaritmo en la base indicada.

**Sintaxis**

```dax
LOG(<número> [, <base>])
```

**Parámetros**

- **base**: por defecto 10.

**Cómo funciona.** Escalas logarítmicas y tiempos de duplicación (base 2).

**Cuándo no funciona**

- Número ≤ 0 → error.

**Ejemplo**

```dax
Duplicaciones = LOG([Valor Final] / [Valor Inicial], 2)
```

**Resultado.** Cuántas veces se duplicó el valor.

**Relacionadas:** [LN](#ln) · [LOG10](#log10)

[↑ volver al índice](#indice)

---

### LOG10

`Matemáticas y trigonometría` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Logaritmo en base 10.

**Sintaxis**

```dax
LOG10(<número>)
```

**Parámetros**

- **número**: mayor que cero.

**Cómo funciona.** Ordenes de magnitud.

**Cuándo no funciona**

- Número ≤ 0 → error.

**Ejemplo**

```dax
Orden Magnitud = INT(LOG10(Ventas[Monto]))
```

**Resultado.** 6 para montos de millones.

**Relacionadas:** [LOG](#log) · [LN](#ln)

[↑ volver al índice](#indice)

---

### CEILING

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Redondea hacia arriba al múltiplo indicado.

**Sintaxis**

```dax
CEILING(<número>, <múltiplo>)
```

**Parámetros**

- **múltiplo**: tamaño del escalón.

**Cómo funciona.** Para rangos o "buckets" de igual ancho.

**Cuándo no funciona**

- Signos distintos entre número y múltiplo pueden dar error.

**Ejemplo**

```dax
Rango Precio = CEILING(Productos[Precio], 50000)
```

**Resultado.** 123000 → 150000 (rango "hasta 150 mil").

**Relacionadas:** [FLOOR](#floor) · [MROUND](#mround)

[↑ volver al índice](#indice)

---

### FLOOR

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Redondea hacia abajo al múltiplo indicado.

**Sintaxis**

```dax
FLOOR(<número>, <múltiplo>)
```

**Parámetros**

- **múltiplo**: tamaño del escalón.

**Cómo funciona.** Construye intervalos de histograma.

**Cuándo no funciona**

- Múltiplo 0 → error.

**Ejemplo**

```dax
Grupo Edad = FLOOR(Clientes[Edad], 10)
```

**Resultado.** 37 → 30 (grupo 30-39).

**Relacionadas:** [CEILING](#ceiling)

[↑ volver al índice](#indice)

---

### RAND

`Matemáticas y trigonometría` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 7

**Qué es.** Número aleatorio entre 0 y 1.

**Sintaxis**

```dax
RAND()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** En columnas calculadas se genera al actualizar; sirve para muestras y simulaciones.

**Cuándo no funciona**

- Cambia en cada actualización: los resultados no se pueden reproducir.

**Ejemplo**

```dax
En Muestra = RAND() < 0.1
```

**Resultado.** Marca aproximadamente el 10 % de filas.

**Relacionadas:** [RANDBETWEEN](#randbetween) · [SAMPLE](12-estadisticas.md#sample)

[↑ volver al índice](#indice)

---

### RANDBETWEEN

`Matemáticas y trigonometría` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Columna calculada, Tabla calculada · **Sesión:** 7, 8

**Qué es.** Entero aleatorio entre dos valores.

**Sintaxis**

```dax
RANDBETWEEN(<inferior>, <superior>)
```

**Parámetros**

- **inferior, superior**: enteros.

**Cómo funciona.** Útil para generar datos de prueba.

**Cuándo no funciona**

- No reproducible entre actualizaciones.

**Ejemplo**

```dax
Datos Prueba =
ADDCOLUMNS(GENERATESERIES(1, 100), "Venta", RANDBETWEEN(10000, 500000))
```

**Resultado.** 100 filas con ventas aleatorias.

**Relacionadas:** [RAND](#rand) · [GENERATESERIES](13-tablas.md#generateseries)

[↑ volver al índice](#indice)

---

### PI

`Matemáticas y trigonometría` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve el número π (3.14159...).

**Sintaxis**

```dax
PI()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Para cálculos geométricos y distancias.

**Cuándo no funciona**

- Sin casos de error.

**Ejemplo**

```dax
Radianes = Sedes[Latitud] * PI() / 180
```

**Resultado.** Latitud en radianes (para fórmula de distancia Haversine con SIN, COS, ACOS).

**Relacionadas:** `RADIANS` · `SIN` · `COS`

[↑ volver al índice](#indice)

---

