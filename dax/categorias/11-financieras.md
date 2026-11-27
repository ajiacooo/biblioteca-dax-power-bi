# Financieras

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Valor del dinero en el tiempo: cuotas, intereses, valor presente y futuro, VPN, TIR, tasas equivalentes y depreciación. Siguen la convención de signos de Excel - el dinero que sale es negativo y el que entra es positivo.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [PMT](#pmt) | Cuota fija periódica de un préstamo o anualidad (equivale a PAGO en Excel). | Intermedio | 6 |
| [IPMT](#ipmt) | Parte de intereses de una cuota específica. | Intermedio | 6 |
| [PPMT](#ppmt) | Parte de abono a capital de una cuota específica. | Intermedio | 6 |
| [FV](#fv) | Valor futuro de una inversión con aportes periódicos y tasa constante. | Intermedio | 6 |
| [PV](#pv) | Valor presente de una serie de pagos futuros iguales. | Intermedio | 6 |
| [NPER](#nper) | Número de periodos necesarios para pagar un préstamo o alcanzar una meta. | Intermedio | 6 |
| [RATE](#rate) | Tasa de interés por periodo implícita en un préstamo o inversión. | Avanzado | 6 |
| [CUMIPMT](#cumipmt) | Intereses acumulados pagados entre dos cuotas. | Avanzado | 6 |
| [CUMPRINC](#cumprinc) | Capital acumulado abonado entre dos cuotas. | Avanzado | 6 |
| [EFFECT](#effect) | Convierte una tasa nominal anual en tasa efectiva anual (EA). | Intermedio | 6 |
| [NOMINAL](#nominal) | Convierte una tasa efectiva anual en nominal anual. | Intermedio | 6 |
| [XNPV](#xnpv) | Valor presente neto (VPN) de flujos con fechas específicas, no necesariamente periódicas. | Avanzado | 6 |
| [XIRR](#xirr) | Tasa interna de retorno (TIR) de flujos con fechas específicas. | Avanzado | 6 |
| [RRI](#rri) | Tasa de crecimiento compuesta equivalente entre un valor inicial y uno final (CAGR). | Intermedio | 6 |
| [PDURATION](#pduration) | Periodos necesarios para que una inversión alcance un valor objetivo. | Intermedio | Complementaria |
| [SLN](#sln) | Depreciación en línea recta por periodo. | Básico | 6 |
| [DB](#db) | Depreciación por saldo decreciente fijo. | Intermedio | 6 |
| [DDB](#ddb) | Depreciación por doble saldo decreciente (u otro factor). | Intermedio | 6 |
| [SYD](#syd) | Depreciación por suma de dígitos de los años. | Intermedio | 6 |
| [VDB](#vdb) | Depreciación por saldo decreciente para cualquier tramo de periodos, con cambio opcional a línea recta. | Avanzado | Complementaria |
| [DISC](#disc) | Tasa de descuento de un título (por ejemplo, un TES o un CDT descontado). | Avanzado | 6 |
| [NPV e IRR (no existen en DAX)](#npv-e-irr-no-existen-en-dax) | VPN y TIR "periódicos" de Excel (VNA/TIR, NPV/IRR) NO existen en DAX. Escribirlos da el error "no se reconoce la función". En DAX se usan XNPV y XIRR, que trabajan con una tabla de flujos y sus fechas. | Intermedio | 6 |

## Fichas

### PMT

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Cuota fija periódica de un préstamo o anualidad (equivale a PAGO en Excel).

**Sintaxis**

```dax
PMT(<tasa>, <nper>, <va> [, <vf> [, <tipo>]])
```

**Parámetros**

- **tasa**: tasa por periodo (si los pagos son mensuales, tasa mensual).
- **nper**: número de pagos.
- **va**: valor actual (monto del préstamo).
- **vf**: valor futuro deseado (por defecto 0).
- **tipo**: 0 = pago al final del periodo (vencido), 1 = al inicio (anticipado).

**Cómo funciona.** Resuelve la cuota que hace que el valor presente de los pagos iguale el préstamo.

**Cuándo no funciona**

- Mezclar tasa anual con pagos mensuales: convertir primero (por ejemplo con POWER o NOMINAL).
- El resultado sale negativo si va es positivo (es un pago); multiplicar por -1 para mostrarlo.

**Ejemplo**

```dax
Cuota Mensual = -PMT(0.015, 24, 10000000)
```

**Resultado.** 499241 aprox. de cuota para un préstamo de 10 millones al 1.5 % mensual a 24 meses.

**Relacionadas:** [IPMT](#ipmt) · [PPMT](#ppmt) · [NPER](#nper) · [RATE](#rate)

[↑ volver al índice](#indice)

---

### IPMT

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Parte de intereses de una cuota específica.

**Sintaxis**

```dax
IPMT(<tasa>, <periodo>, <nper>, <va> [, <vf> [, <tipo>]])
```

**Parámetros**

- **periodo**: número de la cuota (1 a nper).

**Cómo funciona.** Calcula los intereses sobre el saldo pendiente en ese periodo. Base de una tabla de amortización.

**Cuándo no funciona**

- Si periodo < 1 o > nper, error.

**Ejemplo**

```dax
-- Columna en una tabla Cuotas = GENERATESERIES(1, 24)
Interés = -IPMT(0.015, Cuotas[Value], 24, 10000000)
```

**Resultado.** En la cuota 1 el interés es 150000 (1.5 % de 10 millones) y va bajando.

**Relacionadas:** [PPMT](#ppmt) · [PMT](#pmt) · [CUMIPMT](#cumipmt) · [GENERATESERIES](13-tablas.md#generateseries)

[↑ volver al índice](#indice)

---

### PPMT

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Parte de abono a capital de una cuota específica.

**Sintaxis**

```dax
PPMT(<tasa>, <periodo>, <nper>, <va> [, <vf> [, <tipo>]])
```

**Parámetros**

- Igual que IPMT.

**Cómo funciona.** Cuota (PMT) menos intereses (IPMT). Va subiendo con el tiempo.

**Cuándo no funciona**

- Mismas restricciones de periodo que IPMT.

**Ejemplo**

```dax
Abono Capital = -PPMT(0.015, Cuotas[Value], 24, 10000000)
```

**Resultado.** 349241 aprox. en la cuota 1.

**Relacionadas:** [IPMT](#ipmt) · [PMT](#pmt) · [CUMPRINC](#cumprinc)

[↑ volver al índice](#indice)

---

### FV

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Valor futuro de una inversión con aportes periódicos y tasa constante.

**Sintaxis**

```dax
FV(<tasa>, <nper>, <pago> [, <va> [, <tipo>]])
```

**Parámetros**

- **pago**: aporte por periodo (negativo si sale del bolsillo).
- **va**: monto inicial (por defecto 0).

**Cómo funciona.** Capitaliza cada aporte hasta el final del plazo.

**Cuándo no funciona**

- Si se ponen aportes positivos, el resultado sale negativo (convención de signos).

**Ejemplo**

```dax
Ahorro Final = FV(0.01, 36, -500000)
```

**Resultado.** 21538439 aprox. ahorrando 500 mil al mes por 3 años al 1 % mensual.

**Relacionadas:** [PV](#pv) · [PMT](#pmt) · [RRI](#rri)

[↑ volver al índice](#indice)

---

### PV

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Valor presente de una serie de pagos futuros iguales.

**Sintaxis**

```dax
PV(<tasa>, <nper>, <pago> [, <vf> [, <tipo>]])
```

**Parámetros**

- **pago**: flujo por periodo.

**Cómo funciona.** Descuenta cada pago a hoy. Responde "¿cuánto vale hoy recibir X durante n periodos?".

**Cuándo no funciona**

- Para flujos distintos entre periodos no sirve: usar XNPV.

**Ejemplo**

```dax
Valor Hoy Arriendo = PV(0.01, 60, -2000000)
```

**Resultado.** 89910077 aprox. (valor hoy de 60 arriendos de 2 millones al 1 % mensual).

**Relacionadas:** [FV](#fv) · [XNPV](#xnpv)

[↑ volver al índice](#indice)

---

### NPER

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Número de periodos necesarios para pagar un préstamo o alcanzar una meta.

**Sintaxis**

```dax
NPER(<tasa>, <pago>, <va> [, <vf> [, <tipo>]])
```

**Parámetros**

- **pago**: cuota (negativa si es pago).

**Cómo funciona.** Despeja n de la fórmula de anualidades.

**Cuándo no funciona**

- Si la cuota no alcanza ni para los intereses, el préstamo nunca se paga y da error.

**Ejemplo**

```dax
Meses Para Pagar = NPER(0.015, -600000, 10000000)
```

**Resultado.** 19.3 meses pagando 600 mil al mes.

**Relacionadas:** [PMT](#pmt) · [RATE](#rate)

[↑ volver al índice](#indice)

---

### RATE

`Financieras` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Tasa de interés por periodo implícita en un préstamo o inversión.

**Sintaxis**

```dax
RATE(<nper>, <pago>, <va> [, <vf> [, <tipo> [, <estimación>]]])
```

**Parámetros**

- **estimación**: punto de partida del cálculo iterativo (por defecto 10 %).

**Cómo funciona.** Resuelve por iteraciones la tasa que iguala pagos y valor presente. Sirve para descubrir el costo real de un crédito.

**Cuándo no funciona**

- Si no converge en 20 iteraciones, error: probar otra estimación.
- Signos incoherentes (pago y va con el mismo signo) → error.

**Ejemplo**

```dax
Tasa Real Crédito = RATE(24, -499241, 10000000)
```

**Resultado.** 0.015 (1.5 % mensual).

**Relacionadas:** [PMT](#pmt) · [EFFECT](#effect) · [XIRR](#xirr)

[↑ volver al índice](#indice)

---

### CUMIPMT

`Financieras` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Intereses acumulados pagados entre dos cuotas.

**Sintaxis**

```dax
CUMIPMT(<tasa>, <nper>, <va>, <periodo_inicio>, <periodo_fin>, <tipo>)
```

**Parámetros**

- **tipo**: obligatorio (0 o 1).

**Cómo funciona.** Suma IPMT desde periodo_inicio hasta periodo_fin.

**Cuándo no funciona**

- Tasa, nper o va ≤ 0 → error. Aquí va se escribe positivo.

**Ejemplo**

```dax
Intereses Primer Año = -CUMIPMT(0.015, 24, 10000000, 1, 12, 0)
```

**Resultado.** 1436366 aprox. de intereses en las primeras 12 cuotas.

**Relacionadas:** [CUMPRINC](#cumprinc) · [IPMT](#ipmt)

[↑ volver al índice](#indice)

---

### CUMPRINC

`Financieras` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Capital acumulado abonado entre dos cuotas.

**Sintaxis**

```dax
CUMPRINC(<tasa>, <nper>, <va>, <periodo_inicio>, <periodo_fin>, <tipo>)
```

**Parámetros**

- Igual que CUMIPMT.

**Cómo funciona.** Suma PPMT en el rango.

**Cuándo no funciona**

- Mismas restricciones que CUMIPMT.

**Ejemplo**

```dax
Capital Primer Año = -CUMPRINC(0.015, 24, 10000000, 1, 12, 0)
```

**Resultado.** 4554526 aprox. abonados a capital en el primer año.

**Relacionadas:** [CUMIPMT](#cumipmt) · [PPMT](#ppmt)

[↑ volver al índice](#indice)

---

### EFFECT

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Convierte una tasa nominal anual en tasa efectiva anual (EA).

**Sintaxis**

```dax
EFFECT(<tasa_nominal>, <periodos_por_año>)
```

**Parámetros**

- **periodos_por_año**: 12 para nominal mes vencido (NMV), 4 para trimestral, etc.

**Cómo funciona.** Calcula (1 + nominal/m)^m - 1.

**Cuándo no funciona**

- Solo convierte tasas vencidas; para anticipadas hay que transformar antes.

**Ejemplo**

```dax
Tasa EA = EFFECT(0.24, 12)
```

**Resultado.** 0.2682 (24 % NMV = 26.82 % EA).

**Relacionadas:** [NOMINAL](#nominal) · [POWER](06-matematicas.md#power)

[↑ volver al índice](#indice)

---

### NOMINAL

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Convierte una tasa efectiva anual en nominal anual.

**Sintaxis**

```dax
NOMINAL(<tasa_efectiva>, <periodos_por_año>)
```

**Parámetros**

- **periodos_por_año**: frecuencia de capitalización.

**Cómo funciona.** Calcula m × ((1 + EA)^(1/m) - 1). Dividiendo por m se obtiene la tasa periódica.

**Cuándo no funciona**

- periodos_por_año < 1 → error.

**Ejemplo**

```dax
Tasa Mensual = NOMINAL(0.12, 12) / 12
```

**Resultado.** 0.00949 (12 % EA = 0.949 % mensual).

**Relacionadas:** [EFFECT](#effect) · [POWER](06-matematicas.md#power)

[↑ volver al índice](#indice)

---

### XNPV

`Financieras` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Valor presente neto (VPN) de flujos con fechas específicas, no necesariamente periódicas.

**Sintaxis**

```dax
XNPV(<tabla>, <valores>, <fechas>, <tasa>)
```

**Parámetros**

- **tabla**: tabla de flujos.
- **valores**: expresión del flujo de cada fila (inversión negativa).
- **fechas**: expresión de la fecha de cada fila.
- **tasa**: tasa de descuento anual.

**Cómo funciona.** Descuenta cada flujo con (1 + tasa)^(días/365) desde la primera fecha.

**Cuándo no funciona**

- DAX no tiene NPV ni IRR (las versiones periódicas de Excel): para flujos anuales usar XNPV/XIRR con fechas, o una SUMX manual.
- Si la tabla no tiene al menos un flujo negativo y uno positivo, el resultado no tiene sentido económico.

**Ejemplo**

```dax
VPN Proyecto = XNPV(Flujos, Flujos[Valor], Flujos[Fecha], 0.12)
```

**Resultado.** -5708246 aprox. para -100M hoy y +30M, +40M, +50M en los tres cierres siguientes; a 12 % el proyecto no conviene.

**Relacionadas:** [XIRR](#xirr) · [PV](#pv) · [SUMX](08-iteradores.md#sumx)

[↑ volver al índice](#indice)

---

### XIRR

`Financieras` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Tasa interna de retorno (TIR) de flujos con fechas específicas.

**Sintaxis**

```dax
XIRR(<tabla>, <valores>, <fechas> [, <estimación> [, <resultado_alterno>]])
```

**Parámetros**

- **estimación**: punto de partida (por defecto 0.1).
- **resultado_alterno**: qué devolver si no converge.

**Cómo funciona.** Busca la tasa que hace XNPV = 0.

**Cuándo no funciona**

- Si los flujos cambian de signo varias veces puede haber varias TIR o ninguna; usar resultado_alterno.

**Ejemplo**

```dax
TIR Proyecto = XIRR(Flujos, Flujos[Valor], Flujos[Fecha])
```

**Resultado.** 0.089 (8.9 % EA); como es menor que el 12 % exigido, coincide con el VPN negativo.

**Relacionadas:** [XNPV](#xnpv) · [RATE](#rate)

[↑ volver al índice](#indice)

---

### RRI

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Tasa de crecimiento compuesta equivalente entre un valor inicial y uno final (CAGR).

**Sintaxis**

```dax
RRI(<nper>, <va>, <vf>)
```

**Parámetros**

- **nper**: número de periodos.

**Cómo funciona.** Calcula (vf / va)^(1/nper) - 1.

**Cuándo no funciona**

- va = 0 → error.

**Ejemplo**

```dax
CAGR Ventas = RRI(5, 10000000, 15000000)
```

**Resultado.** 0.0845 (8.45 % anual compuesto).

**Relacionadas:** [POWER](06-matematicas.md#power) · [GEOMEAN](12-estadisticas.md#geomean)

[↑ volver al índice](#indice)

---

### PDURATION

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Periodos necesarios para que una inversión alcance un valor objetivo.

**Sintaxis**

```dax
PDURATION(<tasa>, <va>, <vf>)
```

**Parámetros**

- **tasa**: tasa por periodo.

**Cómo funciona.** Calcula ln(vf/va) / ln(1 + tasa).

**Cuándo no funciona**

- Valores ≤ 0 → error.

**Ejemplo**

```dax
Meses Para Duplicar = PDURATION(0.01, 1, 2)
```

**Resultado.** 69.7 meses al 1 % mensual.

**Relacionadas:** [NPER](#nper) · [RRI](#rri)

[↑ volver al índice](#indice)

---

### SLN

`Financieras` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Depreciación en línea recta por periodo.

**Sintaxis**

```dax
SLN(<costo>, <valor_residual>, <vida_útil>)
```

**Parámetros**

- **vida_útil**: número de periodos.

**Cómo funciona.** (costo - residual) / vida útil; igual todos los periodos.

**Cuándo no funciona**

- vida_útil = 0 → error.

**Ejemplo**

```dax
Depreciación Anual = SLN(50000000, 5000000, 5)
```

**Resultado.** 9000000 por año.

**Relacionadas:** [DB](#db) · [DDB](#ddb) · [SYD](#syd)

[↑ volver al índice](#indice)

---

### DB

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Depreciación por saldo decreciente fijo.

**Sintaxis**

```dax
DB(<costo>, <valor_residual>, <vida_útil>, <periodo> [, <meses_primer_año>])
```

**Parámetros**

- **periodo**: año a calcular.
- **meses_primer_año**: por defecto 12.

**Cómo funciona.** Aplica una tasa fija (1 - (residual/costo)^(1/vida), redondeada a 3 decimales) sobre el saldo pendiente.

**Cuándo no funciona**

- Periodo mayor que la vida útil → error.

**Ejemplo**

```dax
Depreciación Año 1 = DB(50000000, 5000000, 5, 1)
```

**Resultado.** 18450000 (tasa 36.9 %).

**Relacionadas:** [DDB](#ddb) · [SLN](#sln)

[↑ volver al índice](#indice)

---

### DDB

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Depreciación por doble saldo decreciente (u otro factor).

**Sintaxis**

```dax
DDB(<costo>, <valor_residual>, <vida_útil>, <periodo> [, <factor>])
```

**Parámetros**

- **factor**: por defecto 2.

**Cómo funciona.** Deprecia más al inicio: saldo × factor / vida, sin bajar del valor residual.

**Cuándo no funciona**

- Periodo mayor que la vida útil → error.

**Ejemplo**

```dax
Depreciación Año 1 DDB = DDB(50000000, 5000000, 5, 1)
```

**Resultado.** 20000000.

**Relacionadas:** [DB](#db) · [SYD](#syd) · [VDB](#vdb)

[↑ volver al índice](#indice)

---

### SYD

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Depreciación por suma de dígitos de los años.

**Sintaxis**

```dax
SYD(<costo>, <valor_residual>, <vida_útil>, <periodo>)
```

**Parámetros**

- **periodo**: año a calcular.

**Cómo funciona.** (costo - residual) × (vida - periodo + 1) / suma de dígitos.

**Cuándo no funciona**

- Periodo fuera de rango → error.

**Ejemplo**

```dax
Depreciación Año 1 SYD = SYD(50000000, 5000000, 5, 1)
```

**Resultado.** 15000000 (5/15 de 45 millones).

**Relacionadas:** [SLN](#sln) · [DDB](#ddb)

[↑ volver al índice](#indice)

---

### VDB

`Financieras` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Depreciación por saldo decreciente para cualquier tramo de periodos, con cambio opcional a línea recta.

**Sintaxis**

```dax
VDB(<costo>, <residual>, <vida>, <periodo_inicio>, <periodo_fin> [, <factor> [, <sin_cambio>]])
```

**Parámetros**

- **sin_cambio**: FALSO (por defecto) cambia a línea recta cuando esta es mayor.

**Cómo funciona.** Generaliza DDB a periodos parciales.

**Cuándo no funciona**

- periodo_inicio > periodo_fin → error.

**Ejemplo**

```dax
Depreciación Primeros 2 Años = VDB(50000000, 5000000, 5, 0, 2)
```

**Resultado.** Depreciación acumulada de los dos primeros años.

**Relacionadas:** [DDB](#ddb)

[↑ volver al índice](#indice)

---

### DISC

`Financieras` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 6

**Qué es.** Tasa de descuento de un título (por ejemplo, un TES o un CDT descontado).

**Sintaxis**

```dax
DISC(<liquidación>, <vencimiento>, <precio>, <valor_redención> [, <base>])
```

**Parámetros**

- **precio / valor_redención**: por cada 100 de valor nominal o en valores absolutos coherentes.
- **base**: convención de días (0 = 30/360 por defecto).

**Cómo funciona.** (redención - precio) / redención × (360 / días).

**Cuándo no funciona**

- Liquidación ≥ vencimiento → error.

**Ejemplo**

```dax
Tasa Descuento = DISC(DATE(2025,1,1), DATE(2025,4,1), 980000, 1000000)
```

**Resultado.** 0.08 (8 % anual).

**Relacionadas:** `INTRATE` · `PRICEDISC` · [YEARFRAC](09-fecha-hora.md#yearfrac)

[↑ volver al índice](#indice)

---

### NPV e IRR (no existen en DAX)

`Financieras` · **Nivel:** Intermedio · **Devuelve:** Concepto · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** VPN y TIR "periódicos" de Excel (VNA/TIR, NPV/IRR) NO existen en DAX. Escribirlos da el error "no se reconoce la función". En DAX se usan XNPV y XIRR, que trabajan con una tabla de flujos y sus fechas.

**Sintaxis**

```dax
-- En lugar de NPV(tasa, flujos...)
XNPV(<tabla>, <valores>, <fechas>, <tasa>)

-- En lugar de IRR(flujos)
XIRR(<tabla>, <valores>, <fechas> [, <estimación> [, <resultado_alterno>]])

-- VPN periódico "a mano" (flujos con número de periodo 0, 1, 2...)
SUMX(<tabla>, <flujo> / (1 + <tasa>) ^ <periodo>)
```

**Parámetros**

- **tabla**: una fila por flujo de caja (la inversión inicial va negativa).
- **fechas**: XNPV/XIRR descuentan por días reales (base 365) desde la primera fecha.
- **periodo**: en la versión manual, 0 para el flujo de hoy, 1 para el primer periodo, etc.

**Cómo funciona.** Si los flujos son anuales y caen en la misma fecha cada año, XNPV y la fórmula manual dan casi lo mismo (la diferencia viene de los años bisiestos). La versión manual replica exactamente el VPN de Excel cuando la inversión está en el periodo 0.

**Cuándo no funciona**

- `NPV(0.05, SUMX(...))` o `IRR(SUMMARIZE(...))` no compilan en Power BI: hay que reescribirlos.
- Ojo con el VNA de Excel: descuenta desde el periodo 1, así que la inversión inicial se suma por fuera; en la versión manual con periodo 0 ya queda incluida.
- XIRR necesita al menos un flujo negativo y uno positivo; para manejar errores usar `resultado_alterno` y no IFERROR.

**Ejemplo**

```dax
VPN = XNPV(Flujos, Flujos[Valor], Flujos[Fecha], 0.12)
TIR = XIRR(Flujos, Flujos[Valor], Flujos[Fecha], 0.1, BLANK())

VPN Periódico =
SUMX(Flujos, Flujos[Valor] / (1 + 0.12) ^ Flujos[Periodo])
```

**Resultado.** Con flujos_proyecto.csv - VPN ≈ -5.7 millones y TIR ≈ 8.9 %: el proyecto no alcanza el 12 % exigido.

**Relacionadas:** [XNPV](#xnpv) · [XIRR](#xirr) · [SUMX](08-iteradores.md#sumx) · [PV](#pv)

[↑ volver al índice](#indice)

---

