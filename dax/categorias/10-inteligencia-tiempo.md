# Inteligencia de tiempo

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Comparan y acumulan periodos (acumulado del año, mismo periodo del año anterior, móviles, saldos). Todas necesitan una tabla calendario continua, relacionada con los hechos y marcada como tabla de fechas.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [TOTALYTD](#totalytd) | Acumulado desde el inicio del año hasta la fecha del contexto (Year To Date). | Intermedio | 4 |
| [TOTALQTD](#totalqtd) | Acumulado desde el inicio del trimestre (Quarter To Date). | Intermedio | 4 |
| [TOTALMTD](#totalmtd) | Acumulado desde el inicio del mes (Month To Date). | Intermedio | 4 |
| [DATESYTD](#datesytd) | Devuelve la tabla de fechas desde el inicio del año hasta la última fecha del contexto. | Intermedio | 4 |
| [DATESQTD](#datesqtd) | Fechas desde el inicio del trimestre hasta la última fecha del contexto. | Intermedio | 4 |
| [DATESMTD](#datesmtd) | Fechas desde el inicio del mes hasta la última fecha del contexto. | Intermedio | 4 |
| [SAMEPERIODLASTYEAR](#sameperiodlastyear) | Desplaza las fechas del contexto exactamente un año atrás. | Intermedio | 4, 5 |
| [DATEADD](#dateadd) | Desplaza las fechas del contexto un número de días, meses, trimestres o años. | Intermedio | 4, 5 |
| [PARALLELPERIOD](#parallelperiod) | Devuelve el periodo completo (mes, trimestre o año) desplazado n intervalos. | Intermedio | 5 |
| [PREVIOUSMONTH](#previousmonth) | Todas las fechas del mes anterior al primer día del contexto. | Intermedio | 4, 5 |
| [PREVIOUSQUARTER](#previousquarter) | Todas las fechas del trimestre anterior. | Intermedio | 5 |
| [PREVIOUSYEAR](#previousyear) | Todas las fechas del año anterior. | Intermedio | 5 |
| [PREVIOUSDAY](#previousday) | El día anterior al primer día del contexto. | Intermedio | 5 |
| [NEXTMONTH](#nextmonth) | Todas las fechas del mes siguiente. | Intermedio | 5 |
| [NEXTQUARTER](#nextquarter) | Todas las fechas del trimestre siguiente. | Intermedio | Complementaria |
| [NEXTYEAR](#nextyear) | Todas las fechas del año siguiente. | Intermedio | Complementaria |
| [NEXTDAY](#nextday) | El día siguiente al último día del contexto. | Intermedio | Complementaria |
| [DATESBETWEEN](#datesbetween) | Fechas entre una fecha inicial y una final (ambas incluidas). | Intermedio | 4 |
| [DATESINPERIOD](#datesinperiod) | Fechas desde una fecha dada, hacia atrás o adelante, por un número de intervalos. | Intermedio | 4, 5 |
| [FIRSTDATE](#firstdate) | Primera fecha del contexto actual (como tabla de una fila). | Intermedio | 4 |
| [LASTDATE](#lastdate) | Última fecha del contexto actual (como tabla de una fila). | Intermedio | 4 |
| [FIRSTNONBLANK](#firstnonblank) | Primer valor de una columna para el que una expresión no es vacía. | Avanzado | 5 |
| [LASTNONBLANK](#lastnonblank) | Último valor de una columna para el que una expresión no es vacía. | Avanzado | 5 |
| [STARTOFMONTH](#startofmonth) | Primera fecha del mes del contexto. | Intermedio | 4 |
| [STARTOFQUARTER](#startofquarter) | Primera fecha del trimestre del contexto. | Intermedio | Complementaria |
| [STARTOFYEAR](#startofyear) | Primera fecha del año del contexto. | Intermedio | 4 |
| [ENDOFMONTH](#endofmonth) | Última fecha del mes del contexto. | Intermedio | 4 |
| [ENDOFQUARTER](#endofquarter) | Última fecha del trimestre del contexto. | Intermedio | Complementaria |
| [ENDOFYEAR](#endofyear) | Última fecha del año del contexto. | Intermedio | 4 |
| [OPENINGBALANCEMONTH](#openingbalancemonth) | Valor de una expresión al cierre del mes anterior (saldo de apertura del mes). | Avanzado | 5 |
| [CLOSINGBALANCEMONTH](#closingbalancemonth) | Valor de una expresión en el último día del mes (saldo de cierre). | Avanzado | 5 |
| [OPENINGBALANCEYEAR](#openingbalanceyear) | Saldo al cierre del año anterior (apertura del año). | Avanzado | Complementaria |
| [CLOSINGBALANCEYEAR](#closingbalanceyear) | Saldo al último día del año. | Avanzado | Complementaria |

## Fichas

### TOTALYTD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Acumulado desde el inicio del año hasta la fecha del contexto (Year To Date).

**Sintaxis**

```dax
TOTALYTD(<expresión>, <columna_fechas> [, <filtro>] [, <fin_año>])
```

**Parámetros**

- **columna_fechas**: columna de la tabla calendario.
- **filtro**: filtro adicional opcional.
- **fin_año**: texto "mm-dd" para años fiscales, por ejemplo "06-30".

**Cómo funciona.** Atajo de `CALCULATE(<expresión>, DATESYTD(<columna_fechas>))`.

**Cuándo no funciona**

- Si se usa la columna de fecha de la tabla de hechos en lugar del calendario, salta los días sin ventas y falla en algunos contextos.
- Si el calendario no tiene años completos, el acumulado se corta.

**Ejemplo**

```dax
Ventas YTD = TOTALYTD([Ventas Totales], Calendario[Fecha])
```

**Resultado.** En marzo muestra enero + febrero + marzo.

**Relacionadas:** [DATESYTD](#datesytd) · [TOTALQTD](#totalqtd) · [TOTALMTD](#totalmtd)

[↑ volver al índice](#indice)

---

### TOTALQTD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Acumulado desde el inicio del trimestre (Quarter To Date).

**Sintaxis**

```dax
TOTALQTD(<expresión>, <columna_fechas> [, <filtro>])
```

**Parámetros**

- Igual que TOTALYTD, sin fin de año.

**Cómo funciona.** Atajo de CALCULATE + DATESQTD.

**Cuándo no funciona**

- Mismos requisitos de calendario.

**Ejemplo**

```dax
Ventas QTD = TOTALQTD([Ventas Totales], Calendario[Fecha])
```

**Resultado.** En mayo muestra abril + mayo.

**Relacionadas:** [DATESQTD](#datesqtd) · [TOTALYTD](#totalytd)

[↑ volver al índice](#indice)

---

### TOTALMTD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Acumulado desde el inicio del mes (Month To Date).

**Sintaxis**

```dax
TOTALMTD(<expresión>, <columna_fechas> [, <filtro>])
```

**Parámetros**

- Igual que TOTALQTD.

**Cómo funciona.** Útil a nivel diario.

**Cuándo no funciona**

- A nivel de mes completo da lo mismo que la medida normal.

**Ejemplo**

```dax
Ventas MTD = TOTALMTD([Ventas Totales], Calendario[Fecha])
```

**Resultado.** El día 10 suma del 1 al 10 del mes.

**Relacionadas:** [DATESMTD](#datesmtd) · [TOTALYTD](#totalytd)

[↑ volver al índice](#indice)

---

### DATESYTD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Devuelve la tabla de fechas desde el inicio del año hasta la última fecha del contexto.

**Sintaxis**

```dax
DATESYTD(<columna_fechas> [, <fin_año>])
```

**Parámetros**

- **fin_año**: "mm-dd" para año fiscal.

**Cómo funciona.** Se usa como filtro de CALCULATE; más flexible que TOTALYTD porque se combina con otros filtros.

**Cuándo no funciona**

- Por sí sola no es una medida: debe ir dentro de CALCULATE o de un iterador.

**Ejemplo**

```dax
Margen YTD = CALCULATE([Margen Total], DATESYTD(Calendario[Fecha]))
Ventas YTD Fiscal = CALCULATE([Ventas Totales], DATESYTD(Calendario[Fecha], "06-30"))
```

**Resultado.** Margen acumulado del año; y acumulado de año fiscal julio-junio.

**Relacionadas:** [TOTALYTD](#totalytd) · [DATESQTD](#datesqtd) · [DATESMTD](#datesmtd)

[↑ volver al índice](#indice)

---

### DATESQTD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Fechas desde el inicio del trimestre hasta la última fecha del contexto.

**Sintaxis**

```dax
DATESQTD(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Filtro para acumulados trimestrales.

**Cuándo no funciona**

- Igual que DATESYTD.

**Ejemplo**

```dax
Costo QTD = CALCULATE([Costo Total], DATESQTD(Calendario[Fecha]))
```

**Resultado.** Costo acumulado del trimestre.

**Relacionadas:** [DATESYTD](#datesytd) · [TOTALQTD](#totalqtd)

[↑ volver al índice](#indice)

---

### DATESMTD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Fechas desde el inicio del mes hasta la última fecha del contexto.

**Sintaxis**

```dax
DATESMTD(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Filtro para acumulados mensuales.

**Cuándo no funciona**

- Igual que DATESYTD.

**Ejemplo**

```dax
Unidades MTD = CALCULATE(SUM(Ventas[Cantidad]), DATESMTD(Calendario[Fecha]))
```

**Resultado.** Unidades acumuladas del mes.

**Relacionadas:** [DATESYTD](#datesytd) · [TOTALMTD](#totalmtd)

[↑ volver al índice](#indice)

---

### SAMEPERIODLASTYEAR

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4, 5

**Qué es.** Desplaza las fechas del contexto exactamente un año atrás.

**Sintaxis**

```dax
SAMEPERIODLASTYEAR(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Equivale a `DATEADD(<fechas>, -1, YEAR)`. Base de las comparaciones año contra año.

**Cuándo no funciona**

- Si el calendario no incluye el año anterior completo, el resultado queda vacío o incompleto.
- En el año en curso compara meses completos del año pasado contra meses parciales de este año (ver patrón de "fecha con datos").

**Ejemplo**

```dax
Ventas AA = CALCULATE([Ventas Totales], SAMEPERIODLASTYEAR(Calendario[Fecha]))
Var % AA = DIVIDE([Ventas Totales] - [Ventas AA], [Ventas AA])
```

**Resultado.** Ventas del año anterior y crecimiento interanual.

**Relacionadas:** [DATEADD](#dateadd) · [PARALLELPERIOD](#parallelperiod) · [PREVIOUSYEAR](#previousyear)

[↑ volver al índice](#indice)

---

### DATEADD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4, 5

**Qué es.** Desplaza las fechas del contexto un número de días, meses, trimestres o años.

**Sintaxis**

```dax
DATEADD(<columna_fechas>, <número_intervalos>, <intervalo>)
```

**Parámetros**

- **número_intervalos**: negativo hacia atrás, positivo hacia adelante.
- **intervalo**: `DAY`, `MONTH`, `QUARTER`, `YEAR`.

**Cómo funciona.** Mantiene la misma "forma" del periodo: si el contexto es un mes, devuelve el mes desplazado.

**Cuándo no funciona**

- Las fechas desplazadas deben existir en el calendario; si caen fuera, desaparecen.
- Requiere fechas continuas (no funciona bien sobre la columna de fecha de los hechos).

**Ejemplo**

```dax
Ventas Mes Anterior = CALCULATE([Ventas Totales], DATEADD(Calendario[Fecha], -1, MONTH))
```

**Resultado.** En julio muestra las ventas de junio.

**Relacionadas:** [SAMEPERIODLASTYEAR](#sameperiodlastyear) · [PARALLELPERIOD](#parallelperiod) · [PREVIOUSMONTH](#previousmonth)

[↑ volver al índice](#indice)

---

### PARALLELPERIOD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Devuelve el periodo completo (mes, trimestre o año) desplazado n intervalos.

**Sintaxis**

```dax
PARALLELPERIOD(<columna_fechas>, <número_intervalos>, <intervalo>)
```

**Parámetros**

- **intervalo**: `MONTH`, `QUARTER`, `YEAR`.

**Cómo funciona.** A diferencia de DATEADD, siempre toma el periodo completo. Si el contexto es un día de marzo y el intervalo es YEAR -1, devuelve todo el año anterior.

**Cuándo no funciona**

- No sirve para comparar "hasta la misma fecha": para eso DATEADD o SAMEPERIODLASTYEAR.

**Ejemplo**

```dax
Ventas Año Anterior Completo =
CALCULATE([Ventas Totales], PARALLELPERIOD(Calendario[Fecha], -1, YEAR))
```

**Resultado.** En cada mes de 2025 muestra el total de 2024.

**Relacionadas:** [DATEADD](#dateadd) · [SAMEPERIODLASTYEAR](#sameperiodlastyear)

[↑ volver al índice](#indice)

---

### PREVIOUSMONTH

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4, 5

**Qué es.** Todas las fechas del mes anterior al primer día del contexto.

**Sintaxis**

```dax
PREVIOUSMONTH(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Devuelve el mes anterior completo.

**Cuándo no funciona**

- A nivel de año devuelve diciembre del año anterior, no el año anterior.

**Ejemplo**

```dax
Ventas MA = CALCULATE([Ventas Totales], PREVIOUSMONTH(Calendario[Fecha]))
```

**Resultado.** Ventas del mes anterior.

**Relacionadas:** [NEXTMONTH](#nextmonth) · [DATEADD](#dateadd) · [PREVIOUSQUARTER](#previousquarter)

[↑ volver al índice](#indice)

---

### PREVIOUSQUARTER

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Todas las fechas del trimestre anterior.

**Sintaxis**

```dax
PREVIOUSQUARTER(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Trimestre anterior completo.

**Cuándo no funciona**

- Igual que PREVIOUSMONTH.

**Ejemplo**

```dax
Ventas TA = CALCULATE([Ventas Totales], PREVIOUSQUARTER(Calendario[Fecha]))
```

**Resultado.** Ventas del trimestre anterior.

**Relacionadas:** [PREVIOUSMONTH](#previousmonth) · [PREVIOUSYEAR](#previousyear)

[↑ volver al índice](#indice)

---

### PREVIOUSYEAR

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Todas las fechas del año anterior.

**Sintaxis**

```dax
PREVIOUSYEAR(<columna_fechas> [, <fin_año>])
```

**Parámetros**

- **fin_año**: para años fiscales.

**Cómo funciona.** Año anterior completo, sin importar el mes del contexto.

**Cuándo no funciona**

- No es "hasta la misma fecha"; para eso SAMEPERIODLASTYEAR.

**Ejemplo**

```dax
Ventas Año Previo = CALCULATE([Ventas Totales], PREVIOUSYEAR(Calendario[Fecha]))
```

**Resultado.** Total del año anterior.

**Relacionadas:** [SAMEPERIODLASTYEAR](#sameperiodlastyear) · [PARALLELPERIOD](#parallelperiod)

[↑ volver al índice](#indice)

---

### PREVIOUSDAY

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** El día anterior al primer día del contexto.

**Sintaxis**

```dax
PREVIOUSDAY(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Útil para variaciones diarias (precios, saldos).

**Cuándo no funciona**

- Si el día anterior fue festivo sin datos, devuelve vacío; para "último día con datos" usar LASTNONBLANK.

**Ejemplo**

```dax
Precio Ayer = CALCULATE(AVERAGE(Precios[Valor]), PREVIOUSDAY(Calendario[Fecha]))
```

**Resultado.** Precio del día anterior.

**Relacionadas:** [NEXTDAY](#nextday) · [LASTNONBLANK](#lastnonblank)

[↑ volver al índice](#indice)

---

### NEXTMONTH

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Todas las fechas del mes siguiente.

**Sintaxis**

```dax
NEXTMONTH(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Para comparar contra presupuestos o pronósticos futuros.

**Cuándo no funciona**

- Si el calendario termina hoy, el mes siguiente no existe.

**Ejemplo**

```dax
Pronóstico Mes Siguiente = CALCULATE(SUM(Pronostico[Valor]), NEXTMONTH(Calendario[Fecha]))
```

**Resultado.** Pronóstico del mes que viene.

**Relacionadas:** [PREVIOUSMONTH](#previousmonth) · [NEXTQUARTER](#nextquarter) · [NEXTYEAR](#nextyear)

[↑ volver al índice](#indice)

---

### NEXTQUARTER

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Todas las fechas del trimestre siguiente.

**Sintaxis**

```dax
NEXTQUARTER(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Igual a NEXTMONTH con trimestres.

**Cuándo no funciona**

- Calendario sin fechas futuras → vacío.

**Ejemplo**

```dax
Meta T+1 = CALCULATE(SUM(Metas[Meta]), NEXTQUARTER(Calendario[Fecha]))
```

**Resultado.** Meta del siguiente trimestre.

**Relacionadas:** [NEXTMONTH](#nextmonth) · [NEXTYEAR](#nextyear)

[↑ volver al índice](#indice)

---

### NEXTYEAR

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Todas las fechas del año siguiente.

**Sintaxis**

```dax
NEXTYEAR(<columna_fechas> [, <fin_año>])
```

**Parámetros**

- **fin_año**: para años fiscales.

**Cómo funciona.** Igual a NEXTMONTH con años.

**Cuándo no funciona**

- Calendario sin fechas futuras → vacío.

**Ejemplo**

```dax
Presupuesto Año Siguiente = CALCULATE(SUM(Presupuesto[Valor]), NEXTYEAR(Calendario[Fecha]))
```

**Resultado.** Presupuesto del próximo año.

**Relacionadas:** [NEXTQUARTER](#nextquarter) · [PREVIOUSYEAR](#previousyear)

[↑ volver al índice](#indice)

---

### NEXTDAY

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** El día siguiente al último día del contexto.

**Sintaxis**

```dax
NEXTDAY(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Para comparar con el día siguiente.

**Cuándo no funciona**

- Fuera del rango del calendario → vacío.

**Ejemplo**

```dax
Ventas Mañana = CALCULATE([Ventas Totales], NEXTDAY(Calendario[Fecha]))
```

**Resultado.** Ventas del día siguiente.

**Relacionadas:** [PREVIOUSDAY](#previousday)

[↑ volver al índice](#indice)

---

### DATESBETWEEN

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Fechas entre una fecha inicial y una final (ambas incluidas).

**Sintaxis**

```dax
DATESBETWEEN(<columna_fechas>, <fecha_inicio>, <fecha_fin>)
```

**Parámetros**

- **fecha_inicio / fecha_fin**: si es BLANK, se toma la primera / última fecha de la columna.

**Cómo funciona.** Selección personalizada de rangos (por ejemplo, campañas o acumulados desde siempre).

**Cuándo no funciona**

- Si fecha_inicio > fecha_fin devuelve tabla vacía.

**Ejemplo**

```dax
Ventas Acumuladas Históricas =
CALCULATE([Ventas Totales],
    DATESBETWEEN(Calendario[Fecha], BLANK(), MAX(Calendario[Fecha])))
```

**Resultado.** Acumulado desde el primer día hasta la fecha del contexto.

**Relacionadas:** [DATESINPERIOD](#datesinperiod) · [FILTER](02-filtro.md#filter)

[↑ volver al índice](#indice)

---

### DATESINPERIOD

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4, 5

**Qué es.** Fechas desde una fecha dada, hacia atrás o adelante, por un número de intervalos.

**Sintaxis**

```dax
DATESINPERIOD(<columna_fechas>, <fecha_inicio>, <número_intervalos>, <intervalo>)
```

**Parámetros**

- **número_intervalos**: negativo = hacia atrás.
- **intervalo**: `DAY`, `MONTH`, `QUARTER`, `YEAR`.

**Cómo funciona.** Ideal para promedios y totales móviles ("últimos 3 meses", "últimos 12 meses").

**Cuándo no funciona**

- Para promedios móviles hay que dividir por el número de meses con datos, no siempre por 3.

**Ejemplo**

```dax
Ventas Últimos 12M =
CALCULATE([Ventas Totales],
    DATESINPERIOD(Calendario[Fecha], MAX(Calendario[Fecha]), -12, MONTH))

Promedio Móvil 3M =
DIVIDE(
    CALCULATE([Ventas Totales], DATESINPERIOD(Calendario[Fecha], MAX(Calendario[Fecha]), -3, MONTH)),
    3)
```

**Resultado.** Total móvil anual y promedio móvil trimestral.

**Relacionadas:** [DATESBETWEEN](#datesbetween) · [DATEADD](#dateadd) · [WINDOW](14-ventana.md#window)

[↑ volver al índice](#indice)

---

### FIRSTDATE

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Primera fecha del contexto actual (como tabla de una fila).

**Sintaxis**

```dax
FIRSTDATE(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna de fechas.

**Cómo funciona.** Se puede usar como escalar o como filtro de CALCULATE.

**Cuándo no funciona**

- Devuelve una tabla; para cálculos simples MIN(Calendario[Fecha]) es equivalente y más claro.

**Ejemplo**

```dax
Saldo Inicial Mes = CALCULATE(SUM(Saldos[Valor]), FIRSTDATE(Calendario[Fecha]))
```

**Resultado.** Saldo del primer día del mes.

**Relacionadas:** [LASTDATE](#lastdate) · [MIN](01-agregacion.md#min) · [STARTOFMONTH](#startofmonth)

[↑ volver al índice](#indice)

---

### LASTDATE

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Última fecha del contexto actual (como tabla de una fila).

**Sintaxis**

```dax
LASTDATE(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna de fechas.

**Cómo funciona.** Para saldos de cierre (inventarios, cartera) que no se suman en el tiempo.

**Cuándo no funciona**

- Si el último día del mes no tiene datos, el saldo sale vacío: usar LASTNONBLANK.

**Ejemplo**

```dax
Inventario Cierre = CALCULATE(SUM(Inventario[Unidades]), LASTDATE(Calendario[Fecha]))
```

**Resultado.** Unidades en inventario al cierre del periodo.

**Relacionadas:** [FIRSTDATE](#firstdate) · [LASTNONBLANK](#lastnonblank) · [CLOSINGBALANCEMONTH](#closingbalancemonth)

[↑ volver al índice](#indice)

---

### FIRSTNONBLANK

`Inteligencia de tiempo` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Primer valor de una columna para el que una expresión no es vacía.

**Sintaxis**

```dax
FIRSTNONBLANK(<columna>, <expresión>)
```

**Parámetros**

- **columna**: normalmente fechas.
- **expresión**: lo que debe tener valor.

**Cómo funciona.** Encuentra la primera fecha con datos.

**Cuándo no funciona**

- Recorre la columna en orden ascendente; en columnas no ordenables por valor puede no dar lo esperado.

**Ejemplo**

```dax
Primer Día con Ventas = FIRSTNONBLANK(Calendario[Fecha], [Ventas Totales])
```

**Resultado.** Fecha de la primera venta del periodo.

**Relacionadas:** [LASTNONBLANK](#lastnonblank) · [FIRSTDATE](#firstdate)

[↑ volver al índice](#indice)

---

### LASTNONBLANK

`Inteligencia de tiempo` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Último valor de una columna para el que una expresión no es vacía.

**Sintaxis**

```dax
LASTNONBLANK(<columna>, <expresión>)
```

**Parámetros**

- **columna / expresión**: como FIRSTNONBLANK.

**Cómo funciona.** Patrón clásico de "último saldo disponible".

**Cuándo no funciona**

- La expresión debe ser una medida o CALCULATE(...) para que haya transición de contexto; con una columna desnuda no filtra.

**Ejemplo**

```dax
Último Saldo =
CALCULATE(SUM(Saldos[Valor]), LASTNONBLANK(Calendario[Fecha], CALCULATE(SUM(Saldos[Valor]))))
```

**Resultado.** El saldo del último día que tiene registro.

**Relacionadas:** [FIRSTNONBLANK](#firstnonblank) · [LASTDATE](#lastdate)

[↑ volver al índice](#indice)

---

### STARTOFMONTH

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Primera fecha del mes del contexto.

**Sintaxis**

```dax
STARTOFMONTH(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Igual que STARTOFQUARTER y STARTOFYEAR para sus periodos.

**Cuándo no funciona**

- Devuelve tabla; envolver en MIN o usar en CALCULATE.

**Ejemplo**

```dax
Inicio Mes = STARTOFMONTH(Calendario[Fecha])
```

**Resultado.** 2025-07-01.

**Relacionadas:** [ENDOFMONTH](#endofmonth) · [STARTOFQUARTER](#startofquarter) · [STARTOFYEAR](#startofyear)

[↑ volver al índice](#indice)

---

### STARTOFQUARTER

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Primera fecha del trimestre del contexto.

**Sintaxis**

```dax
STARTOFQUARTER(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Igual a STARTOFMONTH.

**Cuándo no funciona**

- Devuelve tabla.

**Ejemplo**

```dax
Inicio Trimestre = STARTOFQUARTER(Calendario[Fecha])
```

**Resultado.** 2025-07-01 para cualquier fecha del T3.

**Relacionadas:** [STARTOFMONTH](#startofmonth) · [ENDOFQUARTER](#endofquarter)

[↑ volver al índice](#indice)

---

### STARTOFYEAR

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Primera fecha del año del contexto.

**Sintaxis**

```dax
STARTOFYEAR(<columna_fechas> [, <fin_año>])
```

**Parámetros**

- **fin_año**: para años fiscales.

**Cómo funciona.** Igual a STARTOFMONTH.

**Cuándo no funciona**

- Devuelve tabla.

**Ejemplo**

```dax
Inicio Año = STARTOFYEAR(Calendario[Fecha])
```

**Resultado.** 2025-01-01.

**Relacionadas:** [ENDOFYEAR](#endofyear)

[↑ volver al índice](#indice)

---

### ENDOFMONTH

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Última fecha del mes del contexto.

**Sintaxis**

```dax
ENDOFMONTH(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Para saldos de fin de mes.

**Cuándo no funciona**

- Devuelve tabla.

**Ejemplo**

```dax
Cartera Fin de Mes = CALCULATE(SUM(Cartera[Saldo]), ENDOFMONTH(Calendario[Fecha]))
```

**Resultado.** Saldo de cartera al último día de cada mes.

**Relacionadas:** [STARTOFMONTH](#startofmonth) · [EOMONTH](09-fecha-hora.md#eomonth) · [CLOSINGBALANCEMONTH](#closingbalancemonth)

[↑ volver al índice](#indice)

---

### ENDOFQUARTER

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Última fecha del trimestre del contexto.

**Sintaxis**

```dax
ENDOFQUARTER(<columna_fechas>)
```

**Parámetros**

- **columna_fechas**: columna del calendario.

**Cómo funciona.** Igual a ENDOFMONTH.

**Cuándo no funciona**

- Devuelve tabla.

**Ejemplo**

```dax
Fin Trimestre = ENDOFQUARTER(Calendario[Fecha])
```

**Resultado.** 2025-09-30.

**Relacionadas:** [ENDOFMONTH](#endofmonth) · [ENDOFYEAR](#endofyear)

[↑ volver al índice](#indice)

---

### ENDOFYEAR

`Inteligencia de tiempo` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Última fecha del año del contexto.

**Sintaxis**

```dax
ENDOFYEAR(<columna_fechas> [, <fin_año>])
```

**Parámetros**

- **fin_año**: para años fiscales.

**Cómo funciona.** Igual a ENDOFMONTH.

**Cuándo no funciona**

- Devuelve tabla.

**Ejemplo**

```dax
Fin Año = ENDOFYEAR(Calendario[Fecha])
```

**Resultado.** 2025-12-31.

**Relacionadas:** [STARTOFYEAR](#startofyear)

[↑ volver al índice](#indice)

---

### OPENINGBALANCEMONTH

`Inteligencia de tiempo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Valor de una expresión al cierre del mes anterior (saldo de apertura del mes).

**Sintaxis**

```dax
OPENINGBALANCEMONTH(<expresión>, <columna_fechas> [, <filtro>])
```

**Parámetros**

- **expresión**: normalmente un saldo.

**Cómo funciona.** Evalúa la expresión en el último día del mes anterior. Existen también OPENINGBALANCEQUARTER y OPENINGBALANCEYEAR.

**Cuándo no funciona**

- Si ese día no tiene registro, devuelve vacío (los saldos deberían cargarse a diario o usar LASTNONBLANK).

**Ejemplo**

```dax
Saldo Apertura = OPENINGBALANCEMONTH(SUM(Saldos[Valor]), Calendario[Fecha])
```

**Resultado.** Saldo con el que arranca cada mes.

**Relacionadas:** [CLOSINGBALANCEMONTH](#closingbalancemonth) · [OPENINGBALANCEYEAR](#openingbalanceyear)

[↑ volver al índice](#indice)

---

### CLOSINGBALANCEMONTH

`Inteligencia de tiempo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 5

**Qué es.** Valor de una expresión en el último día del mes (saldo de cierre).

**Sintaxis**

```dax
CLOSINGBALANCEMONTH(<expresión>, <columna_fechas> [, <filtro>])
```

**Parámetros**

- **expresión**: saldo a evaluar.

**Cómo funciona.** Existen también CLOSINGBALANCEQUARTER y CLOSINGBALANCEYEAR.

**Cuándo no funciona**

- Mismo problema que OPENINGBALANCEMONTH si el último día no tiene dato.

**Ejemplo**

```dax
Saldo Cierre = CLOSINGBALANCEMONTH(SUM(Saldos[Valor]), Calendario[Fecha])
```

**Resultado.** Saldo del último día de cada mes.

**Relacionadas:** [OPENINGBALANCEMONTH](#openingbalancemonth) · [CLOSINGBALANCEYEAR](#closingbalanceyear) · [ENDOFMONTH](#endofmonth)

[↑ volver al índice](#indice)

---

### OPENINGBALANCEYEAR

`Inteligencia de tiempo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Saldo al cierre del año anterior (apertura del año).

**Sintaxis**

```dax
OPENINGBALANCEYEAR(<expresión>, <columna_fechas> [, <filtro>] [, <fin_año>])
```

**Parámetros**

- **fin_año**: para años fiscales.

**Cómo funciona.** Igual a OPENINGBALANCEMONTH a nivel anual.

**Cuándo no funciona**

- 31 de diciembre sin datos → vacío.

**Ejemplo**

```dax
Patrimonio Inicial = OPENINGBALANCEYEAR(SUM(Balance[Patrimonio]), Calendario[Fecha])
```

**Resultado.** Patrimonio al inicio del año.

**Relacionadas:** [CLOSINGBALANCEYEAR](#closingbalanceyear)

[↑ volver al índice](#indice)

---

### CLOSINGBALANCEYEAR

`Inteligencia de tiempo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Saldo al último día del año.

**Sintaxis**

```dax
CLOSINGBALANCEYEAR(<expresión>, <columna_fechas> [, <filtro>] [, <fin_año>])
```

**Parámetros**

- **fin_año**: para años fiscales.

**Cómo funciona.** Igual a CLOSINGBALANCEMONTH a nivel anual.

**Cuándo no funciona**

- 31 de diciembre sin datos → vacío.

**Ejemplo**

```dax
Patrimonio Final = CLOSINGBALANCEYEAR(SUM(Balance[Patrimonio]), Calendario[Fecha])
```

**Resultado.** Patrimonio de cierre de cada año.

**Relacionadas:** [OPENINGBALANCEYEAR](#openingbalanceyear) · [CLOSINGBALANCEMONTH](#closingbalancemonth)

[↑ volver al índice](#indice)

---

