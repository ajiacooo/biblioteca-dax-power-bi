# Funciones por sesión del curso

[← Biblioteca DAX](README.md) · [Todas las funciones](TODAS-LAS-FUNCIONES.md)

Agrupación según el contenido de la guía del Curso Libre Power BI Avanzado. Las funciones marcadas como
**complementarias** no están en el programa, pero completan la referencia.

## Indice

[Sesión 1](#sesión-1---repaso-power-bi-básico) · [Sesión 2](#sesión-2---introducción-a-dax) · [Sesión 3](#sesión-3---relaciones-e-iteraciones) · [Sesión 4](#sesión-4---inteligencia-temporal-i) · [Sesión 5](#sesión-5---inteligencia-temporal-ii) · [Sesión 6](#sesión-6---funciones-financieras) · [Sesión 7](#sesión-7---funciones-estadísticas) · [Sesión 8](#sesión-8---creación-y-manipulación-de-tablas) · [Sesión 9](#sesión-9---integración-con-python-y-r) · [Sesión 10](#sesión-10---dax-editor-y-dax-studio) · [Complementarias](#complementarias)


## Sesión 1 - Repaso Power BI básico

| Función | Tipo | Qué es |
|---|---|---|
| [Medida vs. Columna calculada](categorias/00-fundamentos.md#medida-vs-columna-calculada) | Fundamentos y sintaxis | Las dos formas principales de escribir DAX en el modelo. Una medida se calcula en el momento en que se usa en un visual (contexto de filtro); una columna calculada se calcula fila por fila al actualizar el modelo y se guarda en la tabla (contexto de fila). |
| [Operadores DAX](categorias/00-fundamentos.md#operadores-dax) | Fundamentos y sintaxis | Símbolos para operar valores: aritméticos, de comparación, de texto y lógicos. |
| [SUM](categorias/01-agregacion.md#sum) | Agregación | Suma todos los números de una columna. |
| [AVERAGE](categorias/01-agregacion.md#average) | Agregación | Promedio aritmético de una columna numérica. |
| [MIN](categorias/01-agregacion.md#min) | Agregación | Valor más pequeño de una columna, o el menor entre dos valores. |
| [MAX](categorias/01-agregacion.md#max) | Agregación | Valor más grande de una columna, o el mayor entre dos valores. |
| [COUNT](categorias/01-agregacion.md#count) | Agregación | Cuenta las celdas no vacías de una columna (números, fechas o texto). |
| [COUNTA](categorias/01-agregacion.md#counta) | Agregación | Cuenta celdas no vacías de cualquier tipo, incluidos VERDADERO/FALSO. |
| [COUNTROWS](categorias/01-agregacion.md#countrows) | Agregación | Cuenta las filas de una tabla (física o virtual). |
| [COUNTBLANK](categorias/01-agregacion.md#countblank) | Agregación | Cuenta cuántas celdas vacías tiene una columna. |
| [DISTINCTCOUNT](categorias/01-agregacion.md#distinctcount) | Agregación | Cuenta los valores distintos de una columna. |

## Sesión 2 - Introducción a DAX

| Función | Tipo | Qué es |
|---|---|---|
| [VAR / RETURN](categorias/00-fundamentos.md#var--return) | Fundamentos y sintaxis | Palabras clave para declarar variables dentro de una fórmula. Hacen el código más legible, evitan repetir cálculos y "congelan" un valor en el contexto donde se declaró. |
| [Operadores DAX](categorias/00-fundamentos.md#operadores-dax) | Fundamentos y sintaxis | Símbolos para operar valores: aritméticos, de comparación, de texto y lógicos. |
| [Comentarios](categorias/00-fundamentos.md#comentarios) | Fundamentos y sintaxis | Texto dentro de la fórmula que DAX ignora; sirve para documentar el porqué de un cálculo. |
| [BLANK](categorias/00-fundamentos.md#blank) | Fundamentos y sintaxis | Devuelve un valor vacío (equivalente a NULL en SQL). Es la forma correcta de "no mostrar nada". |
| [SUM](categorias/01-agregacion.md#sum) | Agregación | Suma todos los números de una columna. |
| [AVERAGE](categorias/01-agregacion.md#average) | Agregación | Promedio aritmético de una columna numérica. |
| [MIN](categorias/01-agregacion.md#min) | Agregación | Valor más pequeño de una columna, o el menor entre dos valores. |
| [MAX](categorias/01-agregacion.md#max) | Agregación | Valor más grande de una columna, o el mayor entre dos valores. |
| [COUNT](categorias/01-agregacion.md#count) | Agregación | Cuenta las celdas no vacías de una columna (números, fechas o texto). |
| [COUNTROWS](categorias/01-agregacion.md#countrows) | Agregación | Cuenta las filas de una tabla (física o virtual). |
| [DISTINCTCOUNT](categorias/01-agregacion.md#distinctcount) | Agregación | Cuenta los valores distintos de una columna. |
| [CALCULATE](categorias/02-filtro.md#calculate) | Filtro y contexto | Evalúa una expresión en un contexto de filtro modificado. Es la función más importante de DAX. |
| [FILTER](categorias/02-filtro.md#filter) | Filtro y contexto | Devuelve las filas de una tabla que cumplen una condición. Es un iterador. |
| [ALL](categorias/02-filtro.md#all) | Filtro y contexto | Quita los filtros de una tabla o de columnas específicas. También devuelve todas sus filas o valores. |
| [REMOVEFILTERS](categorias/02-filtro.md#removefilters) | Filtro y contexto | Quita filtros dentro de CALCULATE. Es la forma explícita y legible de ALL como modificador. |
| [VALUES](categorias/02-filtro.md#values) | Filtro y contexto | Devuelve los valores distintos visibles de una columna (o las filas visibles de una tabla). |
| [DISTINCT](categorias/02-filtro.md#distinct) | Filtro y contexto | Devuelve los valores únicos de una columna o tabla, sin agregar la fila en blanco de integridad referencial. |
| [SELECTEDVALUE](categorias/02-filtro.md#selectedvalue) | Filtro y contexto | Devuelve el valor de una columna cuando hay exactamente uno seleccionado; si no, un valor alterno. |
| [CONCATENATE](categorias/03-texto.md#concatenate) | Texto | Une dos textos en uno. |
| [CONCATENATEX](categorias/03-texto.md#concatenatex) | Texto | Recorre una tabla y une en un solo texto el resultado de una expresión por fila, con un separador. |
| [LEFT](categorias/03-texto.md#left) | Texto | Toma los primeros caracteres de un texto. |
| [RIGHT](categorias/03-texto.md#right) | Texto | Toma los últimos caracteres de un texto. |
| [MID](categorias/03-texto.md#mid) | Texto | Extrae un fragmento de texto desde una posición dada. |
| [LEN](categorias/03-texto.md#len) | Texto | Cuenta cuántos caracteres tiene un texto. |
| [UPPER](categorias/03-texto.md#upper) | Texto | Convierte un texto a mayúsculas. |
| [LOWER](categorias/03-texto.md#lower) | Texto | Convierte un texto a minúsculas. |
| [TRIM](categorias/03-texto.md#trim) | Texto | Quita espacios al inicio y al final, y deja un solo espacio entre palabras. |
| [SUBSTITUTE](categorias/03-texto.md#substitute) | Texto | Reemplaza un texto por otro dentro de una cadena. |
| [SEARCH](categorias/03-texto.md#search) | Texto | Devuelve la posición donde empieza un texto dentro de otro, sin distinguir mayúsculas. |
| [FORMAT](categorias/03-texto.md#format) | Texto | Convierte un número o fecha en texto con el formato indicado. |
| [VALUE](categorias/03-texto.md#value) | Texto | Convierte un texto que representa un número en número. |
| [CONTAINSSTRING](categorias/03-texto.md#containsstring) | Texto | VERDADERO si un texto contiene otro (no distingue mayúsculas). |
| [ISBLANK](categorias/05-informacion.md#isblank) | Información | VERDADERO si el valor está vacío. |
| [DIVIDE](categorias/06-matematicas.md#divide) | Matemáticas y trigonometría | División segura que no falla cuando el denominador es cero o vacío. |
| [ROUND](categorias/06-matematicas.md#round) | Matemáticas y trigonometría | Redondea un número a un número de decimales. |

## Sesión 3 - Relaciones e iteraciones

| Función | Tipo | Qué es |
|---|---|---|
| [BLANK](categorias/00-fundamentos.md#blank) | Fundamentos y sintaxis | Devuelve un valor vacío (equivalente a NULL en SQL). Es la forma correcta de "no mostrar nada". |
| [CALCULATE](categorias/02-filtro.md#calculate) | Filtro y contexto | Evalúa una expresión en un contexto de filtro modificado. Es la función más importante de DAX. |
| [CALCULATETABLE](categorias/02-filtro.md#calculatetable) | Filtro y contexto | Igual que CALCULATE pero devuelve una tabla filtrada en lugar de un número. |
| [FILTER](categorias/02-filtro.md#filter) | Filtro y contexto | Devuelve las filas de una tabla que cumplen una condición. Es un iterador. |
| [ALL](categorias/02-filtro.md#all) | Filtro y contexto | Quita los filtros de una tabla o de columnas específicas. También devuelve todas sus filas o valores. |
| [ALLEXCEPT](categorias/02-filtro.md#allexcept) | Filtro y contexto | Quita todos los filtros de una tabla excepto los de las columnas indicadas. |
| [ALLSELECTED](categorias/02-filtro.md#allselected) | Filtro y contexto | Quita los filtros del propio visual, pero respeta los que vienen de fuera (segmentadores, filtros de página). |
| [REMOVEFILTERS](categorias/02-filtro.md#removefilters) | Filtro y contexto | Quita filtros dentro de CALCULATE. Es la forma explícita y legible de ALL como modificador. |
| [KEEPFILTERS](categorias/02-filtro.md#keepfilters) | Filtro y contexto | Hace que un filtro de CALCULATE se sume (intersección) al filtro existente en lugar de reemplazarlo. |
| [VALUES](categorias/02-filtro.md#values) | Filtro y contexto | Devuelve los valores distintos visibles de una columna (o las filas visibles de una tabla). |
| [SELECTEDVALUE](categorias/02-filtro.md#selectedvalue) | Filtro y contexto | Devuelve el valor de una columna cuando hay exactamente uno seleccionado; si no, un valor alterno. |
| [HASONEVALUE](categorias/02-filtro.md#hasonevalue) | Filtro y contexto | VERDADERO si la columna tiene exactamente un valor visible en el contexto. |
| [ISFILTERED](categorias/02-filtro.md#isfiltered) | Filtro y contexto | VERDADERO si una columna o tabla tiene un filtro directo. |
| [EARLIER](categorias/02-filtro.md#earlier) | Filtro y contexto | Devuelve el valor de una columna en un contexto de fila "exterior" (anterior). Hoy se reemplaza casi siempre con VAR. |
| [LOOKUPVALUE](categorias/02-filtro.md#lookupvalue) | Filtro y contexto | Busca un valor en otra tabla según una o varias condiciones, como un BUSCARV, sin necesitar relación. |
| [CONCATENATEX](categorias/03-texto.md#concatenatex) | Texto | Recorre una tabla y une en un solo texto el resultado de una expresión por fila, con un separador. |
| [COMBINEVALUES](categorias/03-texto.md#combinevalues) | Texto | Une varios textos con un separador; pensada para crear llaves compuestas de relaciones. |
| [IF](categorias/04-logicas.md#if) | Lógicas y condicionales | Evalúa una condición y devuelve un valor si es verdadera y otro si es falsa. |
| [SWITCH](categorias/04-logicas.md#switch) | Lógicas y condicionales | Compara una expresión contra una lista de valores y devuelve el resultado del primero que coincida. |
| [AND](categorias/04-logicas.md#and) | Lógicas y condicionales | VERDADERO si las dos condiciones son verdaderas. |
| [OR](categorias/04-logicas.md#or) | Lógicas y condicionales | VERDADERO si al menos una de las dos condiciones es verdadera. |
| [NOT](categorias/04-logicas.md#not) | Lógicas y condicionales | Invierte un valor lógico. |
| [IFERROR](categorias/04-logicas.md#iferror) | Lógicas y condicionales | Devuelve un valor alterno si la expresión da error. |
| [COALESCE](categorias/04-logicas.md#coalesce) | Lógicas y condicionales | Devuelve el primer argumento que no esté vacío. |
| [TRUE](categorias/04-logicas.md#true) | Lógicas y condicionales | Devuelve el valor lógico VERDADERO. |
| [ISBLANK](categorias/05-informacion.md#isblank) | Información | VERDADERO si el valor está vacío. |
| [ISINSCOPE](categorias/05-informacion.md#isinscope) | Información | VERDADERO si la columna es el nivel actual de agrupación en el visual (por ejemplo, en una matriz). |
| [DIVIDE](categorias/06-matematicas.md#divide) | Matemáticas y trigonometría | División segura que no falla cuando el denominador es cero o vacío. |
| [RELATED](categorias/07-relaciones.md#related) | Relaciones | Trae un valor de la tabla del lado "uno" de una relación (de la dimensión a la tabla de hechos). |
| [RELATEDTABLE](categorias/07-relaciones.md#relatedtable) | Relaciones | Devuelve las filas relacionadas del lado "muchos" (de la dimensión hacia los hechos). |
| [USERELATIONSHIP](categorias/07-relaciones.md#userelationship) | Relaciones | Activa una relación inactiva solo durante un cálculo. |
| [CROSSFILTER](categorias/07-relaciones.md#crossfilter) | Relaciones | Cambia la dirección del filtro de una relación (o la desactiva) durante un cálculo. |
| [TREATAS](categorias/07-relaciones.md#treatas) | Relaciones | Aplica los valores de una tabla como filtro sobre columnas de otra tabla, como si existiera una relación. |
| [SUMX](categorias/08-iteradores.md#sumx) | Iteradores (funciones X) | Suma el resultado de una expresión evaluada en cada fila de una tabla. |
| [AVERAGEX](categorias/08-iteradores.md#averagex) | Iteradores (funciones X) | Promedio de una expresión evaluada por fila. |
| [MINX](categorias/08-iteradores.md#minx) | Iteradores (funciones X) | Mínimo de una expresión evaluada por fila. |
| [MAXX](categorias/08-iteradores.md#maxx) | Iteradores (funciones X) | Máximo de una expresión evaluada por fila. |
| [COUNTX](categorias/08-iteradores.md#countx) | Iteradores (funciones X) | Cuenta las filas donde la expresión da un valor no vacío. |
| [RANKX](categorias/08-iteradores.md#rankx) | Iteradores (funciones X) | Devuelve la posición de un elemento dentro de una lista, según una expresión. |
| [TOPN](categorias/13-tablas.md#topn) | Manipulación de tablas | Devuelve las primeras N filas de una tabla según una expresión. |

## Sesión 4 - Inteligencia temporal I

| Función | Tipo | Qué es |
|---|---|---|
| [CALCULATE](categorias/02-filtro.md#calculate) | Filtro y contexto | Evalúa una expresión en un contexto de filtro modificado. Es la función más importante de DAX. |
| [FORMAT](categorias/03-texto.md#format) | Texto | Convierte un número o fecha en texto con el formato indicado. |
| [USERELATIONSHIP](categorias/07-relaciones.md#userelationship) | Relaciones | Activa una relación inactiva solo durante un cálculo. |
| [SUMX](categorias/08-iteradores.md#sumx) | Iteradores (funciones X) | Suma el resultado de una expresión evaluada en cada fila de una tabla. |
| [CALENDAR](categorias/09-fecha-hora.md#calendar) | Fecha y hora | Crea una tabla con una columna [Date] que tiene todas las fechas entre dos fechas. |
| [CALENDARAUTO](categorias/09-fecha-hora.md#calendarauto) | Fecha y hora | Crea un calendario automáticamente según las fechas que existan en el modelo. |
| [DATE](categorias/09-fecha-hora.md#date) | Fecha y hora | Construye una fecha a partir de año, mes y día. |
| [YEAR](categorias/09-fecha-hora.md#year) | Fecha y hora | Devuelve el año de una fecha. |
| [MONTH](categorias/09-fecha-hora.md#month) | Fecha y hora | Devuelve el mes (1-12) de una fecha. |
| [DAY](categorias/09-fecha-hora.md#day) | Fecha y hora | Devuelve el día del mes (1-31). |
| [QUARTER](categorias/09-fecha-hora.md#quarter) | Fecha y hora | Devuelve el trimestre (1-4) de una fecha. |
| [WEEKDAY](categorias/09-fecha-hora.md#weekday) | Fecha y hora | Devuelve el día de la semana como número. |
| [WEEKNUM](categorias/09-fecha-hora.md#weeknum) | Fecha y hora | Número de la semana del año. |
| [TODAY](categorias/09-fecha-hora.md#today) | Fecha y hora | Fecha de hoy (sin hora). |
| [NOW](categorias/09-fecha-hora.md#now) | Fecha y hora | Fecha y hora actuales. |
| [DATEDIFF](categorias/09-fecha-hora.md#datediff) | Fecha y hora | Cuenta cuántos intervalos (días, meses, años...) hay entre dos fechas. |
| [EOMONTH](categorias/09-fecha-hora.md#eomonth) | Fecha y hora | Último día del mes, desplazado n meses. |
| [EDATE](categorias/09-fecha-hora.md#edate) | Fecha y hora | Misma fecha desplazada n meses. |
| [DATEVALUE](categorias/09-fecha-hora.md#datevalue) | Fecha y hora | Convierte un texto en fecha. |
| [YEARFRAC](categorias/09-fecha-hora.md#yearfrac) | Fecha y hora | Fracción de año entre dos fechas. |
| [NETWORKDAYS](categorias/09-fecha-hora.md#networkdays) | Fecha y hora | Días hábiles entre dos fechas, excluyendo fines de semana y festivos opcionales. |
| [TOTALYTD](categorias/10-inteligencia-tiempo.md#totalytd) | Inteligencia de tiempo | Acumulado desde el inicio del año hasta la fecha del contexto (Year To Date). |
| [TOTALQTD](categorias/10-inteligencia-tiempo.md#totalqtd) | Inteligencia de tiempo | Acumulado desde el inicio del trimestre (Quarter To Date). |
| [TOTALMTD](categorias/10-inteligencia-tiempo.md#totalmtd) | Inteligencia de tiempo | Acumulado desde el inicio del mes (Month To Date). |
| [DATESYTD](categorias/10-inteligencia-tiempo.md#datesytd) | Inteligencia de tiempo | Devuelve la tabla de fechas desde el inicio del año hasta la última fecha del contexto. |
| [DATESQTD](categorias/10-inteligencia-tiempo.md#datesqtd) | Inteligencia de tiempo | Fechas desde el inicio del trimestre hasta la última fecha del contexto. |
| [DATESMTD](categorias/10-inteligencia-tiempo.md#datesmtd) | Inteligencia de tiempo | Fechas desde el inicio del mes hasta la última fecha del contexto. |
| [SAMEPERIODLASTYEAR](categorias/10-inteligencia-tiempo.md#sameperiodlastyear) | Inteligencia de tiempo | Desplaza las fechas del contexto exactamente un año atrás. |
| [DATEADD](categorias/10-inteligencia-tiempo.md#dateadd) | Inteligencia de tiempo | Desplaza las fechas del contexto un número de días, meses, trimestres o años. |
| [PREVIOUSMONTH](categorias/10-inteligencia-tiempo.md#previousmonth) | Inteligencia de tiempo | Todas las fechas del mes anterior al primer día del contexto. |
| [DATESBETWEEN](categorias/10-inteligencia-tiempo.md#datesbetween) | Inteligencia de tiempo | Fechas entre una fecha inicial y una final (ambas incluidas). |
| [DATESINPERIOD](categorias/10-inteligencia-tiempo.md#datesinperiod) | Inteligencia de tiempo | Fechas desde una fecha dada, hacia atrás o adelante, por un número de intervalos. |
| [FIRSTDATE](categorias/10-inteligencia-tiempo.md#firstdate) | Inteligencia de tiempo | Primera fecha del contexto actual (como tabla de una fila). |
| [LASTDATE](categorias/10-inteligencia-tiempo.md#lastdate) | Inteligencia de tiempo | Última fecha del contexto actual (como tabla de una fila). |
| [STARTOFMONTH](categorias/10-inteligencia-tiempo.md#startofmonth) | Inteligencia de tiempo | Primera fecha del mes del contexto. |
| [STARTOFYEAR](categorias/10-inteligencia-tiempo.md#startofyear) | Inteligencia de tiempo | Primera fecha del año del contexto. |
| [ENDOFMONTH](categorias/10-inteligencia-tiempo.md#endofmonth) | Inteligencia de tiempo | Última fecha del mes del contexto. |
| [ENDOFYEAR](categorias/10-inteligencia-tiempo.md#endofyear) | Inteligencia de tiempo | Última fecha del año del contexto. |
| [ADDCOLUMNS](categorias/13-tablas.md#addcolumns) | Manipulación de tablas | Agrega columnas calculadas a una tabla. |

## Sesión 5 - Inteligencia temporal II

| Función | Tipo | Qué es |
|---|---|---|
| [CALCULATE](categorias/02-filtro.md#calculate) | Filtro y contexto | Evalúa una expresión en un contexto de filtro modificado. Es la función más importante de DAX. |
| [DIVIDE](categorias/06-matematicas.md#divide) | Matemáticas y trigonometría | División segura que no falla cuando el denominador es cero o vacío. |
| [AVERAGEX](categorias/08-iteradores.md#averagex) | Iteradores (funciones X) | Promedio de una expresión evaluada por fila. |
| [SAMEPERIODLASTYEAR](categorias/10-inteligencia-tiempo.md#sameperiodlastyear) | Inteligencia de tiempo | Desplaza las fechas del contexto exactamente un año atrás. |
| [DATEADD](categorias/10-inteligencia-tiempo.md#dateadd) | Inteligencia de tiempo | Desplaza las fechas del contexto un número de días, meses, trimestres o años. |
| [PARALLELPERIOD](categorias/10-inteligencia-tiempo.md#parallelperiod) | Inteligencia de tiempo | Devuelve el periodo completo (mes, trimestre o año) desplazado n intervalos. |
| [PREVIOUSMONTH](categorias/10-inteligencia-tiempo.md#previousmonth) | Inteligencia de tiempo | Todas las fechas del mes anterior al primer día del contexto. |
| [PREVIOUSQUARTER](categorias/10-inteligencia-tiempo.md#previousquarter) | Inteligencia de tiempo | Todas las fechas del trimestre anterior. |
| [PREVIOUSYEAR](categorias/10-inteligencia-tiempo.md#previousyear) | Inteligencia de tiempo | Todas las fechas del año anterior. |
| [PREVIOUSDAY](categorias/10-inteligencia-tiempo.md#previousday) | Inteligencia de tiempo | El día anterior al primer día del contexto. |
| [NEXTMONTH](categorias/10-inteligencia-tiempo.md#nextmonth) | Inteligencia de tiempo | Todas las fechas del mes siguiente. |
| [DATESINPERIOD](categorias/10-inteligencia-tiempo.md#datesinperiod) | Inteligencia de tiempo | Fechas desde una fecha dada, hacia atrás o adelante, por un número de intervalos. |
| [FIRSTNONBLANK](categorias/10-inteligencia-tiempo.md#firstnonblank) | Inteligencia de tiempo | Primer valor de una columna para el que una expresión no es vacía. |
| [LASTNONBLANK](categorias/10-inteligencia-tiempo.md#lastnonblank) | Inteligencia de tiempo | Último valor de una columna para el que una expresión no es vacía. |
| [OPENINGBALANCEMONTH](categorias/10-inteligencia-tiempo.md#openingbalancemonth) | Inteligencia de tiempo | Valor de una expresión al cierre del mes anterior (saldo de apertura del mes). |
| [CLOSINGBALANCEMONTH](categorias/10-inteligencia-tiempo.md#closingbalancemonth) | Inteligencia de tiempo | Valor de una expresión en el último día del mes (saldo de cierre). |
| [OFFSET](categorias/14-ventana.md#offset) | Funciones de ventana | Devuelve la fila que está a una distancia dada de la fila actual (anterior, siguiente...). |
| [WINDOW](categorias/14-ventana.md#window) | Funciones de ventana | Devuelve un rango de filas (ventana) relativo o absoluto a la fila actual. |
| [ORDERBY](categorias/14-ventana.md#orderby) | Funciones de ventana | Define el orden de las filas dentro de una función de ventana. |
| [PARTITIONBY](categorias/14-ventana.md#partitionby) | Funciones de ventana | Divide las filas en grupos donde la función de ventana se reinicia. |
| [RUNNINGSUM](categorias/15-calculos-visuales.md#runningsum) | Cálculos visuales | Suma acumulada a lo largo de un eje del visual. |
| [MOVINGAVERAGE](categorias/15-calculos-visuales.md#movingaverage) | Cálculos visuales | Promedio móvil de n elementos en el eje del visual. |
| [PREVIOUS](categorias/15-calculos-visuales.md#previous) | Cálculos visuales | Valor de la fila anterior en el visual. |

## Sesión 6 - Funciones financieras

| Función | Tipo | Qué es |
|---|---|---|
| [PRODUCT](categorias/01-agregacion.md#product) | Agregación | Multiplica todos los números de una columna. |
| [SELECTEDVALUE](categorias/02-filtro.md#selectedvalue) | Filtro y contexto | Devuelve el valor de una columna cuando hay exactamente uno seleccionado; si no, un valor alterno. |
| [ROUND](categorias/06-matematicas.md#round) | Matemáticas y trigonometría | Redondea un número a un número de decimales. |
| [POWER](categorias/06-matematicas.md#power) | Matemáticas y trigonometría | Eleva un número a una potencia. |
| [EXP](categorias/06-matematicas.md#exp) | Matemáticas y trigonometría | Número e elevado a una potencia. |
| [PRODUCTX](categorias/08-iteradores.md#productx) | Iteradores (funciones X) | Multiplica el resultado de una expresión evaluada por fila. |
| [YEARFRAC](categorias/09-fecha-hora.md#yearfrac) | Fecha y hora | Fracción de año entre dos fechas. |
| [PMT](categorias/11-financieras.md#pmt) | Financieras | Cuota fija periódica de un préstamo o anualidad (equivale a PAGO en Excel). |
| [IPMT](categorias/11-financieras.md#ipmt) | Financieras | Parte de intereses de una cuota específica. |
| [PPMT](categorias/11-financieras.md#ppmt) | Financieras | Parte de abono a capital de una cuota específica. |
| [FV](categorias/11-financieras.md#fv) | Financieras | Valor futuro de una inversión con aportes periódicos y tasa constante. |
| [PV](categorias/11-financieras.md#pv) | Financieras | Valor presente de una serie de pagos futuros iguales. |
| [NPER](categorias/11-financieras.md#nper) | Financieras | Número de periodos necesarios para pagar un préstamo o alcanzar una meta. |
| [RATE](categorias/11-financieras.md#rate) | Financieras | Tasa de interés por periodo implícita en un préstamo o inversión. |
| [CUMIPMT](categorias/11-financieras.md#cumipmt) | Financieras | Intereses acumulados pagados entre dos cuotas. |
| [CUMPRINC](categorias/11-financieras.md#cumprinc) | Financieras | Capital acumulado abonado entre dos cuotas. |
| [EFFECT](categorias/11-financieras.md#effect) | Financieras | Convierte una tasa nominal anual en tasa efectiva anual (EA). |
| [NOMINAL](categorias/11-financieras.md#nominal) | Financieras | Convierte una tasa efectiva anual en nominal anual. |
| [XNPV](categorias/11-financieras.md#xnpv) | Financieras | Valor presente neto (VPN) de flujos con fechas específicas, no necesariamente periódicas. |
| [XIRR](categorias/11-financieras.md#xirr) | Financieras | Tasa interna de retorno (TIR) de flujos con fechas específicas. |
| [RRI](categorias/11-financieras.md#rri) | Financieras | Tasa de crecimiento compuesta equivalente entre un valor inicial y uno final (CAGR). |
| [SLN](categorias/11-financieras.md#sln) | Financieras | Depreciación en línea recta por periodo. |
| [DB](categorias/11-financieras.md#db) | Financieras | Depreciación por saldo decreciente fijo. |
| [DDB](categorias/11-financieras.md#ddb) | Financieras | Depreciación por doble saldo decreciente (u otro factor). |
| [SYD](categorias/11-financieras.md#syd) | Financieras | Depreciación por suma de dígitos de los años. |
| [DISC](categorias/11-financieras.md#disc) | Financieras | Tasa de descuento de un título (por ejemplo, un TES o un CDT descontado). |
| [NPV e IRR (no existen en DAX)](categorias/11-financieras.md#npv-e-irr-no-existen-en-dax) | Financieras | VPN y TIR "periódicos" de Excel (VNA/TIR, NPV/IRR) NO existen en DAX. Escribirlos da el error "no se reconoce la función". En DAX se usan XNPV y XIRR, que trabajan con una tabla de flujos y sus fechas. |
| [GENERATESERIES](categorias/13-tablas.md#generateseries) | Manipulación de tablas | Crea una tabla de una columna [Value] con una serie numérica. |

## Sesión 7 - Funciones estadísticas

| Función | Tipo | Qué es |
|---|---|---|
| [AVERAGE](categorias/01-agregacion.md#average) | Agregación | Promedio aritmético de una columna numérica. |
| [MIN](categorias/01-agregacion.md#min) | Agregación | Valor más pequeño de una columna, o el menor entre dos valores. |
| [MAX](categorias/01-agregacion.md#max) | Agregación | Valor más grande de una columna, o el mayor entre dos valores. |
| [IF](categorias/04-logicas.md#if) | Lógicas y condicionales | Evalúa una condición y devuelve un valor si es verdadera y otro si es falsa. |
| [SWITCH](categorias/04-logicas.md#switch) | Lógicas y condicionales | Compara una expresión contra una lista de valores y devuelve el resultado del primero que coincida. |
| [ABS](categorias/06-matematicas.md#abs) | Matemáticas y trigonometría | Valor absoluto (sin signo). |
| [SQRT](categorias/06-matematicas.md#sqrt) | Matemáticas y trigonometría | Raíz cuadrada. |
| [EXP](categorias/06-matematicas.md#exp) | Matemáticas y trigonometría | Número e elevado a una potencia. |
| [LN](categorias/06-matematicas.md#ln) | Matemáticas y trigonometría | Logaritmo natural. |
| [RAND](categorias/06-matematicas.md#rand) | Matemáticas y trigonometría | Número aleatorio entre 0 y 1. |
| [RANDBETWEEN](categorias/06-matematicas.md#randbetween) | Matemáticas y trigonometría | Entero aleatorio entre dos valores. |
| [RANKX](categorias/08-iteradores.md#rankx) | Iteradores (funciones X) | Devuelve la posición de un elemento dentro de una lista, según una expresión. |
| [MEDIANX](categorias/08-iteradores.md#medianx) | Iteradores (funciones X) | Mediana de una expresión evaluada por fila. |
| [MEDIAN](categorias/12-estadisticas.md#median) | Estadísticas | Valor central de una columna. |
| [PERCENTILE.INC](categorias/12-estadisticas.md#percentileinc) | Estadísticas | Percentil k de una columna, con k entre 0 y 1 (incluidos). |
| [PERCENTILE.EXC](categorias/12-estadisticas.md#percentileexc) | Estadísticas | Percentil k, con k estrictamente entre 0 y 1. |
| [PERCENTILEX.INC](categorias/12-estadisticas.md#percentilexinc) | Estadísticas | Percentil de una expresión evaluada por fila. |
| [STDEV.S](categorias/12-estadisticas.md#stdevs) | Estadísticas | Desviación estándar muestral (divide por n - 1). |
| [STDEV.P](categorias/12-estadisticas.md#stdevp) | Estadísticas | Desviación estándar poblacional (divide por n). |
| [STDEVX.S](categorias/12-estadisticas.md#stdevxs) | Estadísticas | Desviación estándar muestral de una expresión evaluada por fila. |
| [VAR.S](categorias/12-estadisticas.md#vars) | Estadísticas | Varianza muestral. |
| [VAR.P](categorias/12-estadisticas.md#varp) | Estadísticas | Varianza poblacional. |
| [GEOMEAN](categorias/12-estadisticas.md#geomean) | Estadísticas | Media geométrica de una columna. |
| [NORM.DIST](categorias/12-estadisticas.md#normdist) | Estadísticas | Distribución normal para una media y desviación dadas. |
| [NORM.INV](categorias/12-estadisticas.md#norminv) | Estadísticas | Inversa de la normal - el valor x que deja una probabilidad acumulada dada. |
| [NORM.S.DIST](categorias/12-estadisticas.md#normsdist) | Estadísticas | Distribución normal estándar (media 0, desviación 1). |
| [NORM.S.INV](categorias/12-estadisticas.md#normsinv) | Estadísticas | Inversa de la normal estándar (valor z crítico). |
| [T.DIST](categorias/12-estadisticas.md#tdist) | Estadísticas | Distribución t de Student (cola izquierda). |
| [T.INV.2T](categorias/12-estadisticas.md#tinv2t) | Estadísticas | Valor t crítico de dos colas. |
| [CONFIDENCE.NORM](categorias/12-estadisticas.md#confidencenorm) | Estadísticas | Margen de error de un intervalo de confianza para la media, con la normal. |
| [CONFIDENCE.T](categorias/12-estadisticas.md#confidencet) | Estadísticas | Margen de error de un intervalo de confianza con la t de Student. |
| [RANK.EQ](categorias/12-estadisticas.md#rankeq) | Estadísticas | Posición de un número dentro de una columna. |
| [LINEST](categorias/12-estadisticas.md#linest) | Estadísticas | Regresión lineal por mínimos cuadrados entre columnas del modelo. |
| [LINESTX](categorias/12-estadisticas.md#linestx) | Estadísticas | Regresión lineal sobre expresiones evaluadas por fila. |
| [SAMPLE](categorias/12-estadisticas.md#sample) | Estadísticas | Devuelve una muestra de n filas de una tabla. |
| [Moda y correlación (no existen en DAX)](categorias/12-estadisticas.md#moda-y-correlación-no-existen-en-dax) | Estadísticas | DAX no trae MODE (moda) ni CORREL (correlación) como en Excel. Se construyen con iteradores, y para la correlación también existe la medida rápida "Coeficiente de correlación". |
| [RANK](categorias/14-ventana.md#rank) | Funciones de ventana | Ranking moderno por orden y partición. |

## Sesión 8 - Creación y manipulación de tablas

| Función | Tipo | Qué es |
|---|---|---|
| [Constructor de tabla { }](categorias/00-fundamentos.md#constructor-de-tabla--) | Fundamentos y sintaxis | Forma abreviada de escribir una tabla a mano dentro de una fórmula, con llaves. |
| [COUNTROWS](categorias/01-agregacion.md#countrows) | Agregación | Cuenta las filas de una tabla (física o virtual). |
| [CALCULATETABLE](categorias/02-filtro.md#calculatetable) | Filtro y contexto | Igual que CALCULATE pero devuelve una tabla filtrada en lugar de un número. |
| [FILTER](categorias/02-filtro.md#filter) | Filtro y contexto | Devuelve las filas de una tabla que cumplen una condición. Es un iterador. |
| [VALUES](categorias/02-filtro.md#values) | Filtro y contexto | Devuelve los valores distintos visibles de una columna (o las filas visibles de una tabla). |
| [DISTINCT](categorias/02-filtro.md#distinct) | Filtro y contexto | Devuelve los valores únicos de una columna o tabla, sin agregar la fila en blanco de integridad referencial. |
| [LOOKUPVALUE](categorias/02-filtro.md#lookupvalue) | Filtro y contexto | Busca un valor en otra tabla según una o varias condiciones, como un BUSCARV, sin necesitar relación. |
| [ISEMPTY](categorias/05-informacion.md#isempty) | Información | VERDADERO si una tabla (física o virtual) no tiene filas. |
| [MOD](categorias/06-matematicas.md#mod) | Matemáticas y trigonometría | Devuelve el residuo de una división. |
| [RANDBETWEEN](categorias/06-matematicas.md#randbetween) | Matemáticas y trigonometría | Entero aleatorio entre dos valores. |
| [RELATED](categorias/07-relaciones.md#related) | Relaciones | Trae un valor de la tabla del lado "uno" de una relación (de la dimensión a la tabla de hechos). |
| [TREATAS](categorias/07-relaciones.md#treatas) | Relaciones | Aplica los valores de una tabla como filtro sobre columnas de otra tabla, como si existiera una relación. |
| [CALENDAR](categorias/09-fecha-hora.md#calendar) | Fecha y hora | Crea una tabla con una columna [Date] que tiene todas las fechas entre dos fechas. |
| [CALENDARAUTO](categorias/09-fecha-hora.md#calendarauto) | Fecha y hora | Crea un calendario automáticamente según las fechas que existan en el modelo. |
| [SAMPLE](categorias/12-estadisticas.md#sample) | Estadísticas | Devuelve una muestra de n filas de una tabla. |
| [ADDCOLUMNS](categorias/13-tablas.md#addcolumns) | Manipulación de tablas | Agrega columnas calculadas a una tabla. |
| [SELECTCOLUMNS](categorias/13-tablas.md#selectcolumns) | Manipulación de tablas | Crea una tabla solo con las columnas que se indiquen (y con los nombres que se elijan). |
| [SUMMARIZE](categorias/13-tablas.md#summarize) | Manipulación de tablas | Agrupa una tabla por una o más columnas (como GROUP BY). |
| [SUMMARIZECOLUMNS](categorias/13-tablas.md#summarizecolumns) | Manipulación de tablas | Agrupa y agrega en una sola función; es la que Power BI usa internamente para cada visual. |
| [GROUPBY](categorias/13-tablas.md#groupby) | Manipulación de tablas | Agrupa y agrega usando CURRENTGROUP(), sin transición de contexto. |
| [CURRENTGROUP](categorias/13-tablas.md#currentgroup) | Manipulación de tablas | Dentro de GROUPBY, representa las filas del grupo actual. |
| [CROSSJOIN](categorias/13-tablas.md#crossjoin) | Manipulación de tablas | Producto cartesiano - todas las combinaciones entre las filas de dos o más tablas. |
| [UNION](categorias/13-tablas.md#union) | Manipulación de tablas | Apila tablas con la misma cantidad de columnas (como UNION ALL de SQL). |
| [INTERSECT](categorias/13-tablas.md#intersect) | Manipulación de tablas | Filas que aparecen en ambas tablas (identificación de valores comunes). |
| [EXCEPT](categorias/13-tablas.md#except) | Manipulación de tablas | Filas de la primera tabla que no están en la segunda. |
| [NATURALINNERJOIN](categorias/13-tablas.md#naturalinnerjoin) | Manipulación de tablas | Une dos tablas por las columnas con el mismo nombre, conservando solo coincidencias (INNER JOIN). |
| [NATURALLEFTOUTERJOIN](categorias/13-tablas.md#naturalleftouterjoin) | Manipulación de tablas | Une dos tablas conservando todas las filas de la izquierda (LEFT JOIN). |
| [GENERATE](categorias/13-tablas.md#generate) | Manipulación de tablas | Para cada fila de la tabla 1, evalúa la tabla 2 y combina los resultados (como CROSS APPLY). |
| [GENERATESERIES](categorias/13-tablas.md#generateseries) | Manipulación de tablas | Crea una tabla de una columna [Value] con una serie numérica. |
| [DATATABLE](categorias/13-tablas.md#datatable) | Manipulación de tablas | Crea una tabla escrita a mano, con nombres y tipos de columna. |
| [ROW](categorias/13-tablas.md#row) | Manipulación de tablas | Crea una tabla de una sola fila con las columnas indicadas. |
| [TOPN](categorias/13-tablas.md#topn) | Manipulación de tablas | Devuelve las primeras N filas de una tabla según una expresión. |

## Sesión 9 - Integración con Python y R

Esta sesión se trabaja en la sección de [integraciones con Python y R](../integraciones/README.md).


## Sesión 10 - DAX Editor y DAX Studio

| Función | Tipo | Qué es |
|---|---|---|
| [VAR / RETURN](categorias/00-fundamentos.md#var--return) | Fundamentos y sintaxis | Palabras clave para declarar variables dentro de una fórmula. Hacen el código más legible, evitan repetir cálculos y "congelan" un valor en el contexto donde se declaró. |
| [FUNCTION (funciones definidas por el usuario)](categorias/00-fundamentos.md#function-funciones-definidas-por-el-usuario) | Fundamentos y sintaxis | Permite crear funciones DAX propias, con parámetros, para reutilizar lógica en todo el modelo. Están disponibles de forma general en Power BI desde la versión de junio de 2026. |
| [COUNTROWS](categorias/01-agregacion.md#countrows) | Agregación | Cuenta las filas de una tabla (física o virtual). |
| [DISTINCTCOUNT](categorias/01-agregacion.md#distinctcount) | Agregación | Cuenta los valores distintos de una columna. |
| [FILTER](categorias/02-filtro.md#filter) | Filtro y contexto | Devuelve las filas de una tabla que cumplen una condición. Es un iterador. |
| [SELECTEDMEASURE](categorias/02-filtro.md#selectedmeasure) | Filtro y contexto | En grupos de cálculo, representa "la medida que el usuario puso en el visual". |
| [DIVIDE](categorias/06-matematicas.md#divide) | Matemáticas y trigonometría | División segura que no falla cuando el denominador es cero o vacío. |
| [AVERAGEX](categorias/08-iteradores.md#averagex) | Iteradores (funciones X) | Promedio de una expresión evaluada por fila. |
| [ADDCOLUMNS](categorias/13-tablas.md#addcolumns) | Manipulación de tablas | Agrega columnas calculadas a una tabla. |
| [SELECTCOLUMNS](categorias/13-tablas.md#selectcolumns) | Manipulación de tablas | Crea una tabla solo con las columnas que se indiquen (y con los nombres que se elijan). |
| [SUMMARIZE](categorias/13-tablas.md#summarize) | Manipulación de tablas | Agrupa una tabla por una o más columnas (como GROUP BY). |
| [SUMMARIZECOLUMNS](categorias/13-tablas.md#summarizecolumns) | Manipulación de tablas | Agrupa y agrega en una sola función; es la que Power BI usa internamente para cada visual. |
| [ROW](categorias/13-tablas.md#row) | Manipulación de tablas | Crea una tabla de una sola fila con las columnas indicadas. |
| [TOPN](categorias/13-tablas.md#topn) | Manipulación de tablas | Devuelve las primeras N filas de una tabla según una expresión. |
| [EVALUATE](categorias/16-consultas.md#evaluate) | Consultas DAX (DAX Studio y vista de consultas) | Instrucción que ejecuta una expresión de tabla y muestra el resultado. |
| [DEFINE](categorias/16-consultas.md#define) | Consultas DAX (DAX Studio y vista de consultas) | Bloque para declarar medidas, variables, tablas, columnas o funciones que existen solo durante la consulta. |
| [ORDER BY](categorias/16-consultas.md#order-by) | Consultas DAX (DAX Studio y vista de consultas) | Ordena el resultado de un EVALUATE. |
| [INFO.VIEW.MEASURES](categorias/16-consultas.md#infoviewmeasures) | Consultas DAX (DAX Studio y vista de consultas) | Lista todas las medidas del modelo con su expresión, tabla, formato y descripción. |
| [EVALUATEANDLOG](categorias/16-consultas.md#evaluateandlog) | Consultas DAX (DAX Studio y vista de consultas) | Devuelve el mismo resultado de la expresión, y además registra los valores intermedios para depurar. |

## Complementarias

| Función | Tipo | Qué es |
|---|---|---|
| [AVERAGEA](categorias/01-agregacion.md#averagea) | Agregación | Promedio que también considera valores no numéricos (texto cuenta como 0, VERDADERO como 1). |
| [DISTINCTCOUNTNOBLANK](categorias/01-agregacion.md#distinctcountnoblank) | Agregación | Cuenta valores distintos sin contar el vacío. |
| [APPROXIMATEDISTINCTCOUNT](categorias/01-agregacion.md#approximatedistinctcount) | Agregación | Conteo de distintos aproximado, mucho más rápido en orígenes DirectQuery grandes. |
| [HASONEFILTER](categorias/02-filtro.md#hasonefilter) | Filtro y contexto | VERDADERO si la columna tiene exactamente un valor filtrado directamente. |
| [ISCROSSFILTERED](categorias/02-filtro.md#iscrossfiltered) | Filtro y contexto | VERDADERO si una columna o tabla está filtrada directa o indirectamente (por relación). |
| [EARLIEST](categorias/02-filtro.md#earliest) | Filtro y contexto | Igual que EARLIER, pero toma el contexto de fila más externo. |
| [ALLNOBLANKROW](categorias/02-filtro.md#allnoblankrow) | Filtro y contexto | Como ALL, pero sin la fila en blanco que DAX agrega por relaciones rotas. |
| [REPLACE](categorias/03-texto.md#replace) | Texto | Reemplaza caracteres según su posición. |
| [FIND](categorias/03-texto.md#find) | Texto | Como SEARCH pero distingue mayúsculas y no acepta comodines. |
| [REPT](categorias/03-texto.md#rept) | Texto | Repite un texto un número de veces. |
| [UNICHAR](categorias/03-texto.md#unichar) | Texto | Devuelve el carácter Unicode de un código numérico (flechas, íconos, emojis). |
| [EXACT](categorias/03-texto.md#exact) | Texto | Compara dos textos distinguiendo mayúsculas. |
| [FIXED](categorias/03-texto.md#fixed) | Texto | Redondea un número y lo devuelve como texto, con o sin separador de miles. |
| [CONTAINSSTRINGEXACT](categorias/03-texto.md#containsstringexact) | Texto | Igual que CONTAINSSTRING pero distingue mayúsculas. |
| [IF.EAGER](categorias/04-logicas.md#ifeager) | Lógicas y condicionales | Igual que IF pero evalúa ambas ramas antes de decidir. |
| [FALSE](categorias/04-logicas.md#false) | Lógicas y condicionales | Devuelve el valor lógico FALSO. |
| [ISERROR](categorias/05-informacion.md#iserror) | Información | VERDADERO si la expresión produce error. |
| [ISNUMBER](categorias/05-informacion.md#isnumber) | Información | VERDADERO si el valor es numérico. |
| [ISTEXT](categorias/05-informacion.md#istext) | Información | VERDADERO si el valor es texto. |
| [ISNONTEXT](categorias/05-informacion.md#isnontext) | Información | VERDADERO si el valor no es texto (incluye BLANK). |
| [ISLOGICAL](categorias/05-informacion.md#islogical) | Información | VERDADERO si el valor es VERDADERO o FALSO. |
| [CONTAINS](categorias/05-informacion.md#contains) | Información | VERDADERO si en una tabla existe al menos una fila con los valores indicados. |
| [CONTAINSROW](categorias/05-informacion.md#containsrow) | Información | VERDADERO si una fila (tupla de valores) existe en una tabla. Es lo que hace el operador IN. |
| [USERPRINCIPALNAME](categorias/05-informacion.md#userprincipalname) | Información | Devuelve el correo del usuario que está viendo el informe. |
| [USERNAME](categorias/05-informacion.md#username) | Información | Devuelve el nombre del usuario actual (en Desktop, DOMINIO\usuario; en el servicio, el correo). |
| [ROUNDUP](categorias/06-matematicas.md#roundup) | Matemáticas y trigonometría | Redondea siempre hacia arriba (alejándose de cero). |
| [ROUNDDOWN](categorias/06-matematicas.md#rounddown) | Matemáticas y trigonometría | Redondea siempre hacia abajo (hacia cero). |
| [MROUND](categorias/06-matematicas.md#mround) | Matemáticas y trigonometría | Redondea al múltiplo más cercano de un número. |
| [INT](categorias/06-matematicas.md#int) | Matemáticas y trigonometría | Redondea hacia abajo al entero más cercano. |
| [TRUNC](categorias/06-matematicas.md#trunc) | Matemáticas y trigonometría | Corta los decimales sin redondear. |
| [QUOTIENT](categorias/06-matematicas.md#quotient) | Matemáticas y trigonometría | Parte entera de una división. |
| [SIGN](categorias/06-matematicas.md#sign) | Matemáticas y trigonometría | Devuelve 1 si es positivo, -1 si es negativo y 0 si es cero. |
| [LOG](categorias/06-matematicas.md#log) | Matemáticas y trigonometría | Logaritmo en la base indicada. |
| [LOG10](categorias/06-matematicas.md#log10) | Matemáticas y trigonometría | Logaritmo en base 10. |
| [CEILING](categorias/06-matematicas.md#ceiling) | Matemáticas y trigonometría | Redondea hacia arriba al múltiplo indicado. |
| [FLOOR](categorias/06-matematicas.md#floor) | Matemáticas y trigonometría | Redondea hacia abajo al múltiplo indicado. |
| [PI](categorias/06-matematicas.md#pi) | Matemáticas y trigonometría | Devuelve el número π (3.14159...). |
| [COUNTAX](categorias/08-iteradores.md#countax) | Iteradores (funciones X) | Como COUNTX, pero también cuenta resultados lógicos y de texto. |
| [UTCNOW](categorias/09-fecha-hora.md#utcnow) | Fecha y hora | Fecha y hora actuales en UTC. |
| [UTCTODAY](categorias/09-fecha-hora.md#utctoday) | Fecha y hora | Fecha actual en UTC. |
| [TIME](categorias/09-fecha-hora.md#time) | Fecha y hora | Construye una hora a partir de horas, minutos y segundos. |
| [HOUR](categorias/09-fecha-hora.md#hour) | Fecha y hora | Devuelve la hora (0-23) de un valor de fecha/hora. |
| [MINUTE](categorias/09-fecha-hora.md#minute) | Fecha y hora | Devuelve los minutos (0-59) de una fecha/hora. |
| [SECOND](categorias/09-fecha-hora.md#second) | Fecha y hora | Devuelve los segundos (0-59) de una fecha/hora. |
| [NEXTQUARTER](categorias/10-inteligencia-tiempo.md#nextquarter) | Inteligencia de tiempo | Todas las fechas del trimestre siguiente. |
| [NEXTYEAR](categorias/10-inteligencia-tiempo.md#nextyear) | Inteligencia de tiempo | Todas las fechas del año siguiente. |
| [NEXTDAY](categorias/10-inteligencia-tiempo.md#nextday) | Inteligencia de tiempo | El día siguiente al último día del contexto. |
| [STARTOFQUARTER](categorias/10-inteligencia-tiempo.md#startofquarter) | Inteligencia de tiempo | Primera fecha del trimestre del contexto. |
| [ENDOFQUARTER](categorias/10-inteligencia-tiempo.md#endofquarter) | Inteligencia de tiempo | Última fecha del trimestre del contexto. |
| [OPENINGBALANCEYEAR](categorias/10-inteligencia-tiempo.md#openingbalanceyear) | Inteligencia de tiempo | Saldo al cierre del año anterior (apertura del año). |
| [CLOSINGBALANCEYEAR](categorias/10-inteligencia-tiempo.md#closingbalanceyear) | Inteligencia de tiempo | Saldo al último día del año. |
| [PDURATION](categorias/11-financieras.md#pduration) | Financieras | Periodos necesarios para que una inversión alcance un valor objetivo. |
| [VDB](categorias/11-financieras.md#vdb) | Financieras | Depreciación por saldo decreciente para cualquier tramo de periodos, con cambio opcional a línea recta. |
| [STDEVX.P](categorias/12-estadisticas.md#stdevxp) | Estadísticas | Desviación estándar poblacional de una expresión por fila. |
| [VARX.S](categorias/12-estadisticas.md#varxs) | Estadísticas | Varianza muestral de una expresión por fila. |
| [GEOMEANX](categorias/12-estadisticas.md#geomeanx) | Estadísticas | Media geométrica de una expresión por fila. |
| [T.INV](categorias/12-estadisticas.md#tinv) | Estadísticas | Inversa de la t de Student de cola izquierda. |
| [POISSON.DIST](categorias/12-estadisticas.md#poissondist) | Estadísticas | Probabilidad de un número de eventos en un intervalo, dado un promedio. |
| [EXPON.DIST](categorias/12-estadisticas.md#expondist) | Estadísticas | Distribución exponencial (tiempo entre eventos). |
| [GENERATEALL](categorias/13-tablas.md#generateall) | Manipulación de tablas | Igual que GENERATE, pero conserva las filas de tabla1 aunque tabla2 quede vacía. |
| [ADDMISSINGITEMS](categorias/13-tablas.md#addmissingitems) | Manipulación de tablas | Agrega a un resultado agrupado las combinaciones sin datos (para mostrar ceros o vacíos). |
| [FILTERS](categorias/13-tablas.md#filters) | Manipulación de tablas | Devuelve los valores filtrados directamente en una columna. |
| [SUBSTITUTEWITHINDEX](categorias/13-tablas.md#substitutewithindex) | Manipulación de tablas | Reemplaza columnas comunes entre dos tablas por un índice numérico. |
| [INDEX](categorias/14-ventana.md#index) | Funciones de ventana | Devuelve la fila en una posición absoluta (primera, última, n-ésima). |
| [ROWNUMBER](categorias/14-ventana.md#rownumber) | Funciones de ventana | Numeración consecutiva única por orden y partición. |
| [MATCHBY](categorias/14-ventana.md#matchby) | Funciones de ventana | Indica qué columnas identifican de forma única la fila actual en funciones de ventana. |
| [NEXT](categorias/15-calculos-visuales.md#next) | Cálculos visuales | Valor de la fila siguiente en el visual. |
| [FIRST](categorias/15-calculos-visuales.md#first) | Cálculos visuales | Valor de la primera fila del eje. |
| [LAST](categorias/15-calculos-visuales.md#last) | Cálculos visuales | Valor de la última fila del eje. |
| [COLLAPSE](categorias/15-calculos-visuales.md#collapse) | Cálculos visuales | Evalúa una expresión en el nivel padre de la jerarquía del visual. |
| [COLLAPSEALL](categorias/15-calculos-visuales.md#collapseall) | Cálculos visuales | Evalúa una expresión en el total general del eje. |
| [EXPAND](categorias/15-calculos-visuales.md#expand) | Cálculos visuales | Evalúa una expresión en el nivel hijo (más detallado) y la agrega. |
| [LOOKUP](categorias/15-calculos-visuales.md#lookup) | Cálculos visuales | Busca el valor de una expresión en otra celda de la cuadrícula del visual. |
| [START AT](categorias/16-consultas.md#start-at) | Consultas DAX (DAX Studio y vista de consultas) | Indica desde qué valor empieza el resultado ordenado (paginación). |
| [PATH](categorias/17-padre-hijo.md#path) | Jerarquías padre-hijo | Devuelve la ruta completa desde la raíz hasta la fila, como texto separado por barras. |
| [PATHITEM](categorias/17-padre-hijo.md#pathitem) | Jerarquías padre-hijo | Devuelve el elemento en una posición de la ruta. |
| [PATHITEMREVERSE](categorias/17-padre-hijo.md#pathitemreverse) | Jerarquías padre-hijo | Igual que PATHITEM, contando desde el final. |
| [PATHLENGTH](categorias/17-padre-hijo.md#pathlength) | Jerarquías padre-hijo | Número de niveles de la ruta. |
| [PATHCONTAINS](categorias/17-padre-hijo.md#pathcontains) | Jerarquías padre-hijo | VERDADERO si un elemento está en la ruta. |
