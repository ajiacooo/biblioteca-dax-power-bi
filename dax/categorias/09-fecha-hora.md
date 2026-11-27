# Fecha y hora

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Crean, descomponen y comparan fechas. Son la materia prima de la tabla calendario.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [CALENDAR](#calendar) | Crea una tabla con una columna [Date] que tiene todas las fechas entre dos fechas. | Intermedio | 4, 8 |
| [CALENDARAUTO](#calendarauto) | Crea un calendario automáticamente según las fechas que existan en el modelo. | Intermedio | 4, 8 |
| [DATE](#date) | Construye una fecha a partir de año, mes y día. | Básico | 4 |
| [YEAR](#year) | Devuelve el año de una fecha. | Básico | 4 |
| [MONTH](#month) | Devuelve el mes (1-12) de una fecha. | Básico | 4 |
| [DAY](#day) | Devuelve el día del mes (1-31). | Básico | 4 |
| [QUARTER](#quarter) | Devuelve el trimestre (1-4) de una fecha. | Básico | 4 |
| [WEEKDAY](#weekday) | Devuelve el día de la semana como número. | Básico | 4 |
| [WEEKNUM](#weeknum) | Número de la semana del año. | Básico | 4 |
| [TODAY](#today) | Fecha de hoy (sin hora). | Básico | 4 |
| [NOW](#now) | Fecha y hora actuales. | Básico | 4 |
| [UTCNOW](#utcnow) | Fecha y hora actuales en UTC. | Intermedio | Complementaria |
| [UTCTODAY](#utctoday) | Fecha actual en UTC. | Intermedio | Complementaria |
| [TIME](#time) | Construye una hora a partir de horas, minutos y segundos. | Básico | Complementaria |
| [HOUR](#hour) | Devuelve la hora (0-23) de un valor de fecha/hora. | Básico | Complementaria |
| [MINUTE](#minute) | Devuelve los minutos (0-59) de una fecha/hora. | Básico | Complementaria |
| [SECOND](#second) | Devuelve los segundos (0-59) de una fecha/hora. | Básico | Complementaria |
| [DATEDIFF](#datediff) | Cuenta cuántos intervalos (días, meses, años...) hay entre dos fechas. | Básico | 4 |
| [EOMONTH](#eomonth) | Último día del mes, desplazado n meses. | Intermedio | 4 |
| [EDATE](#edate) | Misma fecha desplazada n meses. | Intermedio | 4 |
| [DATEVALUE](#datevalue) | Convierte un texto en fecha. | Básico | 4 |
| [YEARFRAC](#yearfrac) | Fracción de año entre dos fechas. | Intermedio | 4, 6 |
| [NETWORKDAYS](#networkdays) | Días hábiles entre dos fechas, excluyendo fines de semana y festivos opcionales. | Intermedio | 4 |

## Fichas

### CALENDAR

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 4, 8

**Qué es.** Crea una tabla con una columna [Date] que tiene todas las fechas entre dos fechas.

**Sintaxis**

```dax
CALENDAR(<fecha_inicio>, <fecha_fin>)
```

**Parámetros**

- **fecha_inicio, fecha_fin**: fechas o expresiones que devuelvan fecha.

**Cómo funciona.** Genera días continuos sin huecos, requisito para que funcione la inteligencia de tiempo. Se completa con ADDCOLUMNS para año, mes, trimestre, etc., y se marca como tabla de fechas.

**Cuándo no funciona**

- Si inicio > fin, error.
- Si no se marca como tabla de fechas (Herramientas de tabla > Marcar como tabla de fechas), algunas funciones de tiempo dan resultados raros con relaciones sobre columnas que no son de tipo Fecha.
- Debe cubrir años completos (1 de enero a 31 de diciembre) para que YTD y SAMEPERIODLASTYEAR funcionen bien.

**Ejemplo**

```dax
Calendario =
ADDCOLUMNS(
    CALENDAR(DATE(YEAR(MIN(Ventas[Fecha])), 1, 1), DATE(YEAR(MAX(Ventas[Fecha])), 12, 31)),
    "Año", YEAR([Date]),
    "Mes", MONTH([Date]),
    "Nombre Mes", FORMAT([Date], "mmmm", "es-CO"),
    "Trimestre", "T" & QUARTER([Date]),
    "AñoMes", FORMAT([Date], "yyyy-mm"),
    "Día Semana", WEEKDAY([Date], 2)
)
```

**Resultado.** Tabla calendario completa lista para relacionar con Ventas[Fecha].

**Relacionadas:** [CALENDARAUTO](#calendarauto) · [ADDCOLUMNS](13-tablas.md#addcolumns) · [FORMAT](03-texto.md#format) · [DATE](#date)

[↑ volver al índice](#indice)

---

### CALENDARAUTO

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 4, 8

**Qué es.** Crea un calendario automáticamente según las fechas que existan en el modelo.

**Sintaxis**

```dax
CALENDARAUTO([<mes_fin_año_fiscal>])
```

**Parámetros**

- **mes_fin_año_fiscal**: 1-12; por defecto 12 (año calendario).

**Cómo funciona.** Revisa todas las columnas de fecha del modelo y crea años completos desde la mínima hasta la máxima.

**Cuándo no funciona**

- Toma TODAS las fechas del modelo, incluidas fechas de nacimiento o fechas basura (1900-01-01), y puede crear un calendario de 100 años. En ese caso usar CALENDAR con límites explícitos.

**Ejemplo**

```dax
Calendario = CALENDARAUTO()
```

**Resultado.** Tabla con columna [Date] de años completos.

**Relacionadas:** [CALENDAR](#calendar)

[↑ volver al índice](#indice)

---

### DATE

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 4

**Qué es.** Construye una fecha a partir de año, mes y día.

**Sintaxis**

```dax
DATE(<año>, <mes>, <día>)
```

**Parámetros**

- **año, mes, día**: números enteros. Meses o días fuera de rango se ajustan (mes 13 = enero del año siguiente).

**Cómo funciona.** Útil para límites de calendario y filtros de fechas fijas.

**Cuándo no funciona**

- Años anteriores a 1900 no son válidos.

**Ejemplo**

```dax
Ventas Desde Pandemia = CALCULATE([Ventas Totales], Calendario[Fecha] >= DATE(2020, 3, 1))
```

**Resultado.** Ventas desde marzo de 2020.

**Relacionadas:** [DATEVALUE](#datevalue) · [TIME](#time) · [EOMONTH](#eomonth)

[↑ volver al índice](#indice)

---

### YEAR

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada, Medida · **Sesión:** 4

**Qué es.** Devuelve el año de una fecha.

**Sintaxis**

```dax
YEAR(<fecha>)
```

**Parámetros**

- **fecha**: fecha o texto con formato de fecha.

**Cómo funciona.** 2025-07-15 → 2025.

**Cuándo no funciona**

- Fechas en texto con formato ambiguo (01/02/2025) pueden interpretarse según la configuración regional.

**Ejemplo**

```dax
Año = YEAR(Calendario[Fecha])
```

**Resultado.** 2025.

**Relacionadas:** [MONTH](#month) · [DAY](#day) · [QUARTER](#quarter)

[↑ volver al índice](#indice)

---

### MONTH

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 4

**Qué es.** Devuelve el mes (1-12) de una fecha.

**Sintaxis**

```dax
MONTH(<fecha>)
```

**Parámetros**

- **fecha**: fecha.

**Cómo funciona.** Se usa como columna para ordenar "Nombre Mes".

**Cuándo no funciona**

- Devuelve número; para el nombre usar FORMAT.

**Ejemplo**

```dax
Mes = MONTH(Calendario[Fecha])
```

**Resultado.** 7 para julio.

**Relacionadas:** [YEAR](#year) · [FORMAT](03-texto.md#format)

[↑ volver al índice](#indice)

---

### DAY

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 4

**Qué es.** Devuelve el día del mes (1-31).

**Sintaxis**

```dax
DAY(<fecha>)
```

**Parámetros**

- **fecha**: fecha.

**Cómo funciona.** Útil para comparar periodos "a la misma altura del mes".

**Cuándo no funciona**

- Sin casos comunes de error.

**Ejemplo**

```dax
Día = DAY(Calendario[Fecha])
```

**Resultado.** 15.

**Relacionadas:** [MONTH](#month) · [WEEKDAY](#weekday)

[↑ volver al índice](#indice)

---

### QUARTER

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 4

**Qué es.** Devuelve el trimestre (1-4) de una fecha.

**Sintaxis**

```dax
QUARTER(<fecha>)
```

**Parámetros**

- **fecha**: fecha.

**Cómo funciona.** Enero-marzo = 1, etc.

**Cuándo no funciona**

- No contempla años fiscales; ajustar a mano si el año fiscal no empieza en enero.

**Ejemplo**

```dax
Trimestre = "T" & QUARTER(Calendario[Fecha])
```

**Resultado.** Devuelve "T3".

**Relacionadas:** [YEAR](#year) · [MONTH](#month)

[↑ volver al índice](#indice)

---

### WEEKDAY

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 4

**Qué es.** Devuelve el día de la semana como número.

**Sintaxis**

```dax
WEEKDAY(<fecha> [, <tipo_retorno>])
```

**Parámetros**

- **tipo_retorno**: 1 = domingo es 1 (por defecto); 2 = lunes es 1 (recomendado en Colombia); 3 = lunes es 0.

**Cómo funciona.** Para identificar fines de semana y ordenar días.

**Cuándo no funciona**

- Si no se indica tipo 2, el domingo queda como día 1 y los análisis "lunes a domingo" salen desordenados.

**Ejemplo**

```dax
Es Fin de Semana = WEEKDAY(Calendario[Fecha], 2) >= 6
```

**Resultado.** VERDADERO sábado y domingo.

**Relacionadas:** [WEEKNUM](#weeknum) · [FORMAT](03-texto.md#format) · [NETWORKDAYS](#networkdays)

[↑ volver al índice](#indice)

---

### WEEKNUM

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 4

**Qué es.** Número de la semana del año.

**Sintaxis**

```dax
WEEKNUM(<fecha> [, <tipo_retorno>])
```

**Parámetros**

- **tipo_retorno**: 1 = semana empieza domingo; 2 = lunes; 21 = sistema ISO 8601.

**Cómo funciona.** Agrupa por semanas.

**Cuándo no funciona**

- Las semanas que cruzan año pueden quedar partidas; para ISO usar 21 y un "Año ISO" aparte.

**Ejemplo**

```dax
Semana = WEEKNUM(Calendario[Fecha], 21)
```

**Resultado.** 1 a 53.

**Relacionadas:** [WEEKDAY](#weekday)

[↑ volver al índice](#indice)

---

### TODAY

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 4

**Qué es.** Fecha de hoy (sin hora).

**Sintaxis**

```dax
TODAY()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Para antigüedades, días de mora, edades.

**Cuándo no funciona**

- En columnas calculadas se "congela" en la última actualización.
- En el servicio usa la hora UTC: entre 7 p. m. y medianoche en Colombia ya puede ser "mañana".

**Ejemplo**

```dax
Días Desde Última Compra = DATEDIFF(MAX(Ventas[Fecha]), TODAY(), DAY)
```

**Resultado.** Recencia del cliente en días.

**Relacionadas:** [NOW](#now) · [DATEDIFF](#datediff) · [UTCTODAY](#utctoday)

[↑ volver al índice](#indice)

---

### NOW

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 4

**Qué es.** Fecha y hora actuales.

**Sintaxis**

```dax
NOW()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Útil para "Última actualización" en el informe.

**Cuándo no funciona**

- Mismo tema de UTC en el servicio; usar UTCNOW() y restar 5 horas para Colombia.

**Ejemplo**

```dax
Actualizado = "Actualizado: " & FORMAT(UTCNOW() - TIME(5, 0, 0), "dd/mm/yyyy hh:nn")
```

**Resultado.** Fecha y hora local de Colombia.

**Relacionadas:** [TODAY](#today) · [UTCNOW](#utcnow) · [TIME](#time)

[↑ volver al índice](#indice)

---

### UTCNOW

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Fecha y hora actuales en UTC.

**Sintaxis**

```dax
UTCNOW()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Igual en Desktop y en el servicio, por eso es más predecible que NOW.

**Cuándo no funciona**

- Hay que ajustar la zona horaria manualmente (Colombia = UTC-5, sin horario de verano).

**Ejemplo**

```dax
Hora Colombia = UTCNOW() - 5 / 24
```

**Resultado.** Hora local.

**Relacionadas:** [NOW](#now) · [UTCTODAY](#utctoday)

[↑ volver al índice](#indice)

---

### UTCTODAY

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Fecha actual en UTC.

**Sintaxis**

```dax
UTCTODAY()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Variante de TODAY en UTC.

**Cuándo no funciona**

- Puede adelantarse un día respecto a Colombia después de las 7 p. m.

**Ejemplo**

```dax
Hoy UTC = UTCTODAY()
```

**Resultado.** Fecha UTC.

**Relacionadas:** [TODAY](#today) · [UTCNOW](#utcnow)

[↑ volver al índice](#indice)

---

### TIME

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Construye una hora a partir de horas, minutos y segundos.

**Sintaxis**

```dax
TIME(<hora>, <minuto>, <segundo>)
```

**Parámetros**

- **hora**: 0-23; valores mayores se ajustan.

**Cómo funciona.** Una hora es una fracción de día (12:00 = 0.5).

**Cuándo no funciona**

- Sin casos comunes.

**Ejemplo**

```dax
Turno = IF(Ventas[Hora] < TIME(12, 0, 0), "Mañana", "Tarde")
```

**Resultado.** Turno de cada venta.

**Relacionadas:** [HOUR](#hour) · [MINUTE](#minute) · [DATE](#date)

[↑ volver al índice](#indice)

---

### HOUR

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve la hora (0-23) de un valor de fecha/hora.

**Sintaxis**

```dax
HOUR(<fecha_hora>)
```

**Parámetros**

- **fecha_hora**: valor de fecha/hora.

**Cómo funciona.** Análisis por franja horaria.

**Cuándo no funciona**

- Si la columna es solo fecha, siempre devuelve 0.

**Ejemplo**

```dax
Hora Venta = HOUR(Ventas[FechaHora])
```

**Resultado.** 14.

**Relacionadas:** [MINUTE](#minute) · [SECOND](#second) · [TIME](#time)

[↑ volver al índice](#indice)

---

### MINUTE

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve los minutos (0-59) de una fecha/hora.

**Sintaxis**

```dax
MINUTE(<fecha_hora>)
```

**Parámetros**

- **fecha_hora**: valor de fecha/hora.

**Cómo funciona.** Igual a HOUR, para minutos.

**Cuándo no funciona**

- Solo fecha → 0.

**Ejemplo**

```dax
Minuto = MINUTE(Ventas[FechaHora])
```

**Resultado.** 35.

**Relacionadas:** [HOUR](#hour) · [SECOND](#second)

[↑ volver al índice](#indice)

---

### SECOND

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve los segundos (0-59) de una fecha/hora.

**Sintaxis**

```dax
SECOND(<fecha_hora>)
```

**Parámetros**

- **fecha_hora**: valor de fecha/hora.

**Cómo funciona.** Para registros de eventos con precisión de segundos.

**Cuándo no funciona**

- Solo fecha → 0.

**Ejemplo**

```dax
Segundo = SECOND(Eventos[Marca])
```

**Resultado.** 12.

**Relacionadas:** [MINUTE](#minute)

[↑ volver al índice](#indice)

---

### DATEDIFF

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 4

**Qué es.** Cuenta cuántos intervalos (días, meses, años...) hay entre dos fechas.

**Sintaxis**

```dax
DATEDIFF(<fecha_inicio>, <fecha_fin>, <intervalo>)
```

**Parámetros**

- **intervalo**: `SECOND`, `MINUTE`, `HOUR`, `DAY`, `WEEK`, `MONTH`, `QUARTER`, `YEAR`.

**Cómo funciona.** Cuenta los límites cruzados; si inicio > fin, el resultado es negativo.

**Cuándo no funciona**

- Con YEAR cuenta cambios de año, no años cumplidos: del 31/12/2024 al 01/01/2025 da 1. Para edad exacta usar YEARFRAC o INT(YEARFRAC(...)).

**Ejemplo**

```dax
Días de Entrega = DATEDIFF(Ventas[Fecha], Ventas[FechaEnvio], DAY)
```

**Resultado.** Días entre pedido y envío.

**Relacionadas:** [YEARFRAC](#yearfrac) · [NETWORKDAYS](#networkdays) · [TODAY](#today)

[↑ volver al índice](#indice)

---

### EOMONTH

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 4

**Qué es.** Último día del mes, desplazado n meses.

**Sintaxis**

```dax
EOMONTH(<fecha>, <meses>)
```

**Parámetros**

- **meses**: 0 = mes actual, -1 = mes anterior, 1 = siguiente.

**Cómo funciona.** Útil para fechas de corte y saldos de cierre.

**Cuándo no funciona**

- Devuelve fecha con hora 00:00; comparaciones con fechas/hora pueden excluir el último día.

**Ejemplo**

```dax
Fin de Mes = EOMONTH(Calendario[Fecha], 0)
```

**Resultado.** 2025-07-31 para cualquier día de julio.

**Relacionadas:** [EDATE](#edate) · [ENDOFMONTH](10-inteligencia-tiempo.md#endofmonth)

[↑ volver al índice](#indice)

---

### EDATE

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 4

**Qué es.** Misma fecha desplazada n meses.

**Sintaxis**

```dax
EDATE(<fecha>, <meses>)
```

**Parámetros**

- **meses**: positivo o negativo.

**Cómo funciona.** Calcula vencimientos de cuotas mensuales.

**Cuándo no funciona**

- Si el día no existe en el mes destino (31 de febrero), devuelve el último día de ese mes.

**Ejemplo**

```dax
Vencimiento = EDATE(Creditos[FechaDesembolso], Creditos[PlazoMeses])
```

**Resultado.** Fecha de la última cuota.

**Relacionadas:** [EOMONTH](#eomonth) · [DATEADD](10-inteligencia-tiempo.md#dateadd)

[↑ volver al índice](#indice)

---

### DATEVALUE

`Fecha y hora` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 4

**Qué es.** Convierte un texto en fecha.

**Sintaxis**

```dax
DATEVALUE(<texto_fecha>)
```

**Parámetros**

- **texto_fecha**: texto como "2025-07-15".

**Cómo funciona.** Usa la configuración regional del archivo para interpretar el texto.

**Cuándo no funciona**

- "07/08/2025" puede leerse como 7 de agosto o 8 de julio según la región. Preferir formato ISO (aaaa-mm-dd) o convertir en Power Query.

**Ejemplo**

```dax
Fecha = DATEVALUE(Ventas[FechaTexto])
```

**Resultado.** Columna tipo fecha.

**Relacionadas:** [DATE](#date) · [VALUE](03-texto.md#value)

[↑ volver al índice](#indice)

---

### YEARFRAC

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 4, 6

**Qué es.** Fracción de año entre dos fechas.

**Sintaxis**

```dax
YEARFRAC(<fecha_inicio>, <fecha_fin> [, <base>])
```

**Parámetros**

- **base**: 0 = 30/360 US (por defecto), 1 = real/real, 2 = real/360, 3 = real/365, 4 = 30/360 europeo.

**Cómo funciona.** Base de cálculos financieros (interés simple por días) y edades exactas.

**Cuándo no funciona**

- La base por defecto (30/360) no coincide con días reales; para edades usar base 1.

**Ejemplo**

```dax
Edad Exacta = YEARFRAC(Clientes[FechaNacimiento], TODAY(), 1)
```

**Resultado.** 24.37 años.

**Relacionadas:** [DATEDIFF](#datediff) · [INT](06-matematicas.md#int)

[↑ volver al índice](#indice)

---

### NETWORKDAYS

`Fecha y hora` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 4

**Qué es.** Días hábiles entre dos fechas, excluyendo fines de semana y festivos opcionales.

**Sintaxis**

```dax
NETWORKDAYS(<inicio>, <fin> [, <fin_de_semana> [, <festivos>]])
```

**Parámetros**

- **fin_de_semana**: 1 = sábado y domingo (por defecto), 11 = solo domingo, etc.
- **festivos**: tabla de una columna con fechas festivas.

**Cómo funciona.** Cuenta los días laborales incluidos inicio y fin.

**Cuándo no funciona**

- Colombia tiene festivos trasladables (Ley Emiliani): hay que cargar la tabla de festivos del año, si no se cuentan como hábiles.

**Ejemplo**

```dax
Días Hábiles Entrega =
NETWORKDAYS(Ventas[Fecha], Ventas[FechaEnvio], 1, VALUES(Festivos[Fecha]))
```

**Resultado.** Días hábiles reales de despacho.

**Relacionadas:** [DATEDIFF](#datediff) · [WEEKDAY](#weekday)

[↑ volver al índice](#indice)

---

