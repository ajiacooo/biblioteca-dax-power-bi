# Todas las funciones DAX

[← Biblioteca DAX](README.md) · [Por sesión](por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Este archivo reúne **todas las fichas** de la biblioteca, ordenadas por tipo de función.
Usa `Ctrl + F` para buscar, o el [buscador web](https://ajiacooo.github.io/biblioteca-dax-power-bi/) para filtrar por categoría, sesión, nivel o tipo de resultado.

## Indice

**Fundamentos y sintaxis** (7): [Medida vs. Columna calculada](#medida-vs-columna-calculada) · [VAR / RETURN](#var--return) · [Operadores DAX](#operadores-dax) · [Comentarios](#comentarios) · [BLANK](#blank) · [Constructor de tabla { }](#constructor-de-tabla--) · [FUNCTION (funciones definidas por el usuario)](#function-funciones-definidas-por-el-usuario)

**Agregación** (13): [SUM](#sum) · [AVERAGE](#average) · [AVERAGEA](#averagea) · [MIN](#min) · [MAX](#max) · [COUNT](#count) · [COUNTA](#counta) · [COUNTROWS](#countrows) · [COUNTBLANK](#countblank) · [DISTINCTCOUNT](#distinctcount) · [DISTINCTCOUNTNOBLANK](#distinctcountnoblank) · [PRODUCT](#product) · [APPROXIMATEDISTINCTCOUNT](#approximatedistinctcount)

**Filtro y contexto** (20): [CALCULATE](#calculate) · [CALCULATETABLE](#calculatetable) · [FILTER](#filter) · [ALL](#all) · [ALLEXCEPT](#allexcept) · [ALLSELECTED](#allselected) · [REMOVEFILTERS](#removefilters) · [KEEPFILTERS](#keepfilters) · [VALUES](#values) · [DISTINCT](#distinct) · [SELECTEDVALUE](#selectedvalue) · [HASONEVALUE](#hasonevalue) · [HASONEFILTER](#hasonefilter) · [ISFILTERED](#isfiltered) · [ISCROSSFILTERED](#iscrossfiltered) · [EARLIER](#earlier) · [EARLIEST](#earliest) · [LOOKUPVALUE](#lookupvalue) · [ALLNOBLANKROW](#allnoblankrow) · [SELECTEDMEASURE](#selectedmeasure)

**Texto** (22): [CONCATENATE](#concatenate) · [CONCATENATEX](#concatenatex) · [LEFT](#left) · [RIGHT](#right) · [MID](#mid) · [LEN](#len) · [UPPER](#upper) · [LOWER](#lower) · [TRIM](#trim) · [SUBSTITUTE](#substitute) · [REPLACE](#replace) · [SEARCH](#search) · [FIND](#find) · [FORMAT](#format) · [VALUE](#value) · [REPT](#rept) · [UNICHAR](#unichar) · [EXACT](#exact) · [FIXED](#fixed) · [COMBINEVALUES](#combinevalues) · [CONTAINSSTRING](#containsstring) · [CONTAINSSTRINGEXACT](#containsstringexact)

**Lógicas y condicionales** (10): [IF](#if) · [IF.EAGER](#ifeager) · [SWITCH](#switch) · [AND](#and) · [OR](#or) · [NOT](#not) · [IFERROR](#iferror) · [COALESCE](#coalesce) · [TRUE](#true) · [FALSE](#false)

**Información** (12): [ISBLANK](#isblank) · [ISERROR](#iserror) · [ISNUMBER](#isnumber) · [ISTEXT](#istext) · [ISNONTEXT](#isnontext) · [ISLOGICAL](#islogical) · [ISINSCOPE](#isinscope) · [CONTAINS](#contains) · [CONTAINSROW](#containsrow) · [USERPRINCIPALNAME](#userprincipalname) · [USERNAME](#username) · [ISEMPTY](#isempty)

**Matemáticas y trigonometría** (22): [DIVIDE](#divide) · [ROUND](#round) · [ROUNDUP](#roundup) · [ROUNDDOWN](#rounddown) · [MROUND](#mround) · [INT](#int) · [TRUNC](#trunc) · [MOD](#mod) · [QUOTIENT](#quotient) · [ABS](#abs) · [SIGN](#sign) · [POWER](#power) · [SQRT](#sqrt) · [EXP](#exp) · [LN](#ln) · [LOG](#log) · [LOG10](#log10) · [CEILING](#ceiling) · [FLOOR](#floor) · [RAND](#rand) · [RANDBETWEEN](#randbetween) · [PI](#pi)

**Relaciones** (5): [RELATED](#related) · [RELATEDTABLE](#relatedtable) · [USERELATIONSHIP](#userelationship) · [CROSSFILTER](#crossfilter) · [TREATAS](#treatas)

**Iteradores (funciones X)** (9): [SUMX](#sumx) · [AVERAGEX](#averagex) · [MINX](#minx) · [MAXX](#maxx) · [COUNTX](#countx) · [COUNTAX](#countax) · [PRODUCTX](#productx) · [RANKX](#rankx) · [MEDIANX](#medianx)

**Fecha y hora** (23): [CALENDAR](#calendar) · [CALENDARAUTO](#calendarauto) · [DATE](#date) · [YEAR](#year) · [MONTH](#month) · [DAY](#day) · [QUARTER](#quarter) · [WEEKDAY](#weekday) · [WEEKNUM](#weeknum) · [TODAY](#today) · [NOW](#now) · [UTCNOW](#utcnow) · [UTCTODAY](#utctoday) · [TIME](#time) · [HOUR](#hour) · [MINUTE](#minute) · [SECOND](#second) · [DATEDIFF](#datediff) · [EOMONTH](#eomonth) · [EDATE](#edate) · [DATEVALUE](#datevalue) · [YEARFRAC](#yearfrac) · [NETWORKDAYS](#networkdays)

**Inteligencia de tiempo** (33): [TOTALYTD](#totalytd) · [TOTALQTD](#totalqtd) · [TOTALMTD](#totalmtd) · [DATESYTD](#datesytd) · [DATESQTD](#datesqtd) · [DATESMTD](#datesmtd) · [SAMEPERIODLASTYEAR](#sameperiodlastyear) · [DATEADD](#dateadd) · [PARALLELPERIOD](#parallelperiod) · [PREVIOUSMONTH](#previousmonth) · [PREVIOUSQUARTER](#previousquarter) · [PREVIOUSYEAR](#previousyear) · [PREVIOUSDAY](#previousday) · [NEXTMONTH](#nextmonth) · [NEXTQUARTER](#nextquarter) · [NEXTYEAR](#nextyear) · [NEXTDAY](#nextday) · [DATESBETWEEN](#datesbetween) · [DATESINPERIOD](#datesinperiod) · [FIRSTDATE](#firstdate) · [LASTDATE](#lastdate) · [FIRSTNONBLANK](#firstnonblank) · [LASTNONBLANK](#lastnonblank) · [STARTOFMONTH](#startofmonth) · [STARTOFQUARTER](#startofquarter) · [STARTOFYEAR](#startofyear) · [ENDOFMONTH](#endofmonth) · [ENDOFQUARTER](#endofquarter) · [ENDOFYEAR](#endofyear) · [OPENINGBALANCEMONTH](#openingbalancemonth) · [CLOSINGBALANCEMONTH](#closingbalancemonth) · [OPENINGBALANCEYEAR](#openingbalanceyear) · [CLOSINGBALANCEYEAR](#closingbalanceyear)

**Financieras** (22): [PMT](#pmt) · [IPMT](#ipmt) · [PPMT](#ppmt) · [FV](#fv) · [PV](#pv) · [NPER](#nper) · [RATE](#rate) · [CUMIPMT](#cumipmt) · [CUMPRINC](#cumprinc) · [EFFECT](#effect) · [NOMINAL](#nominal) · [XNPV](#xnpv) · [XIRR](#xirr) · [RRI](#rri) · [PDURATION](#pduration) · [SLN](#sln) · [DB](#db) · [DDB](#ddb) · [SYD](#syd) · [VDB](#vdb) · [DISC](#disc) · [NPV e IRR (no existen en DAX)](#npv-e-irr-no-existen-en-dax)

**Estadísticas** (29): [MEDIAN](#median) · [PERCENTILE.INC](#percentileinc) · [PERCENTILE.EXC](#percentileexc) · [PERCENTILEX.INC](#percentilexinc) · [STDEV.S](#stdevs) · [STDEV.P](#stdevp) · [STDEVX.S](#stdevxs) · [STDEVX.P](#stdevxp) · [VAR.S](#vars) · [VAR.P](#varp) · [VARX.S](#varxs) · [GEOMEAN](#geomean) · [GEOMEANX](#geomeanx) · [NORM.DIST](#normdist) · [NORM.INV](#norminv) · [NORM.S.DIST](#normsdist) · [NORM.S.INV](#normsinv) · [T.DIST](#tdist) · [T.INV.2T](#tinv2t) · [T.INV](#tinv) · [CONFIDENCE.NORM](#confidencenorm) · [CONFIDENCE.T](#confidencet) · [POISSON.DIST](#poissondist) · [EXPON.DIST](#expondist) · [RANK.EQ](#rankeq) · [LINEST](#linest) · [LINESTX](#linestx) · [SAMPLE](#sample) · [Moda y correlación (no existen en DAX)](#moda-y-correlación-no-existen-en-dax)

**Manipulación de tablas** (21): [ADDCOLUMNS](#addcolumns) · [SELECTCOLUMNS](#selectcolumns) · [SUMMARIZE](#summarize) · [SUMMARIZECOLUMNS](#summarizecolumns) · [GROUPBY](#groupby) · [CURRENTGROUP](#currentgroup) · [CROSSJOIN](#crossjoin) · [UNION](#union) · [INTERSECT](#intersect) · [EXCEPT](#except) · [NATURALINNERJOIN](#naturalinnerjoin) · [NATURALLEFTOUTERJOIN](#naturalleftouterjoin) · [GENERATE](#generate) · [GENERATEALL](#generateall) · [GENERATESERIES](#generateseries) · [DATATABLE](#datatable) · [ROW](#row) · [TOPN](#topn) · [ADDMISSINGITEMS](#addmissingitems) · [FILTERS](#filters) · [SUBSTITUTEWITHINDEX](#substitutewithindex)

**Funciones de ventana** (8): [OFFSET](#offset) · [WINDOW](#window) · [INDEX](#index) · [RANK](#rank) · [ROWNUMBER](#rownumber) · [ORDERBY](#orderby) · [PARTITIONBY](#partitionby) · [MATCHBY](#matchby)

**Cálculos visuales** (10): [RUNNINGSUM](#runningsum) · [MOVINGAVERAGE](#movingaverage) · [PREVIOUS](#previous) · [NEXT](#next) · [FIRST](#first) · [LAST](#last) · [COLLAPSE](#collapse) · [COLLAPSEALL](#collapseall) · [EXPAND](#expand) · [LOOKUP](#lookup)

**Consultas DAX (DAX Studio y vista de consultas)** (6): [EVALUATE](#evaluate) · [DEFINE](#define) · [ORDER BY](#order-by) · [START AT](#start-at) · [INFO.VIEW.MEASURES](#infoviewmeasures) · [EVALUATEANDLOG](#evaluateandlog)

**Jerarquías padre-hijo** (5): [PATH](#path) · [PATHITEM](#pathitem) · [PATHITEMREVERSE](#pathitemreverse) · [PATHLENGTH](#pathlength) · [PATHCONTAINS](#pathcontains)


## Fundamentos y sintaxis

Las piezas del lenguaje que no son funciones en sí, pero sin las cuales ninguna fórmula funciona: medidas vs. columnas, variables, operadores, comentarios, BLANK y funciones definidas por el usuario.

### Medida vs. Columna calculada

`Fundamentos y sintaxis` · **Nivel:** Básico · **Devuelve:** Concepto · **Se usa en:** Medida, Columna calculada · **Sesión:** 1

**Qué es.** Las dos formas principales de escribir DAX en el modelo. Una medida se calcula en el momento en que se usa en un visual (contexto de filtro); una columna calculada se calcula fila por fila al actualizar el modelo y se guarda en la tabla (contexto de fila).

**Sintaxis**

```dax
-- Medida (vive en una tabla, pero no ocupa filas)
NombreMedida = <expresión que devuelve un escalar>

-- Columna calculada (se agrega a la tabla)
NombreColumna = <expresión evaluada en cada fila>
```

**Parámetros**

- **NombreMedida / NombreColumna**: nombre único dentro del modelo (medida) o de la tabla (columna).
- **expresión**: cualquier fórmula DAX válida.

**Cómo funciona.** La medida no tiene valor propio: su resultado depende de los filtros que vengan del visual, los segmentadores y las relaciones. La columna sí tiene un valor fijo por fila, ocupa memoria y puede usarse en ejes, segmentadores y relaciones. Regla práctica: si el resultado debe cambiar con los filtros, es medida; si es un atributo de la fila (categoría, rango, bandera), es columna.

**Cuándo no funciona**

- Una columna calculada **no responde a segmentadores**: se calcula una sola vez al actualizar.
- Una medida que referencia una columna "desnuda" (`Ventas[Monto]` sin agregación) da error: necesita SUM, MAX, SELECTEDVALUE, etc.
- Las columnas calculadas no se pueden crear sobre tablas en DirectQuery con todas las funciones.
- Abusar de columnas calculadas infla el tamaño del modelo.

**Ejemplo**

```dax
-- Columna calculada en Ventas
Margen Fila = Ventas[Monto] - Ventas[Costo]

-- Medida equivalente que sí responde a filtros
Margen Total = SUM(Ventas[Monto]) - SUM(Ventas[Costo])
```

**Resultado.** La columna guarda el margen de cada venta; la medida suma el margen de las ventas que estén visibles en cada celda del visual.

**Relacionadas:** [SUM](#sum) · [SUMX](#sumx) · [CALCULATE](#calculate)

[↑ volver al índice](#indice)

---

### VAR / RETURN

`Fundamentos y sintaxis` · **Nivel:** Básico · **Devuelve:** Escalar o Tabla · **Se usa en:** Medida, Columna calculada, Tabla calculada · **Sesión:** 2, 10

**Qué es.** Palabras clave para declarar variables dentro de una fórmula. Hacen el código más legible, evitan repetir cálculos y "congelan" un valor en el contexto donde se declaró.

**Sintaxis**

```dax
VAR <nombre1> = <expresión1>
VAR <nombre2> = <expresión2>
RETURN
    <expresión final que usa las variables>
```

**Parámetros**

- **nombre**: sin espacios ni caracteres especiales; no puede coincidir con una tabla del modelo.
- **expresión**: escalar o tabla.
- **RETURN**: obligatorio; marca la expresión que se devuelve.

**Cómo funciona.** Cada variable se evalúa una sola vez, en el contexto en que se define, y luego es una constante. Esto es clave: si una variable se declara antes de un CALCULATE, el CALCULATE no la modifica.

**Cuándo no funciona**

- Si se olvida `RETURN`, la fórmula da error de sintaxis.
- Si se espera que CALCULATE cambie el valor de una variable ya calculada: no lo hará (la variable es constante).
- Una variable declarada dentro de un iterador solo existe en esa iteración.

**Ejemplo**

```dax
Crecimiento % =
VAR Actual = [Ventas Totales]
VAR Anterior = CALCULATE([Ventas Totales], SAMEPERIODLASTYEAR(Calendario[Fecha]))
RETURN
    DIVIDE(Actual - Anterior, Anterior)
```

**Resultado.** Variación porcentual frente al mismo periodo del año anterior, calculando cada parte una sola vez.

**Relacionadas:** [CALCULATE](#calculate) · [DIVIDE](#divide) · [SAMEPERIODLASTYEAR](#sameperiodlastyear)

[↑ volver al índice](#indice)

---

### Operadores DAX

`Fundamentos y sintaxis` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 1, 2

**Qué es.** Símbolos para operar valores: aritméticos, de comparación, de texto y lógicos.

**Sintaxis**

```dax
Aritméticos:   +  -  *  /  ^
Comparación:   =  ==  <>  >  >=  <  <=
Texto:         &   (concatena)
Lógicos:       &&  (Y)   ||  (O)   NOT
Pertenencia:   IN { valor1, valor2 }
```

**Parámetros**

- `=` compara tratando BLANK como 0 o ""; `==` es comparación estricta (BLANK solo es igual a BLANK).
- `IN` compara contra un constructor de tabla `{ }`.

**Cómo funciona.** DAX convierte tipos implícitamente cuando puede (por ejemplo "5" + 1 = 6). El operador `/` devuelve error si el divisor es cero, por eso se prefiere DIVIDE en medidas.

**Cuándo no funciona**

- `/` entre cero genera infinito o error; usar DIVIDE.
- Las funciones AND() y OR() solo aceptan dos argumentos; para tres o más condiciones usar `&&` / `||`, que sí se encadenan.
- Comparar texto con número sin conversión puede dar resultados inesperados.

**Ejemplo**

```dax
Es Grande = IF(Ventas[Monto] >= 1000000 && Ventas[Cantidad] > 5, "Sí", "No")

Ventas Bogotá o Medellín =
CALCULATE([Ventas Totales], Clientes[Ciudad] IN {"Bogotá", "Medellín"})
```

**Resultado.** Una bandera por fila y una medida filtrada a dos ciudades.

**Relacionadas:** [AND](#and) · [OR](#or) · [NOT](#not) · [DIVIDE](#divide) · `IN`

[↑ volver al índice](#indice)

---

### Comentarios

`Fundamentos y sintaxis` · **Nivel:** Básico · **Devuelve:** Concepto · **Se usa en:** Medida, Columna calculada, Tabla calculada · **Sesión:** 2

**Qué es.** Texto dentro de la fórmula que DAX ignora; sirve para documentar el porqué de un cálculo.

**Sintaxis**

```dax
-- comentario de una línea
// también de una línea
/* comentario
   de varias líneas */
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Todo lo que siga a `--` o `//` hasta el final de la línea, o lo que esté entre `/* */`, no se evalúa.

**Cuándo no funciona**

- Un `/*` sin cerrar comenta el resto de la fórmula y produce error.

**Ejemplo**

```dax
Ticket Promedio =
-- Se divide por número de facturas, no de filas
DIVIDE([Ventas Totales], DISTINCTCOUNT(Ventas[IdVenta]))
```

**Resultado.** La fórmula funciona igual; el comentario queda como documentación.

**Relacionadas:** [VAR / RETURN](#var--return)

[↑ volver al índice](#indice)

---

### BLANK

`Fundamentos y sintaxis` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 2, 3

**Qué es.** Devuelve un valor vacío (equivalente a NULL en SQL). Es la forma correcta de "no mostrar nada".

**Sintaxis**

```dax
BLANK()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Los visuales ocultan filas cuyas medidas son BLANK, por eso devolver BLANK en vez de 0 limpia tablas y gráficos. En operaciones aritméticas BLANK se trata como 0 (BLANK + 5 = 5), pero BLANK * 5 = BLANK.

**Cuándo no funciona**

- Si se quiere que aparezca un 0 en la tabla, BLANK hará que la fila desaparezca.
- `= BLANK()` y `ISBLANK()` no son lo mismo: `0 = BLANK()` es VERDADERO, `ISBLANK(0)` es FALSO.

**Ejemplo**

```dax
Ventas Solo Si Hay Meta =
IF(ISBLANK([Meta]), BLANK(), [Ventas Totales])
```

**Resultado.** Las filas sin meta quedan vacías y el visual las oculta.

**Relacionadas:** [ISBLANK](#isblank) · [COALESCE](#coalesce) · [IF](#if)

[↑ volver al índice](#indice)

---

### Constructor de tabla { }

`Fundamentos y sintaxis` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 8

**Qué es.** Forma abreviada de escribir una tabla a mano dentro de una fórmula, con llaves.

**Sintaxis**

```dax
{ valor1, valor2, ... }                      -- una columna llamada [Value]
{ (v1, v2), (v3, v4) }                       -- varias columnas [Value1], [Value2]
```

**Parámetros**

- **valor**: escalares constantes o expresiones.
- Las tuplas `( )` crean filas de varias columnas.

**Cómo funciona.** Crea una tabla en memoria. La primera columna se llama Value (o Value1, Value2...). Se usa mucho con IN, con TREATAS y para tablas de parámetros pequeñas.

**Cuándo no funciona**

- No se pueden nombrar las columnas: si se necesita, usar DATATABLE o SELECTCOLUMNS.
- Todas las filas deben tener el mismo número de columnas.

**Ejemplo**

```dax
Escenarios = { ("Pesimista", 0.9), ("Base", 1), ("Optimista", 1.15) }
```

**Resultado.** Tabla de 3 filas con columnas Value1 (nombre) y Value2 (factor).

**Relacionadas:** [DATATABLE](#datatable) · `IN` · [TREATAS](#treatas) · [SELECTCOLUMNS](#selectcolumns)

[↑ volver al índice](#indice)

---

### FUNCTION (funciones definidas por el usuario)

`Fundamentos y sintaxis` · **Nivel:** Avanzado · **Devuelve:** Escalar o Tabla · **Se usa en:** Medida, Columna calculada, Tabla calculada · **Sesión:** 10

**Qué es.** Permite crear funciones DAX propias, con parámetros, para reutilizar lógica en todo el modelo. Están disponibles de forma general en Power BI desde la versión de junio de 2026.

**Sintaxis**

```dax
DEFINE
    /// Descripción opcional
    FUNCTION NombreFuncion = ( parametro1 : TIPO, parametro2 : TIPO ) => <expresión>
```

**Parámetros**

- **NombreFuncion**: se recomienda PascalCase para distinguirlas de las nativas (que van en MAYÚSCULAS).
- **parámetro : TIPO**: tipo opcional (por ejemplo `NUMERIC`, `STRING`, `TABLE`, `ANYREF`).
- **expresión**: cuerpo de la función.

**Cómo funciona.** Se crea desde la vista de consultas DAX (DAX query view), la vista TMDL o Tabular Editor, y queda en el Explorador de modelos bajo el nodo Funciones. Luego se llama como cualquier función: `NombreFuncion(arg1, arg2)`.

**Cuándo no funciona**

- Requiere nivel de compatibilidad del modelo 1702 o superior; en archivos viejos puede pedir actualizar.
- No se crean desde la barra de fórmulas de medidas: hay que usar la vista de consultas DAX o TMDL.
- El nombre no puede tener espacios.

**Ejemplo**

```dax
DEFINE
    FUNCTION AplicarIVA = ( valor : NUMERIC ) => valor * 1.19
EVALUATE
    { AplicarIVA(100000) }
```

**Resultado.** Devuelve 119000; después de "Actualizar modelo", AplicarIVA([Ventas Totales]) sirve en cualquier medida.

**Relacionadas:** [VAR / RETURN](#var--return) · [EVALUATE](#evaluate) · [DEFINE](#define)

[↑ volver al índice](#indice)

---


## Agregación

Resumen una columna completa en un solo número (suma, promedio, conteo, mínimo, máximo). Trabajan sobre las filas visibles en el contexto de filtro actual.

### SUM

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2

**Qué es.** Suma todos los números de una columna.

**Sintaxis**

```dax
SUM(<columna>)
```

**Parámetros**

- **columna**: columna numérica de una tabla.

**Cómo funciona.** Toma las filas visibles después de aplicar los filtros del visual y suma la columna. Es un atajo de SUMX(Tabla, Tabla[Columna]).

**Cuándo no funciona**

- Solo acepta una columna, no una expresión: `SUM(Ventas[Cantidad] * Ventas[Precio])` da error → usar SUMX.
- Columnas de texto: error de tipo. Revisar el tipo de dato en Power Query.
- Ignora celdas vacías; si toda la columna está vacía devuelve BLANK, no 0.

**Ejemplo**

```dax
Ventas Totales = SUM(Ventas[Monto])
```

**Resultado.** Total vendido, que se divide automáticamente por categoría, mes, ciudad, etc. según el visual.

**Relacionadas:** [SUMX](#sumx) · [CALCULATE](#calculate) · [AVERAGE](#average)

[↑ volver al índice](#indice)

---

### AVERAGE

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2, 7

**Qué es.** Promedio aritmético de una columna numérica.

**Sintaxis**

```dax
AVERAGE(<columna>)
```

**Parámetros**

- **columna**: columna numérica.

**Cómo funciona.** Suma los valores no vacíos y divide por cuántos no vacíos hay. Los ceros sí cuentan; los BLANK no.

**Cuándo no funciona**

- No es el promedio "por cliente" o "por mes": promedia filas. Para promedio por grupo usar AVERAGEX sobre VALUES(...).
- No acepta expresiones (usar AVERAGEX).

**Ejemplo**

```dax
Precio Promedio = AVERAGE(Ventas[PrecioUnitario])
```

**Resultado.** Precio unitario promedio de las líneas de venta visibles.

**Relacionadas:** [AVERAGEX](#averagex) · [AVERAGEA](#averagea) · [MEDIAN](#median)

[↑ volver al índice](#indice)

---

### AVERAGEA

`Agregación` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Promedio que también considera valores no numéricos (texto cuenta como 0, VERDADERO como 1).

**Sintaxis**

```dax
AVERAGEA(<columna>)
```

**Parámetros**

- **columna**: columna de cualquier tipo.

**Cómo funciona.** Convierte lógicos a 1/0 y texto a 0 antes de promediar; BLANK se ignora.

**Cuándo no funciona**

- En columnas numéricas da lo mismo que AVERAGE; solo tiene sentido en columnas mixtas o lógicas.

**Ejemplo**

```dax
% Pedidos Con Descuento = AVERAGEA(Ventas[TieneDescuento])
```

**Resultado.** Si la columna es VERDADERO/FALSO, devuelve la proporción de pedidos con descuento.

**Relacionadas:** [AVERAGE](#average) · [COUNTA](#counta)

[↑ volver al índice](#indice)

---

### MIN

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 1, 2, 7

**Qué es.** Valor más pequeño de una columna, o el menor entre dos valores.

**Sintaxis**

```dax
MIN(<columna>)
MIN(<valor1>, <valor2>)
```

**Parámetros**

- **columna**: numérica, fecha o texto.
- **valor1, valor2**: dos expresiones escalares.

**Cómo funciona.** Devuelve el mínimo de las filas visibles. Con dos argumentos actúa como un "el menor de".

**Cuándo no funciona**

- No acepta expresiones fila a fila (usar MINX).
- Con dos argumentos solo admite exactamente dos valores.

**Ejemplo**

```dax
Primera Venta = MIN(Ventas[Fecha])
```

**Resultado.** Fecha de la primera venta en el contexto (por cliente, por producto...).

**Relacionadas:** [MAX](#max) · [MINX](#minx) · [FIRSTDATE](#firstdate)

[↑ volver al índice](#indice)

---

### MAX

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 1, 2, 7

**Qué es.** Valor más grande de una columna, o el mayor entre dos valores.

**Sintaxis**

```dax
MAX(<columna>)
MAX(<valor1>, <valor2>)
```

**Parámetros**

- **columna**: numérica, fecha o texto.
- **valor1, valor2**: dos expresiones escalares.

**Cómo funciona.** Devuelve el máximo de las filas visibles. Muy usada para obtener "la última fecha del contexto".

**Cuándo no funciona**

- No acepta expresiones fila a fila (usar MAXX).

**Ejemplo**

```dax
Ventas Acumuladas =
VAR UltimaFecha = MAX(Calendario[Fecha])
RETURN
    CALCULATE([Ventas Totales], Calendario[Fecha] <= UltimaFecha, ALL(Calendario))
```

**Resultado.** Acumulado histórico hasta la fecha de cada celda.

**Relacionadas:** [MIN](#min) · [MAXX](#maxx) · [LASTDATE](#lastdate)

[↑ volver al índice](#indice)

---

### COUNT

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2

**Qué es.** Cuenta las celdas no vacías de una columna (números, fechas o texto).

**Sintaxis**

```dax
COUNT(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo excepto lógico (para lógicos usar COUNTA).

**Cómo funciona.** Recorre las filas visibles y cuenta las que tienen valor. No cuenta BLANK.

**Cuándo no funciona**

- Cuenta repetidos: si un cliente compró 3 veces, cuenta 3. Para únicos usar DISTINCTCOUNT.
- Si quiere contar filas de la tabla, COUNTROWS es más claro y más rápido.

**Ejemplo**

```dax
Líneas Con Descuento = COUNT(Ventas[Descuento])
```

**Resultado.** Número de líneas que tienen algún valor en Descuento.

**Relacionadas:** [COUNTA](#counta) · [COUNTROWS](#countrows) · [DISTINCTCOUNT](#distinctcount)

[↑ volver al índice](#indice)

---

### COUNTA

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1

**Qué es.** Cuenta celdas no vacías de cualquier tipo, incluidos VERDADERO/FALSO.

**Sintaxis**

```dax
COUNTA(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Igual que COUNT pero también acepta columnas lógicas.

**Cuándo no funciona**

- Una cadena vacía "" sí cuenta (no es BLANK).

**Ejemplo**

```dax
Clientes Con Correo = COUNTA(Clientes[Correo])
```

**Resultado.** Clientes que tienen correo registrado.

**Relacionadas:** [COUNT](#count) · [COUNTBLANK](#countblank)

[↑ volver al índice](#indice)

---

### COUNTROWS

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2, 8, 10

**Qué es.** Cuenta las filas de una tabla (física o virtual).

**Sintaxis**

```dax
COUNTROWS([<tabla>])
```

**Parámetros**

- **tabla**: tabla del modelo o expresión de tabla (FILTER, VALUES...). Si se omite, usa la tabla de inicio de la medida.

**Cómo funciona.** Cuenta las filas visibles en el contexto. Al aceptar tablas virtuales, combina muy bien con FILTER y VALUES para contar cosas que cumplen condiciones.

**Cuándo no funciona**

- Si la tabla está vacía devuelve BLANK, no 0 (usar `+ 0` o COALESCE si se necesita el cero).

**Ejemplo**

```dax
Número de Ventas = COUNTROWS(Ventas)
Ventas Grandes = COUNTROWS(FILTER(Ventas, Ventas[Monto] > 1000000))
```

**Resultado.** Cantidad de transacciones, y cuántas superan el millón.

**Relacionadas:** [COUNT](#count) · [FILTER](#filter) · [VALUES](#values)

[↑ volver al índice](#indice)

---

### COUNTBLANK

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1

**Qué es.** Cuenta cuántas celdas vacías tiene una columna.

**Sintaxis**

```dax
COUNTBLANK(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Útil para auditar calidad de datos: cuántos registros llegaron sin un campo.

**Cuándo no funciona**

- Un 0 o una cadena "" no cuentan como vacío.

**Ejemplo**

```dax
Ventas Sin Cliente = COUNTBLANK(Ventas[IdCliente])
```

**Resultado.** Número de ventas a las que les falta el cliente.

**Relacionadas:** [COUNTA](#counta) · [ISBLANK](#isblank)

[↑ volver al índice](#indice)

---

### DISTINCTCOUNT

`Agregación` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 1, 2, 10

**Qué es.** Cuenta los valores distintos de una columna.

**Sintaxis**

```dax
DISTINCTCOUNT(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Cuenta valores únicos visibles. Si hay vacíos, el BLANK cuenta como un valor más.

**Cuándo no funciona**

- Incluye el BLANK como valor distinto; para excluirlo usar DISTINCTCOUNTNOBLANK.
- En tablas muy grandes puede ser lento; ver APPROXIMATEDISTINCTCOUNT en DirectQuery.

**Ejemplo**

```dax
Clientes Activos = DISTINCTCOUNT(Ventas[IdCliente])
```

**Resultado.** Clientes únicos que compraron en el periodo filtrado.

**Relacionadas:** [DISTINCTCOUNTNOBLANK](#distinctcountnoblank) · [COUNTROWS](#countrows) · [VALUES](#values)

[↑ volver al índice](#indice)

---

### DISTINCTCOUNTNOBLANK

`Agregación` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Cuenta valores distintos sin contar el vacío.

**Sintaxis**

```dax
DISTINCTCOUNTNOBLANK(<columna>)
```

**Parámetros**

- **columna**: cualquier tipo.

**Cómo funciona.** Igual a DISTINCTCOUNT pero excluye BLANK del conteo.

**Cuándo no funciona**

- Si la columna nunca tiene vacíos, da lo mismo que DISTINCTCOUNT.

**Ejemplo**

```dax
Vendedores Asignados = DISTINCTCOUNTNOBLANK(Ventas[IdVendedor])
```

**Resultado.** Vendedores únicos, sin contar las ventas sin vendedor.

**Relacionadas:** [DISTINCTCOUNT](#distinctcount)

[↑ volver al índice](#indice)

---

### PRODUCT

`Agregación` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Multiplica todos los números de una columna.

**Sintaxis**

```dax
PRODUCT(<columna>)
```

**Parámetros**

- **columna**: numérica.

**Cómo funciona.** Útil para encadenar factores de crecimiento (1 + tasa) y obtener un crecimiento compuesto.

**Cuándo no funciona**

- Si hay tasas en formato 5 en vez de 0.05 el resultado explota.
- Los BLANK se ignoran.

**Ejemplo**

```dax
Factor Inflación Acumulado = PRODUCT(Inflacion[Factor])   -- Factor = 1 + tasa mensual
```

**Resultado.** Por ejemplo 1.093 = 9.3 % de inflación acumulada en el periodo.

**Relacionadas:** [PRODUCTX](#productx) · [GEOMEAN](#geomean)

[↑ volver al índice](#indice)

---

### APPROXIMATEDISTINCTCOUNT

`Agregación` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Conteo de distintos aproximado, mucho más rápido en orígenes DirectQuery grandes.

**Sintaxis**

```dax
APPROXIMATEDISTINCTCOUNT(<columna>)
```

**Parámetros**

- **columna**: columna del origen en DirectQuery.

**Cómo funciona.** Delega en la base de datos un algoritmo aproximado (tipo HyperLogLog); el error suele ser menor a 2 %.

**Cuándo no funciona**

- Solo funciona con orígenes que lo soportan (Azure SQL, Synapse, Databricks...). En modo Importación da lo mismo que DISTINCTCOUNT o no está disponible.

**Ejemplo**

```dax
Usuarios Aprox = APPROXIMATEDISTINCTCOUNT(Eventos[IdUsuario])
```

**Resultado.** Número aproximado de usuarios únicos en millones de eventos.

**Relacionadas:** [DISTINCTCOUNT](#distinctcount)

[↑ volver al índice](#indice)

---


## Filtro y contexto

Las funciones que controlan qué filas "ve" una medida. CALCULATE es el centro: todas las demás sirven para agregar, quitar o leer filtros.

### CALCULATE

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 2, 3, 4, 5

**Qué es.** Evalúa una expresión en un contexto de filtro modificado. Es la función más importante de DAX.

**Sintaxis**

```dax
CALCULATE(<expresión> [, <filtro1> [, <filtro2> [, ...]]])
```

**Parámetros**

- **expresión**: medida o agregación a evaluar.
- **filtro**: condición booleana sobre una columna (`Productos[Categoria] = "Bicicletas"`), una tabla (FILTER, ALL, VALUES...) o un modificador (REMOVEFILTERS, USERELATIONSHIP, KEEPFILTERS, CROSSFILTER).

**Cómo funciona.** 1) Toma el contexto de filtro actual del visual. 2) Si se usa en contexto de fila (columna calculada o iterador), convierte esa fila en filtro (transición de contexto). 3) Aplica cada argumento de filtro: un filtro sobre una columna reemplaza el filtro existente sobre esa misma columna. Varios filtros se combinan con Y. 4) Evalúa la expresión en ese nuevo contexto.

**Cuándo no funciona**

- Una condición booleana simple solo puede usar columnas de una tabla y no admite medidas: `CALCULATE([Ventas Totales], [Margen %] > 0.3)` da error. Usar `FILTER(VALUES(Productos[Producto]), [Margen %] > 0.3)`.
- Si el filtro reemplaza al del segmentador y se esperaba que se sumara, usar KEEPFILTERS.
- Si la expresión es una variable calculada antes, CALCULATE no la cambia (las variables son constantes).
- Condiciones con OR sobre columnas de tablas distintas requieren FILTER sobre una tabla que contenga ambas.

**Ejemplo**

```dax
Ventas Bicicletas =
CALCULATE([Ventas Totales], Productos[Categoria] = "Bicicletas")

% Sobre Total =
DIVIDE([Ventas Totales], CALCULATE([Ventas Totales], ALL(Productos)))
```

**Resultado.** La primera siempre muestra ventas de bicicletas aunque el visual filtre otra categoría; la segunda da la participación de cada producto.

**Relacionadas:** [FILTER](#filter) · [ALL](#all) · [KEEPFILTERS](#keepfilters) · [REMOVEFILTERS](#removefilters) · [CALCULATETABLE](#calculatetable)

[↑ volver al índice](#indice)

---

### CALCULATETABLE

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 3, 8

**Qué es.** Igual que CALCULATE pero devuelve una tabla filtrada en lugar de un número.

**Sintaxis**

```dax
CALCULATETABLE(<tabla> [, <filtro1> [, ...]])
```

**Parámetros**

- **tabla**: expresión de tabla.
- **filtro**: los mismos tipos de filtro que en CALCULATE.

**Cómo funciona.** Modifica el contexto de filtro y devuelve las filas de la tabla que quedan visibles.

**Cuándo no funciona**

- No se puede poner directamente en una medida (una medida debe devolver un escalar): envolver en COUNTROWS, SUMX, etc.

**Ejemplo**

```dax
Clientes 2025 =
CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2025)
```

**Resultado.** Tabla con los clientes que compraron en 2025 (útil dentro de otras funciones).

**Relacionadas:** [CALCULATE](#calculate) · [FILTER](#filter)

[↑ volver al índice](#indice)

---

### FILTER

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 2, 3, 8, 10

**Qué es.** Devuelve las filas de una tabla que cumplen una condición. Es un iterador.

**Sintaxis**

```dax
FILTER(<tabla>, <condición>)
```

**Parámetros**

- **tabla**: tabla o expresión de tabla a recorrer.
- **condición**: expresión booleana evaluada fila por fila (puede usar medidas).

**Cómo funciona.** Recorre la tabla fila a fila (contexto de fila) y conserva las que dan VERDADERO. Se usa como argumento de CALCULATE, COUNTROWS, SUMX o para crear tablas calculadas.

**Cuándo no funciona**

- FILTER sobre una tabla grande completa (`FILTER(Ventas, ...)`) es lento; preferir filtrar columnas: `FILTER(ALL(Ventas[Monto]), ...)` o un filtro booleano en CALCULATE.
- Dentro de CALCULATE, `FILTER(Ventas, ...)` respeta los filtros existentes; `FILTER(ALL(Ventas), ...)` los ignora: confundirlos cambia el resultado.

**Ejemplo**

```dax
Clientes Top =
COUNTROWS(
    FILTER(VALUES(Clientes[IdCliente]), [Ventas Totales] > 5000000)
)
```

**Resultado.** Cuántos clientes superan 5 millones en ventas en el contexto actual.

**Relacionadas:** [CALCULATE](#calculate) · [ALL](#all) · [VALUES](#values) · [COUNTROWS](#countrows)

[↑ volver al índice](#indice)

---

### ALL

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 2, 3

**Qué es.** Quita los filtros de una tabla o de columnas específicas. También devuelve todas sus filas o valores.

**Sintaxis**

```dax
ALL([<tabla> | <columna1> [, <columna2> [, ...]]])
```

**Parámetros**

- **tabla**: quita todos los filtros de esa tabla.
- **columna**: quita filtros solo de esas columnas (todas de la misma tabla).
- Sin argumentos (`ALL()`): solo dentro de CALCULATE, quita todos los filtros del modelo.

**Cómo funciona.** Usada dentro de CALCULATE actúa como modificador que elimina filtros (para porcentajes del total). Usada como tabla devuelve todas las filas, ignorando filtros (para rankings y denominadores).

**Cuándo no funciona**

- Quita también los filtros de los segmentadores; si se quiere respetarlos usar ALLSELECTED.
- No acepta columnas de tablas distintas en la misma llamada.

**Ejemplo**

```dax
% Participación Categoría =
DIVIDE(
    [Ventas Totales],
    CALCULATE([Ventas Totales], ALL(Productos[Categoria]))
)
```

**Resultado.** Porcentaje de cada categoría sobre el total de todas las categorías.

**Relacionadas:** [ALLSELECTED](#allselected) · [ALLEXCEPT](#allexcept) · [REMOVEFILTERS](#removefilters) · [CALCULATE](#calculate)

[↑ volver al índice](#indice)

---

### ALLEXCEPT

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Quita todos los filtros de una tabla excepto los de las columnas indicadas.

**Sintaxis**

```dax
ALLEXCEPT(<tabla>, <columna1> [, <columna2> [, ...]])
```

**Parámetros**

- **tabla**: tabla cuyos filtros se quitan.
- **columna**: columnas cuyos filtros se conservan.

**Cómo funciona.** Útil para "total del grupo": conserva por ejemplo el filtro de Categoría y quita el de Producto.

**Cuándo no funciona**

- ALLEXCEPT solo conserva filtros que ya existen: en una tabla que muestra solo Producto (sin la columna Categoría), no "deduce" la categoría y devuelve el total general. Más predecible - `CALCULATE([Ventas Totales], REMOVEFILTERS(Productos), VALUES(Productos[Categoria]))`.

**Ejemplo**

```dax
% Dentro de Categoría =
DIVIDE(
    [Ventas Totales],
    CALCULATE([Ventas Totales], ALLEXCEPT(Productos, Productos[Categoria]))
)
```

**Resultado.** Participación de cada producto dentro de su propia categoría.

**Relacionadas:** [ALL](#all) · [REMOVEFILTERS](#removefilters) · [VALUES](#values)

[↑ volver al índice](#indice)

---

### ALLSELECTED

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Quita los filtros del propio visual, pero respeta los que vienen de fuera (segmentadores, filtros de página).

**Sintaxis**

```dax
ALLSELECTED([<tabla> | <columna> [, ...]])
```

**Parámetros**

- **tabla / columna**: dónde restaurar la "selección visible".

**Cómo funciona.** Permite porcentajes que suman 100 % sobre lo que el usuario seleccionó, no sobre el universo completo.

**Cuándo no funciona**

- Su comportamiento depende del visual; dentro de iteradores complejos puede dar resultados difíciles de explicar.
- No se recomienda en columnas calculadas.

**Ejemplo**

```dax
% Sobre Selección =
DIVIDE([Ventas Totales], CALCULATE([Ventas Totales], ALLSELECTED(Productos)))
```

**Resultado.** Si el segmentador deja 3 categorías, sus porcentajes suman 100 %.

**Relacionadas:** [ALL](#all) · [CALCULATE](#calculate)

[↑ volver al índice](#indice)

---

### REMOVEFILTERS

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Modificador · **Se usa en:** Medida · **Sesión:** 2, 3

**Qué es.** Quita filtros dentro de CALCULATE. Es la forma explícita y legible de ALL como modificador.

**Sintaxis**

```dax
REMOVEFILTERS([<tabla> | <columna> [, ...]])
```

**Parámetros**

- **tabla / columna**: de dónde quitar filtros. Sin argumentos quita todos.

**Cómo funciona.** Hace lo mismo que ALL dentro de CALCULATE, pero no se puede usar como tabla.

**Cuándo no funciona**

- Solo funciona como argumento de CALCULATE/CALCULATETABLE; `COUNTROWS(REMOVEFILTERS(...))` da error.

**Ejemplo**

```dax
Ventas Totales Empresa = CALCULATE([Ventas Totales], REMOVEFILTERS())
```

**Resultado.** Mismo número en todas las celdas: el total general.

**Relacionadas:** [ALL](#all) · [CALCULATE](#calculate) · [KEEPFILTERS](#keepfilters)

[↑ volver al índice](#indice)

---

### KEEPFILTERS

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Modificador · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Hace que un filtro de CALCULATE se sume (intersección) al filtro existente en lugar de reemplazarlo.

**Sintaxis**

```dax
CALCULATE(<expresión>, KEEPFILTERS(<filtro>))
```

**Parámetros**

- **filtro**: condición o tabla de filtro.

**Cómo funciona.** Sin KEEPFILTERS, `Productos[Color] = "Rojo"` sobrescribe el filtro de color del visual. Con KEEPFILTERS, solo muestra valor cuando el visual también incluye rojo.

**Cuándo no funciona**

- Fuera de CALCULATE o de iteradores no tiene efecto.

**Ejemplo**

```dax
Ventas Rojo (respeta visual) =
CALCULATE([Ventas Totales], KEEPFILTERS(Productos[Color] = "Rojo"))
```

**Resultado.** En la fila "Azul" de una tabla por color aparece vacío; en "Rojo" aparece el valor.

**Relacionadas:** [CALCULATE](#calculate) · [REMOVEFILTERS](#removefilters)

[↑ volver al índice](#indice)

---

### VALUES

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 2, 3, 8

**Qué es.** Devuelve los valores distintos visibles de una columna (o las filas visibles de una tabla).

**Sintaxis**

```dax
VALUES(<columna> | <tabla>)
```

**Parámetros**

- **columna / tabla**: de dónde obtener valores únicos.

**Cómo funciona.** Respeta el contexto de filtro. Incluye una fila en blanco si hay filas "huérfanas" (ventas cuyo producto no existe en la dimensión). Si devuelve una sola fila, puede usarse como escalar.

**Cuándo no funciona**

- Si hay más de un valor y se usa como escalar, da el error "se proporcionó una tabla de varios valores donde se esperaba un único valor": usar SELECTEDVALUE o HASONEVALUE.

**Ejemplo**

```dax
Ticket Promedio por Cliente =
AVERAGEX(VALUES(Clientes[IdCliente]), [Ventas Totales])
```

**Resultado.** Promedio de ventas por cliente (no por transacción).

**Relacionadas:** [DISTINCT](#distinct) · [SELECTEDVALUE](#selectedvalue) · [HASONEVALUE](#hasonevalue)

[↑ volver al índice](#indice)

---

### DISTINCT

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 2, 8

**Qué es.** Devuelve los valores únicos de una columna o tabla, sin agregar la fila en blanco de integridad referencial.

**Sintaxis**

```dax
DISTINCT(<columna> | <tabla>)
```

**Parámetros**

- **columna / tabla**: origen. Acepta también expresiones de tabla.

**Cómo funciona.** Similar a VALUES; la diferencia es que no añade la fila vacía que DAX crea cuando hay relaciones rotas.

**Cuándo no funciona**

- Si se espera ver las ventas "sin producto" agrupadas en blanco, DISTINCT no las mostrará.

**Ejemplo**

```dax
Ciudades = DISTINCT(Clientes[Ciudad])
```

**Resultado.** Tabla calculada con una fila por ciudad.

**Relacionadas:** [VALUES](#values) · [SUMMARIZE](#summarize)

[↑ volver al índice](#indice)

---

### SELECTEDVALUE

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 2, 3, 6

**Qué es.** Devuelve el valor de una columna cuando hay exactamente uno seleccionado; si no, un valor alterno.

**Sintaxis**

```dax
SELECTEDVALUE(<columna> [, <resultado_alterno>])
```

**Parámetros**

- **columna**: columna a leer.
- **resultado_alterno**: qué devolver si hay 0 o varios valores (por defecto BLANK).

**Cómo funciona.** Atajo de `IF(HASONEVALUE(col), VALUES(col), alterno)`. Ideal para leer segmentadores y tablas de parámetros.

**Cuándo no funciona**

- En los totales casi siempre hay varios valores, así que devuelve el alterno.

**Ejemplo**

```dax
Título Dinámico =
"Ventas de " & SELECTEDVALUE(Productos[Categoria], "todas las categorías")
```

**Resultado.** El título cambia según la categoría elegida en el segmentador.

**Relacionadas:** [HASONEVALUE](#hasonevalue) · [VALUES](#values) · [ISFILTERED](#isfiltered)

[↑ volver al índice](#indice)

---

### HASONEVALUE

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Booleano · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** VERDADERO si la columna tiene exactamente un valor visible en el contexto.

**Sintaxis**

```dax
HASONEVALUE(<columna>)
```

**Parámetros**

- **columna**: columna a evaluar.

**Cómo funciona.** Se usa para detectar filas de detalle vs. filas de total y cambiar el cálculo.

**Cuándo no funciona**

- No distingue si el valor único viene de un filtro explícito o de que solo exista un valor (para eso ISFILTERED).

**Ejemplo**

```dax
Precio Mostrado =
IF(HASONEVALUE(Productos[Producto]), MAX(Productos[Precio]), BLANK())
```

**Resultado.** Muestra el precio en cada producto y deja vacío el total.

**Relacionadas:** [SELECTEDVALUE](#selectedvalue) · [ISINSCOPE](#isinscope) · [ISFILTERED](#isfiltered)

[↑ volver al índice](#indice)

---

### HASONEFILTER

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Booleano · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** VERDADERO si la columna tiene exactamente un valor filtrado directamente.

**Sintaxis**

```dax
HASONEFILTER(<columna>)
```

**Parámetros**

- **columna**: columna a evaluar.

**Cómo funciona.** A diferencia de HASONEVALUE, solo mira filtros directos, no filtros que llegan por relaciones.

**Cuándo no funciona**

- Si el valor único resulta de un filtro cruzado (otra tabla), devuelve FALSO.

**Ejemplo**

```dax
Elegiste Un Año = HASONEFILTER(Calendario[Año])
```

**Resultado.** VERDADERO solo cuando el usuario seleccionó un año en el segmentador.

**Relacionadas:** [HASONEVALUE](#hasonevalue) · [ISFILTERED](#isfiltered)

[↑ volver al índice](#indice)

---

### ISFILTERED

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Booleano · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** VERDADERO si una columna o tabla tiene un filtro directo.

**Sintaxis**

```dax
ISFILTERED(<columna> | <tabla>)
```

**Parámetros**

- **columna / tabla**: objeto a evaluar.

**Cómo funciona.** Detecta si el usuario o el visual filtran explícitamente ese campo.

**Cuándo no funciona**

- No detecta filtros que llegan por relaciones (para eso ISCROSSFILTERED).

**Ejemplo**

```dax
Mensaje = IF(ISFILTERED(Clientes[Ciudad]), "Vista por ciudad", "Vista nacional")
```

**Resultado.** Texto que cambia si hay filtro de ciudad.

**Relacionadas:** [ISCROSSFILTERED](#iscrossfiltered) · [HASONEFILTER](#hasonefilter) · [ISINSCOPE](#isinscope)

[↑ volver al índice](#indice)

---

### ISCROSSFILTERED

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Booleano · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** VERDADERO si una columna o tabla está filtrada directa o indirectamente (por relación).

**Sintaxis**

```dax
ISCROSSFILTERED(<columna> | <tabla>)
```

**Parámetros**

- **columna / tabla**: objeto a evaluar.

**Cómo funciona.** Mira si algún filtro del modelo afecta esa tabla, aunque venga de otra.

**Cuándo no funciona**

- Con relaciones de dirección simple, un filtro en la tabla de hechos no filtra la dimensión, así que puede dar FALSO.

**Ejemplo**

```dax
Productos Filtrados = ISCROSSFILTERED(Productos)
```

**Resultado.** VERDADERO si hay filtros sobre Productos o sobre tablas que la filtran.

**Relacionadas:** [ISFILTERED](#isfiltered)

[↑ volver al índice](#indice)

---

### EARLIER

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 3

**Qué es.** Devuelve el valor de una columna en un contexto de fila "exterior" (anterior). Hoy se reemplaza casi siempre con VAR.

**Sintaxis**

```dax
EARLIER(<columna> [, <número>])
```

**Parámetros**

- **columna**: columna del contexto de fila externo.
- **número**: cuántos niveles hacia afuera (por defecto 1).

**Cómo funciona.** En columnas calculadas con FILTER anidado, permite comparar la fila interna con la fila actual externa.

**Cuándo no funciona**

- Si no hay un contexto de fila externo, da error.
- Es difícil de leer; preferir una variable con el valor de la fila actual.

**Ejemplo**

```dax
Ranking Producto (columna) =
COUNTROWS(FILTER(Productos, Productos[Precio] > EARLIER(Productos[Precio]))) + 1

-- Versión moderna con VAR
Ranking Producto 2 =
VAR PrecioActual = Productos[Precio]
RETURN COUNTROWS(FILTER(Productos, Productos[Precio] > PrecioActual)) + 1
```

**Resultado.** Posición de cada producto por precio.

**Relacionadas:** [VAR / RETURN](#var--return) · [RANKX](#rankx) · [EARLIEST](#earliest)

[↑ volver al índice](#indice)

---

### EARLIEST

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Igual que EARLIER, pero toma el contexto de fila más externo.

**Sintaxis**

```dax
EARLIEST(<columna>)
```

**Parámetros**

- **columna**: columna del contexto más externo.

**Cómo funciona.** Útil solo con muchos niveles de iteración anidada.

**Cuándo no funciona**

- Mismas limitaciones que EARLIER; casi siempre conviene VAR.

**Ejemplo**

```dax
Valor Exterior = EARLIEST(Productos[Precio])
```

**Resultado.** El precio de la fila de la iteración más externa.

**Relacionadas:** [EARLIER](#earlier) · [VAR / RETURN](#var--return)

[↑ volver al índice](#indice)

---

### LOOKUPVALUE

`Filtro y contexto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Columna calculada, Medida · **Sesión:** 3, 8

**Qué es.** Busca un valor en otra tabla según una o varias condiciones, como un BUSCARV, sin necesitar relación.

**Sintaxis**

```dax
LOOKUPVALUE(<columna_resultado>, <columna_búsqueda1>, <valor1> [, <columna_búsqueda2>, <valor2>, ...] [, <alterno>])
```

**Parámetros**

- **columna_resultado**: lo que se quiere traer.
- **columna_búsqueda / valor**: pares de condición.
- **alterno**: valor si no se encuentra.

**Cómo funciona.** Devuelve el valor de la única fila que cumple todas las condiciones.

**Cuándo no funciona**

- Si hay varias filas con valores distintos que cumplen, da error "se proporcionó una tabla de varios valores".
- Si existe relación, RELATED es más rápido y claro.

**Ejemplo**

```dax
Tasa Cambio = LOOKUPVALUE(TRM[Valor], TRM[Fecha], Ventas[Fecha])
```

**Resultado.** Trae la TRM del día de cada venta sin relacionar las tablas.

**Relacionadas:** [RELATED](#related) · [TREATAS](#treatas)

[↑ volver al índice](#indice)

---

### ALLNOBLANKROW

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Como ALL, pero sin la fila en blanco que DAX agrega por relaciones rotas.

**Sintaxis**

```dax
ALLNOBLANKROW(<tabla> | <columna> [, ...])
```

**Parámetros**

- **tabla / columna**: origen.

**Cómo funciona.** Devuelve todas las filas reales de la tabla, ignorando filtros.

**Cuándo no funciona**

- Si hay ventas huérfanas, el total con ALLNOBLANKROW puede no coincidir con el total general.

**Ejemplo**

```dax
Productos Totales = COUNTROWS(ALLNOBLANKROW(Productos))
```

**Resultado.** Número real de productos del catálogo.

**Relacionadas:** [ALL](#all) · [VALUES](#values)

[↑ volver al índice](#indice)

---

### SELECTEDMEASURE

`Filtro y contexto` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Grupo de cálculo · **Sesión:** 10

**Qué es.** En grupos de cálculo, representa "la medida que el usuario puso en el visual".

**Sintaxis**

```dax
SELECTEDMEASURE()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Permite escribir una sola vez lógicas como "Acumulado del año" o "Año anterior" y aplicarlas a cualquier medida. Se crea en la vista de modelo (Grupos de cálculo) o con Tabular Editor.

**Cuándo no funciona**

- Fuera de un ítem de cálculo no tiene sentido y da error.

**Ejemplo**

```dax
-- Ítem de cálculo "YTD"
CALCULATE(SELECTEDMEASURE(), DATESYTD(Calendario[Fecha]))
```

**Resultado.** Cualquier medida (ventas, costos, margen) se muestra acumulada en el año al elegir el ítem YTD.

**Relacionadas:** [CALCULATE](#calculate) · [DATESYTD](#datesytd)

[↑ volver al índice](#indice)

---


## Texto

Para limpiar, cortar, unir y dar formato a cadenas. Muy usadas en columnas calculadas, títulos dinámicos y etiquetas.

### CONCATENATE

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada, Medida · **Sesión:** 2

**Qué es.** Une dos textos en uno.

**Sintaxis**

```dax
CONCATENATE(<texto1>, <texto2>)
```

**Parámetros**

- **texto1, texto2**: textos o valores convertibles a texto.

**Cómo funciona.** Devuelve texto1 seguido de texto2. Para más de dos piezas es más práctico el operador `&`.

**Cuándo no funciona**

- Solo acepta dos argumentos; con tres o más da error (anidar o usar `&`).

**Ejemplo**

```dax
Nombre Completo = CONCATENATE(Clientes[Nombre], " " & Clientes[Apellido])
```

**Resultado.** Devuelve "Ana Pérez".

**Relacionadas:** [CONCATENATEX](#concatenatex) · [COMBINEVALUES](#combinevalues) · [FORMAT](#format)

[↑ volver al índice](#indice)

---

### CONCATENATEX

`Texto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 2, 3

**Qué es.** Recorre una tabla y une en un solo texto el resultado de una expresión por fila, con un separador.

**Sintaxis**

```dax
CONCATENATEX(<tabla>, <expresión> [, <separador> [, <orden_expr>, <ASC|DESC>]])
```

**Parámetros**

- **tabla**: filas a recorrer.
- **expresión**: texto por fila.
- **separador**: por ejemplo ", ".
- **orden_expr / ASC|DESC**: orden del listado.

**Cómo funciona.** Iterador que arma listas, ideal para tooltips o títulos como "Filtrado por - Bogotá, Cali".

**Cuándo no funciona**

- Con muchas filas el texto se vuelve ilegible; combinar con TOPN.

**Ejemplo**

```dax
Ciudades Seleccionadas =
CONCATENATEX(VALUES(Clientes[Ciudad]), Clientes[Ciudad], ", ", Clientes[Ciudad], ASC)
```

**Resultado.** Devuelve "Bogotá, Cali, Medellín".

**Relacionadas:** [CONCATENATE](#concatenate) · [VALUES](#values) · [TOPN](#topn)

[↑ volver al índice](#indice)

---

### LEFT

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Toma los primeros caracteres de un texto.

**Sintaxis**

```dax
LEFT(<texto> [, <num_caracteres>])
```

**Parámetros**

- **texto**: cadena origen.
- **num_caracteres**: cuántos tomar (por defecto 1).

**Cómo funciona.** Extrae desde el inicio.

**Cuándo no funciona**

- Si el texto tiene espacios al inicio, los cuenta: limpiar antes con TRIM.

**Ejemplo**

```dax
Código Región = LEFT(Clientes[CodigoPostal], 2)
```

**Resultado.** Devuelve "11" para 110111.

**Relacionadas:** [RIGHT](#right) · [MID](#mid) · [LEN](#len)

[↑ volver al índice](#indice)

---

### RIGHT

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Toma los últimos caracteres de un texto.

**Sintaxis**

```dax
RIGHT(<texto> [, <num_caracteres>])
```

**Parámetros**

- **texto**: cadena origen.
- **num_caracteres**: cuántos tomar (por defecto 1).

**Cómo funciona.** Extrae desde el final.

**Cuándo no funciona**

- Espacios al final cuentan como caracteres.

**Ejemplo**

```dax
Últimos 4 = RIGHT(Clientes[Documento], 4)
```

**Resultado.** Últimos cuatro dígitos del documento.

**Relacionadas:** [LEFT](#left) · [MID](#mid)

[↑ volver al índice](#indice)

---

### MID

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Extrae un fragmento de texto desde una posición dada.

**Sintaxis**

```dax
MID(<texto>, <posición_inicial>, <num_caracteres>)
```

**Parámetros**

- **posición_inicial**: empieza en 1.
- **num_caracteres**: largo del fragmento.

**Cómo funciona.** Combinada con SEARCH permite extraer partes variables (por ejemplo, el dominio de un correo).

**Cuándo no funciona**

- Si la posición es 0 o negativa da error.

**Ejemplo**

```dax
Dominio Correo =
MID(Clientes[Correo], SEARCH("@", Clientes[Correo]) + 1, 100)
```

**Resultado.** Devuelve "unal.edu.co".

**Relacionadas:** [SEARCH](#search) · [FIND](#find) · [LEFT](#left) · [RIGHT](#right)

[↑ volver al índice](#indice)

---

### LEN

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Cuenta cuántos caracteres tiene un texto.

**Sintaxis**

```dax
LEN(<texto>)
```

**Parámetros**

- **texto**: cadena a medir.

**Cómo funciona.** Cuenta letras, números y espacios.

**Cuándo no funciona**

- Un BLANK devuelve 0, no error.

**Ejemplo**

```dax
Documento Válido = LEN(Clientes[Documento]) >= 6
```

**Resultado.** VERDADERO/FALSO según la longitud.

**Relacionadas:** [TRIM](#trim) · [LEFT](#left)

[↑ volver al índice](#indice)

---

### UPPER

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Convierte un texto a mayúsculas.

**Sintaxis**

```dax
UPPER(<texto>)
```

**Parámetros**

- **texto**: cadena origen.

**Cómo funciona.** Útil para estandarizar antes de comparar o agrupar.

**Cuándo no funciona**

- DAX ya compara sin distinguir mayúsculas; UPPER sirve más para mostrar que para comparar.

**Ejemplo**

```dax
Ciudad Mayúscula = UPPER(Clientes[Ciudad])
```

**Resultado.** Devuelve "BOGOTÁ".

**Relacionadas:** [LOWER](#lower) · [EXACT](#exact)

[↑ volver al índice](#indice)

---

### LOWER

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Convierte un texto a minúsculas.

**Sintaxis**

```dax
LOWER(<texto>)
```

**Parámetros**

- **texto**: cadena origen.

**Cómo funciona.** Estandariza correos y códigos.

**Cuándo no funciona**

- No elimina tildes ni espacios.

**Ejemplo**

```dax
Correo Normalizado = LOWER(TRIM(Clientes[Correo]))
```

**Resultado.** Devuelve "ana@unal.edu.co".

**Relacionadas:** [UPPER](#upper) · [TRIM](#trim)

[↑ volver al índice](#indice)

---

### TRIM

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Quita espacios al inicio y al final, y deja un solo espacio entre palabras.

**Sintaxis**

```dax
TRIM(<texto>)
```

**Parámetros**

- **texto**: cadena a limpiar.

**Cómo funciona.** Evita que "Bogotá" y "Bogotá " aparezcan como dos ciudades distintas.

**Cuándo no funciona**

- No quita espacios especiales (no separables, código 160) que vienen de la web o de Excel: usar SUBSTITUTE(texto, UNICHAR(160), " ").
- Para limpieza masiva es mejor hacerlo en Power Query.

**Ejemplo**

```dax
Ciudad Limpia = TRIM(Clientes[Ciudad])
```

**Resultado.** Texto sin espacios sobrantes.

**Relacionadas:** [SUBSTITUTE](#substitute) · [UNICHAR](#unichar)

[↑ volver al índice](#indice)

---

### SUBSTITUTE

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Reemplaza un texto por otro dentro de una cadena.

**Sintaxis**

```dax
SUBSTITUTE(<texto>, <texto_viejo>, <texto_nuevo> [, <número_aparición>])
```

**Parámetros**

- **texto_viejo**: lo que se busca (distingue mayúsculas).
- **texto_nuevo**: lo que se pone.
- **número_aparición**: reemplaza solo esa aparición; si se omite, todas.

**Cómo funciona.** Busca por contenido, no por posición (para posición usar REPLACE).

**Cuándo no funciona**

- Distingue mayúsculas: "bogota" no reemplaza "Bogota".

**Ejemplo**

```dax
NIT Sin Guion = SUBSTITUTE(Clientes[NIT], "-", "")
```

**Resultado.** Devuelve "9001234567".

**Relacionadas:** [REPLACE](#replace) · [TRIM](#trim)

[↑ volver al índice](#indice)

---

### REPLACE

`Texto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Reemplaza caracteres según su posición.

**Sintaxis**

```dax
REPLACE(<texto>, <posición_inicial>, <num_caracteres>, <texto_nuevo>)
```

**Parámetros**

- **posición_inicial / num_caracteres**: qué tramo reemplazar.

**Cómo funciona.** Útil para enmascarar datos.

**Cuándo no funciona**

- Si los textos tienen largo variable, las posiciones fijas fallan.

**Ejemplo**

```dax
Documento Oculto = REPLACE(Clientes[Documento], 1, 4, "****")
```

**Resultado.** Devuelve "****5678".

**Relacionadas:** [SUBSTITUTE](#substitute) · [MID](#mid)

[↑ volver al índice](#indice)

---

### SEARCH

`Texto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Devuelve la posición donde empieza un texto dentro de otro, sin distinguir mayúsculas.

**Sintaxis**

```dax
SEARCH(<texto_buscado>, <dentro_de> [, <posición_inicial> [, <no_encontrado>]])
```

**Parámetros**

- **texto_buscado**: admite comodines `?` y `*`.
- **no_encontrado**: valor si no aparece (muy recomendado, por ejemplo -1 o BLANK()).

**Cómo funciona.** Devuelve un número de posición; combinado con MID, LEFT o RIGHT extrae partes.

**Cuándo no funciona**

- Si no encuentra el texto y no se da `no_encontrado`, devuelve error.

**Ejemplo**

```dax
Es Gmail = SEARCH("gmail", Clientes[Correo], 1, 0) > 0
```

**Resultado.** VERDADERO para correos de Gmail.

**Relacionadas:** [FIND](#find) · [CONTAINSSTRING](#containsstring) · [MID](#mid)

[↑ volver al índice](#indice)

---

### FIND

`Texto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Como SEARCH pero distingue mayúsculas y no acepta comodines.

**Sintaxis**

```dax
FIND(<texto_buscado>, <dentro_de> [, <posición_inicial> [, <no_encontrado>]])
```

**Parámetros**

- Igual que SEARCH.

**Cómo funciona.** Búsqueda exacta por posición.

**Cuándo no funciona**

- Error si no encuentra y no se da `no_encontrado`.

**Ejemplo**

```dax
Posición Guion = FIND("-", Productos[SKU], 1, BLANK())
```

**Resultado.** Posición del primer guion del código.

**Relacionadas:** [SEARCH](#search) · [CONTAINSSTRINGEXACT](#containsstringexact)

[↑ volver al índice](#indice)

---

### FORMAT

`Texto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 2, 4

**Qué es.** Convierte un número o fecha en texto con el formato indicado.

**Sintaxis**

```dax
FORMAT(<valor>, <formato> [, <configuración_regional>])
```

**Parámetros**

- **formato**: por ejemplo `"#,##0"`, `"0.0%"`, `"$ #,##0"`, `"dd/mm/yyyy"`, `"mmmm"`, `"yyyy-mm"`, `"ddd"`.
- **configuración_regional**: como `"es-CO"` para nombres de meses en español.

**Cómo funciona.** Muy usada en la tabla calendario para nombres de mes y día, y en títulos dinámicos.

**Cuándo no funciona**

- El resultado es **texto**: ya no se puede sumar y se ordena alfabéticamente ("abril" antes que "enero"). Ordenar por una columna numérica (Mes) con "Ordenar por columna".
- Usarlo en medidas numéricas cambia el tipo y rompe gráficos; mejor usar el formato de la medida o cadenas de formato dinámicas.

**Ejemplo**

```dax
Nombre Mes = FORMAT(Calendario[Fecha], "mmmm", "es-CO")
Etiqueta = "Ventas: " & FORMAT([Ventas Totales], "$ #,##0")
```

**Resultado.** Devuelve "enero" y "Ventas - $ 12.345.678".

**Relacionadas:** [FIXED](#fixed) · [VALUE](#value) · [CALENDAR](#calendar)

[↑ volver al índice](#indice)

---

### VALUE

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 2

**Qué es.** Convierte un texto que representa un número en número.

**Sintaxis**

```dax
VALUE(<texto>)
```

**Parámetros**

- **texto**: por ejemplo "123" o "1.5".

**Cómo funciona.** Útil cuando se extraen números con LEFT/MID.

**Cuándo no funciona**

- Si el texto tiene letras o el separador decimal no coincide con la configuración regional, da error. Envolver en IFERROR o corregir en Power Query.

**Ejemplo**

```dax
Año Código = VALUE(LEFT(Ventas[Periodo], 4))
```

**Resultado.** 2025 como número.

**Relacionadas:** [FORMAT](#format) · [IFERROR](#iferror)

[↑ volver al índice](#indice)

---

### REPT

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Repite un texto un número de veces.

**Sintaxis**

```dax
REPT(<texto>, <veces>)
```

**Parámetros**

- **veces**: número entero.

**Cómo funciona.** Truco clásico para barras de texto o calificaciones con estrellas dentro de una tabla.

**Cuándo no funciona**

- Si `veces` es decimal se trunca; si es negativo da error.

**Ejemplo**

```dax
Estrellas = REPT("★", ROUND([Calificación Promedio], 0))
```

**Resultado.** Devuelve "★★★★".

**Relacionadas:** [UNICHAR](#unichar)

[↑ volver al índice](#indice)

---

### UNICHAR

`Texto` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve el carácter Unicode de un código numérico (flechas, íconos, emojis).

**Sintaxis**

```dax
UNICHAR(<número>)
```

**Parámetros**

- **número**: código Unicode (por ejemplo 9650 = ▲, 9660 = ▼).

**Cómo funciona.** Sirve para indicadores visuales en tablas sin usar íconos externos.

**Cuándo no funciona**

- Algunos códigos no se ven igual en todas las fuentes o en el servicio.

**Ejemplo**

```dax
Tendencia = IF([Crecimiento %] >= 0, UNICHAR(9650), UNICHAR(9660))
```

**Resultado.** ▲ si creció, ▼ si cayó.

**Relacionadas:** [REPT](#rept) · [IF](#if)

[↑ volver al índice](#indice)

---

### EXACT

`Texto` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Compara dos textos distinguiendo mayúsculas.

**Sintaxis**

```dax
EXACT(<texto1>, <texto2>)
```

**Parámetros**

- **texto1, texto2**: textos a comparar.

**Cómo funciona.** El operador `=` no distingue mayúsculas; EXACT sí.

**Cuándo no funciona**

- Espacios sobrantes hacen que dé FALSO.

**Ejemplo**

```dax
Código Coincide = EXACT(Ventas[Codigo], RELATED(Productos[Codigo]))
```

**Resultado.** VERDADERO solo si son idénticos.

**Relacionadas:** [UPPER](#upper) · [LOWER](#lower)

[↑ volver al índice](#indice)

---

### FIXED

`Texto` · **Nivel:** Básico · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Redondea un número y lo devuelve como texto, con o sin separador de miles.

**Sintaxis**

```dax
FIXED(<número> [, <decimales> [, <sin_separadores>]])
```

**Parámetros**

- **decimales**: por defecto 2.
- **sin_separadores**: VERDADERO para quitar el separador de miles.

**Cómo funciona.** Alternativa simple a FORMAT para números.

**Cuándo no funciona**

- Devuelve texto: no se puede volver a operar sin VALUE.

**Ejemplo**

```dax
Tasa Texto = FIXED([Tasa Promedio] * 100, 1) & " %"
```

**Resultado.** Devuelve "12.5 %".

**Relacionadas:** [FORMAT](#format) · [ROUND](#round)

[↑ volver al índice](#indice)

---

### COMBINEVALUES

`Texto` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** 3

**Qué es.** Une varios textos con un separador; pensada para crear llaves compuestas de relaciones.

**Sintaxis**

```dax
COMBINEVALUES(<separador>, <expresión1>, <expresión2> [, ...])
```

**Parámetros**

- **separador**: carácter que no aparezca en los datos (por ejemplo "|").

**Cómo funciona.** En DirectQuery el motor la optimiza al usarla en relaciones con varias columnas.

**Cuándo no funciona**

- Si el separador aparece en los datos, dos combinaciones distintas pueden generar la misma llave.

**Ejemplo**

```dax
Llave Sede Producto = COMBINEVALUES("|", Ventas[IdSede], Ventas[IdProducto])
```

**Resultado.** Devuelve "3|105".

**Relacionadas:** [CONCATENATE](#concatenate) · [RELATED](#related)

[↑ volver al índice](#indice)

---

### CONTAINSSTRING

`Texto` · **Nivel:** Intermedio · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** 2

**Qué es.** VERDADERO si un texto contiene otro (no distingue mayúsculas).

**Sintaxis**

```dax
CONTAINSSTRING(<dentro_de>, <texto_buscado>)
```

**Parámetros**

- **texto_buscado**: admite comodines `?` y `*`.

**Cómo funciona.** Más legible que `SEARCH(...) > 0` para condiciones.

**Cuándo no funciona**

- Para distinguir mayúsculas usar CONTAINSSTRINGEXACT.

**Ejemplo**

```dax
Ventas Productos Pro =
CALCULATE([Ventas Totales], CONTAINSSTRING(Productos[Producto], "Pro"))
```

**Resultado.** Ventas de los productos cuyo nombre incluye "pro".

**Relacionadas:** [CONTAINSSTRINGEXACT](#containsstringexact) · [SEARCH](#search)

[↑ volver al índice](#indice)

---

### CONTAINSSTRINGEXACT

`Texto` · **Nivel:** Intermedio · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** Igual que CONTAINSSTRING pero distingue mayúsculas.

**Sintaxis**

```dax
CONTAINSSTRINGEXACT(<dentro_de>, <texto_buscado>)
```

**Parámetros**

- Igual que CONTAINSSTRING (sin comodines).

**Cómo funciona.** Búsqueda exacta.

**Cuándo no funciona**

- "PRO" no coincide con "Pro".

**Ejemplo**

```dax
Es Línea PRO = CONTAINSSTRINGEXACT(Productos[SKU], "PRO")
```

**Resultado.** VERDADERO solo para SKU con "PRO" en mayúscula.

**Relacionadas:** [CONTAINSSTRING](#containsstring) · [FIND](#find)

[↑ volver al índice](#indice)

---


## Lógicas y condicionales

Toman decisiones: si se cumple una condición, devuelven un resultado; si no, otro. Base de segmentaciones, semáforos y banderas.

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

**Relacionadas:** [OR](#or) · [NOT](#not) · [Operadores DAX](#operadores-dax)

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

**Relacionadas:** [AND](#and) · [OR](#or) · [ISBLANK](#isblank)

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

**Relacionadas:** [DIVIDE](#divide) · [ISERROR](#iserror)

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

**Relacionadas:** [BLANK](#blank) · [ISBLANK](#isblank) · [IF](#if)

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


## Información

Preguntan algo sobre un valor o sobre el contexto (¿está vacío?, ¿es número?, ¿qué nivel de la jerarquía estoy viendo?) y devuelven VERDADERO/FALSO o un dato del entorno.

### ISBLANK

`Información` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** 2, 3

**Qué es.** VERDADERO si el valor está vacío.

**Sintaxis**

```dax
ISBLANK(<valor>)
```

**Parámetros**

- **valor**: columna, medida o expresión.

**Cómo funciona.** Detecta ausencia de dato. Un 0 o una cadena vacía "" NO son BLANK.

**Cuándo no funciona**

- `ISBLANK(0)` es FALSO; si los ceros también deben tratarse como vacíos, usar `= BLANK()` o `= 0`.

**Ejemplo**

```dax
Sin Ventas = ISBLANK([Ventas Totales])
```

**Resultado.** VERDADERO para productos que no vendieron en el periodo.

**Relacionadas:** [BLANK](#blank) · [COALESCE](#coalesce)

[↑ volver al índice](#indice)

---

### ISERROR

`Información` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** VERDADERO si la expresión produce error.

**Sintaxis**

```dax
ISERROR(<valor>)
```

**Parámetros**

- **valor**: expresión a probar.

**Cómo funciona.** Útil para auditar conversiones en columnas.

**Cuándo no funciona**

- Es lenta en tablas grandes; preferir prevenir el error.

**Ejemplo**

```dax
Fecha Inválida = ISERROR(DATEVALUE(Ventas[FechaTexto]))
```

**Resultado.** VERDADERO en filas con fecha mal escrita.

**Relacionadas:** [IFERROR](#iferror)

[↑ volver al índice](#indice)

---

### ISNUMBER

`Información` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** VERDADERO si el valor es numérico.

**Sintaxis**

```dax
ISNUMBER(<valor>)
```

**Parámetros**

- **valor**: expresión.

**Cómo funciona.** Verifica el tipo del valor.

**Cuándo no funciona**

- En una columna ya tipada como texto, "123" no es número: devuelve FALSO.

**Ejemplo**

```dax
Código Numérico = ISNUMBER(IFERROR(VALUE(Productos[Codigo]), BLANK()))
```

**Resultado.** VERDADERO si el código se puede convertir a número.

**Relacionadas:** [ISTEXT](#istext) · [VALUE](#value)

[↑ volver al índice](#indice)

---

### ISTEXT

`Información` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** VERDADERO si el valor es texto.

**Sintaxis**

```dax
ISTEXT(<valor>)
```

**Parámetros**

- **valor**: expresión.

**Cómo funciona.** Verifica el tipo.

**Cuándo no funciona**

- BLANK no es texto: devuelve FALSO.

**Ejemplo**

```dax
Es Texto = ISTEXT(Ventas[Referencia])
```

**Resultado.** VERDADERO/FALSO.

**Relacionadas:** [ISNUMBER](#isnumber) · [ISNONTEXT](#isnontext)

[↑ volver al índice](#indice)

---

### ISNONTEXT

`Información` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** VERDADERO si el valor no es texto (incluye BLANK).

**Sintaxis**

```dax
ISNONTEXT(<valor>)
```

**Parámetros**

- **valor**: expresión.

**Cómo funciona.** Lo opuesto a ISTEXT.

**Cuándo no funciona**

- BLANK devuelve VERDADERO.

**Ejemplo**

```dax
No Es Texto = ISNONTEXT(Ventas[Referencia])
```

**Resultado.** VERDADERO/FALSO.

**Relacionadas:** [ISTEXT](#istext)

[↑ volver al índice](#indice)

---

### ISLOGICAL

`Información` · **Nivel:** Básico · **Devuelve:** Booleano · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** VERDADERO si el valor es VERDADERO o FALSO.

**Sintaxis**

```dax
ISLOGICAL(<valor>)
```

**Parámetros**

- **valor**: expresión.

**Cómo funciona.** Verifica el tipo booleano.

**Cuándo no funciona**

- 1 y 0 no son lógicos.

**Ejemplo**

```dax
Es Bandera = ISLOGICAL(Clientes[Activo])
```

**Resultado.** VERDADERO si la columna es booleana.

**Relacionadas:** [ISNUMBER](#isnumber)

[↑ volver al índice](#indice)

---

### ISINSCOPE

`Información` · **Nivel:** Avanzado · **Devuelve:** Booleano · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** VERDADERO si la columna es el nivel actual de agrupación en el visual (por ejemplo, en una matriz).

**Sintaxis**

```dax
ISINSCOPE(<columna>)
```

**Parámetros**

- **columna**: nivel de la jerarquía.

**Cómo funciona.** Permite cálculos diferentes por nivel: % del padre en una matriz Categoría > Producto, o mostrar algo solo en el detalle.

**Cuándo no funciona**

- Fuera de visuales que agrupan (por ejemplo, en una tarjeta) siempre es FALSO.

**Ejemplo**

```dax
% del Padre =
SWITCH(TRUE(),
    ISINSCOPE(Productos[Producto]),
        DIVIDE([Ventas Totales], CALCULATE([Ventas Totales], REMOVEFILTERS(Productos[Producto]))),
    ISINSCOPE(Productos[Categoria]),
        DIVIDE([Ventas Totales], CALCULATE([Ventas Totales], REMOVEFILTERS(Productos[Categoria]))),
    1)
```

**Resultado.** Cada producto como % de su categoría y cada categoría como % del total.

**Relacionadas:** [HASONEVALUE](#hasonevalue) · [ISFILTERED](#isfiltered)

[↑ volver al índice](#indice)

---

### CONTAINS

`Información` · **Nivel:** Intermedio · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** VERDADERO si en una tabla existe al menos una fila con los valores indicados.

**Sintaxis**

```dax
CONTAINS(<tabla>, <columna1>, <valor1> [, <columna2>, <valor2>, ...])
```

**Parámetros**

- **tabla**: dónde buscar.
- **columna / valor**: pares de condición.

**Cómo funciona.** Versión antigua de CONTAINSROW / operador IN.

**Cuándo no funciona**

- Es menos legible que `IN`; preferir el operador.

**Ejemplo**

```dax
Compró Este Año = CONTAINS(Ventas, Ventas[IdCliente], Clientes[IdCliente], Ventas[Año], 2025)
```

**Resultado.** VERDADERO si el cliente tiene ventas en 2025.

**Relacionadas:** [CONTAINSROW](#containsrow) · `IN`

[↑ volver al índice](#indice)

---

### CONTAINSROW

`Información` · **Nivel:** Intermedio · **Devuelve:** Booleano · **Se usa en:** Medida, Columna calculada · **Sesión:** Complementaria

**Qué es.** VERDADERO si una fila (tupla de valores) existe en una tabla. Es lo que hace el operador IN.

**Sintaxis**

```dax
CONTAINSROW(<tabla>, <valor1> [, <valor2>, ...])
<valor> IN <tabla>
```

**Parámetros**

- **tabla**: tabla con tantas columnas como valores.

**Cómo funciona.** Compara por posición de columnas.

**Cuándo no funciona**

- Si el número de valores no coincide con las columnas de la tabla da error.

**Ejemplo**

```dax
Es Ciudad Principal = Clientes[Ciudad] IN {"Bogotá", "Medellín", "Cali"}
```

**Resultado.** VERDADERO para las tres ciudades.

**Relacionadas:** [CONTAINS](#contains) · [Operadores DAX](#operadores-dax)

[↑ volver al índice](#indice)

---

### USERPRINCIPALNAME

`Información` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Seguridad RLS · **Sesión:** Complementaria

**Qué es.** Devuelve el correo del usuario que está viendo el informe.

**Sintaxis**

```dax
USERPRINCIPALNAME()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Base de la seguridad a nivel de fila (RLS) dinámica: cada usuario ve solo sus filas.

**Cuándo no funciona**

- En Desktop devuelve el usuario de Windows/Power BI; para probar roles usar "Ver como".

**Ejemplo**

```dax
-- Filtro DAX en el rol "Vendedor" sobre la tabla Vendedores
[Correo] = USERPRINCIPALNAME()
```

**Resultado.** Cada vendedor ve solo sus ventas en el servicio.

**Relacionadas:** [USERNAME](#username) · [LOOKUPVALUE](#lookupvalue)

[↑ volver al índice](#indice)

---

### USERNAME

`Información` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Seguridad RLS · **Sesión:** Complementaria

**Qué es.** Devuelve el nombre del usuario actual (en Desktop, DOMINIO\usuario; en el servicio, el correo).

**Sintaxis**

```dax
USERNAME()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Similar a USERPRINCIPALNAME pero el formato cambia según el entorno.

**Cuándo no funciona**

- Por esa diferencia de formato, para RLS se recomienda USERPRINCIPALNAME.

**Ejemplo**

```dax
Usuario = USERNAME()
```

**Resultado.** Nombre del usuario conectado.

**Relacionadas:** [USERPRINCIPALNAME](#userprincipalname)

[↑ volver al índice](#indice)

---

### ISEMPTY

`Información` · **Nivel:** Intermedio · **Devuelve:** Booleano · **Se usa en:** Medida · **Sesión:** 8

**Qué es.** VERDADERO si una tabla (física o virtual) no tiene filas.

**Sintaxis**

```dax
ISEMPTY(<tabla>)
```

**Parámetros**

- **tabla**: expresión de tabla.

**Cómo funciona.** Más eficiente que `COUNTROWS(...) = 0`.

**Cuándo no funciona**

- Recibe tablas, no columnas ni escalares.

**Ejemplo**

```dax
Producto Sin Ventas = ISEMPTY(RELATEDTABLE(Ventas))
```

**Resultado.** VERDADERO para productos que nunca se vendieron (en columna calculada de Productos).

**Relacionadas:** [COUNTROWS](#countrows) · [RELATEDTABLE](#relatedtable)

[↑ volver al índice](#indice)

---


## Matemáticas y trigonometría

Operaciones numéricas: división segura, redondeos, potencias, logaritmos y números aleatorios.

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

**Relacionadas:** [Operadores DAX](#operadores-dax) · [IFERROR](#iferror)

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

**Relacionadas:** [SQRT](#sqrt) · [EXP](#exp) · [EFFECT](#effect)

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

**Relacionadas:** [POWER](#power) · [STDEV.S](#stdevs)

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

**Relacionadas:** [RANDBETWEEN](#randbetween) · [SAMPLE](#sample)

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

**Relacionadas:** [RAND](#rand) · [GENERATESERIES](#generateseries)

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


## Relaciones

Aprovechan (o modifican) las relaciones del modelo para traer datos de otra tabla, activar relaciones inactivas o cambiar la dirección del filtro.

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

**Relacionadas:** [RELATEDTABLE](#relatedtable) · [LOOKUPVALUE](#lookupvalue) · [SUMX](#sumx)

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

**Relacionadas:** [RELATED](#related) · [COUNTROWS](#countrows) · [CALCULATETABLE](#calculatetable)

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

**Relacionadas:** [CALCULATE](#calculate) · [CROSSFILTER](#crossfilter) · [TREATAS](#treatas)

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

**Relacionadas:** [USERELATIONSHIP](#userelationship) · [CALCULATE](#calculate)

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

**Relacionadas:** [USERELATIONSHIP](#userelationship) · [LOOKUPVALUE](#lookupvalue) · [VALUES](#values)

[↑ volver al índice](#indice)

---


## Iteradores (funciones X)

Recorren una tabla fila por fila, evalúan una expresión en cada fila y luego agregan los resultados. Son la respuesta cuando la agregación simple no alcanza (multiplicar columnas, promediar por grupo, rankings).

### SUMX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3, 4

**Qué es.** Suma el resultado de una expresión evaluada en cada fila de una tabla.

**Sintaxis**

```dax
SUMX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla**: tabla o expresión de tabla a recorrer.
- **expresión**: cálculo por fila (puede usar RELATED y medidas).

**Cómo funciona.** Crea un contexto de fila para cada registro, calcula la expresión y suma todo. Si la expresión es una medida, se produce transición de contexto (cada fila se vuelve filtro).

**Cuándo no funciona**

- Iterar tablas de millones de filas con expresiones complejas o medidas puede ser lento.
- Si se pasa una columna en vez de una tabla, error.

**Ejemplo**

```dax
Ventas Calculadas = SUMX(Ventas, Ventas[Cantidad] * Ventas[PrecioUnitario])

Ventas por Mes Positivas =
SUMX(VALUES(Calendario[AñoMes]), MAX([Ventas Totales], 0))
```

**Resultado.** Ingresos línea a línea; y suma mensual sin meses negativos.

**Relacionadas:** [SUM](#sum) · [AVERAGEX](#averagex) · [RELATED](#related)

[↑ volver al índice](#indice)

---

### AVERAGEX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3, 5, 10

**Qué es.** Promedio de una expresión evaluada por fila.

**Sintaxis**

```dax
AVERAGEX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla**: granularidad del promedio (por fila, por cliente, por mes...).
- **expresión**: valor por fila.

**Cómo funciona.** La tabla define "promedio de qué": AVERAGEX(VALUES(Calendario[Mes]), [Ventas Totales]) es venta promedio mensual.

**Cuándo no funciona**

- Los BLANK no cuentan en el denominador: meses sin ventas no bajan el promedio (puede ser o no lo deseado).

**Ejemplo**

```dax
Venta Promedio Mensual = AVERAGEX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Promedio de las ventas de los meses visibles.

**Relacionadas:** [AVERAGE](#average) · [SUMX](#sumx) · [VALUES](#values)

[↑ volver al índice](#indice)

---

### MINX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Mínimo de una expresión evaluada por fila.

**Sintaxis**

```dax
MINX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla / expresión**: como en SUMX.

**Cómo funciona.** Encuentra el peor mes, el cliente con menor compra, etc.

**Cuándo no funciona**

- Ignora BLANK: si un mes no tuvo ventas no aparece como mínimo.

**Ejemplo**

```dax
Peor Mes = MINX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Ventas del mes más bajo del periodo.

**Relacionadas:** [MIN](#min) · [MAXX](#maxx)

[↑ volver al índice](#indice)

---

### MAXX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Máximo de una expresión evaluada por fila.

**Sintaxis**

```dax
MAXX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla / expresión**: como en SUMX.

**Cómo funciona.** Encuentra el mejor valor de un grupo.

**Cuándo no funciona**

- Devuelve el valor, no "quién" lo tuvo; para el nombre combinar con TOPN o CONCATENATEX.

**Ejemplo**

```dax
Mejor Mes = MAXX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Ventas del mes más alto.

**Relacionadas:** [MAX](#max) · [MINX](#minx) · [TOPN](#topn)

[↑ volver al índice](#indice)

---

### COUNTX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 3

**Qué es.** Cuenta las filas donde la expresión da un valor no vacío.

**Sintaxis**

```dax
COUNTX(<tabla>, <expresión>)
```

**Parámetros**

- **expresión**: si da BLANK, la fila no cuenta.

**Cómo funciona.** Útil para contar grupos que cumplen algo devolviendo BLANK en los que no.

**Cuándo no funciona**

- FALSO y 0 sí cuentan (no son BLANK). Para contar condiciones es más claro COUNTROWS(FILTER(...)).

**Ejemplo**

```dax
Meses Con Ventas = COUNTX(VALUES(Calendario[AñoMes]), [Ventas Totales])
```

**Resultado.** Meses que tuvieron al menos una venta.

**Relacionadas:** [COUNTROWS](#countrows) · [COUNTAX](#countax) · [FILTER](#filter)

[↑ volver al índice](#indice)

---

### COUNTAX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Como COUNTX, pero también cuenta resultados lógicos y de texto.

**Sintaxis**

```dax
COUNTAX(<tabla>, <expresión>)
```

**Parámetros**

- Igual que COUNTX.

**Cómo funciona.** Cuenta resultados no vacíos de cualquier tipo.

**Cuándo no funciona**

- Cuenta FALSO, así que no sirve para contar condiciones verdaderas.

**Ejemplo**

```dax
Clientes Con Teléfono = COUNTAX(Clientes, Clientes[Telefono])
```

**Resultado.** Clientes con teléfono registrado.

**Relacionadas:** [COUNTX](#countx) · [COUNTA](#counta)

[↑ volver al índice](#indice)

---

### PRODUCTX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 6

**Qué es.** Multiplica el resultado de una expresión evaluada por fila.

**Sintaxis**

```dax
PRODUCTX(<tabla>, <expresión>)
```

**Parámetros**

- **expresión**: factor por fila.

**Cómo funciona.** Rentabilidad compuesta a partir de retornos periódicos.

**Cuándo no funciona**

- Un solo cero anula todo el producto.

**Ejemplo**

```dax
Retorno Compuesto = PRODUCTX(Retornos, 1 + Retornos[RetornoMensual]) - 1
```

**Resultado.** Rentabilidad acumulada del periodo.

**Relacionadas:** [PRODUCT](#product) · [GEOMEANX](#geomeanx)

[↑ volver al índice](#indice)

---

### RANKX

`Iteradores (funciones X)` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Medida, Columna calculada · **Sesión:** 3, 7

**Qué es.** Devuelve la posición de un elemento dentro de una lista, según una expresión.

**Sintaxis**

```dax
RANKX(<tabla>, <expresión> [, <valor> [, <orden> [, <empates>]]])
```

**Parámetros**

- **tabla**: universo contra el que se compara (normalmente ALL(...) o ALLSELECTED(...)).
- **expresión**: lo que se ordena.
- **orden**: `DESC` (por defecto, mayor = 1) o `ASC`.
- **empates**: `SKIP` (1,1,3) o `DENSE` (1,1,2).

**Cómo funciona.** Evalúa la expresión para cada fila del universo, la evalúa para el elemento actual y cuenta cuántos lo superan.

**Cuándo no funciona**

- Si la tabla no usa ALL, cada fila solo se compara consigo misma y todo da 1.
- En el total también da 1 (o un número sin sentido): ocultar con ISINSCOPE o HASONEVALUE.
- Decimales muy parecidos pueden generar empates inesperados; redondear.

**Ejemplo**

```dax
Ranking Producto =
IF(ISINSCOPE(Productos[Producto]),
    RANKX(ALL(Productos[Producto]), [Ventas Totales], , DESC, DENSE))
```

**Resultado.** 1 para el producto más vendido, 2 el siguiente...

**Relacionadas:** [RANK](#rank) · [TOPN](#topn) · [ALL](#all) · [ISINSCOPE](#isinscope)

[↑ volver al índice](#indice)

---

### MEDIANX

`Iteradores (funciones X)` · **Nivel:** Intermedio · **Devuelve:** Escalar · **Se usa en:** Medida · **Sesión:** 7

**Qué es.** Mediana de una expresión evaluada por fila.

**Sintaxis**

```dax
MEDIANX(<tabla>, <expresión>)
```

**Parámetros**

- **tabla / expresión**: como en SUMX.

**Cómo funciona.** Valor central, robusto ante datos atípicos.

**Cuándo no funciona**

- Ignora BLANK.

**Ejemplo**

```dax
Venta Mediana por Cliente = MEDIANX(VALUES(Clientes[IdCliente]), [Ventas Totales])
```

**Resultado.** La venta del cliente "del medio".

**Relacionadas:** [MEDIAN](#median) · [AVERAGEX](#averagex)

[↑ volver al índice](#indice)

---


## Fecha y hora

Crean, descomponen y comparan fechas. Son la materia prima de la tabla calendario.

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

**Relacionadas:** [CALENDARAUTO](#calendarauto) · [ADDCOLUMNS](#addcolumns) · [FORMAT](#format) · [DATE](#date)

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

**Relacionadas:** [YEAR](#year) · [FORMAT](#format)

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

**Relacionadas:** [WEEKNUM](#weeknum) · [FORMAT](#format) · [NETWORKDAYS](#networkdays)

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

**Relacionadas:** [EDATE](#edate) · [ENDOFMONTH](#endofmonth)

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

**Relacionadas:** [EOMONTH](#eomonth) · [DATEADD](#dateadd)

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

**Relacionadas:** [DATE](#date) · [VALUE](#value)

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

**Relacionadas:** [DATEDIFF](#datediff) · [INT](#int)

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


## Inteligencia de tiempo

Comparan y acumulan periodos (acumulado del año, mismo periodo del año anterior, móviles, saldos). Todas necesitan una tabla calendario continua, relacionada con los hechos y marcada como tabla de fechas.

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

**Relacionadas:** [DATESINPERIOD](#datesinperiod) · [FILTER](#filter)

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

**Relacionadas:** [DATESBETWEEN](#datesbetween) · [DATEADD](#dateadd) · [WINDOW](#window)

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

**Relacionadas:** [LASTDATE](#lastdate) · [MIN](#min) · [STARTOFMONTH](#startofmonth)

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

**Relacionadas:** [STARTOFMONTH](#startofmonth) · [EOMONTH](#eomonth) · [CLOSINGBALANCEMONTH](#closingbalancemonth)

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


## Financieras

Valor del dinero en el tiempo: cuotas, intereses, valor presente y futuro, VPN, TIR, tasas equivalentes y depreciación. Siguen la convención de signos de Excel - el dinero que sale es negativo y el que entra es positivo.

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

**Relacionadas:** [PPMT](#ppmt) · [PMT](#pmt) · [CUMIPMT](#cumipmt) · [GENERATESERIES](#generateseries)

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

**Relacionadas:** [NOMINAL](#nominal) · [POWER](#power)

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

**Relacionadas:** [EFFECT](#effect) · [POWER](#power)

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

**Relacionadas:** [XIRR](#xirr) · [PV](#pv) · [SUMX](#sumx)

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

**Relacionadas:** [POWER](#power) · [GEOMEAN](#geomean)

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

**Relacionadas:** `INTRATE` · `PRICEDISC` · [YEARFRAC](#yearfrac)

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

**Relacionadas:** [XNPV](#xnpv) · [XIRR](#xirr) · [SUMX](#sumx) · [PV](#pv)

[↑ volver al índice](#indice)

---


## Estadísticas

Tendencia central, dispersión, percentiles, distribuciones de probabilidad, intervalos de confianza y regresión lineal directamente en el modelo.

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

**Relacionadas:** [MEDIANX](#medianx) · [AVERAGE](#average) · [PERCENTILE.INC](#percentileinc)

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

**Relacionadas:** [PERCENTILE.INC](#percentileinc) · [MEDIANX](#medianx)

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

**Relacionadas:** [STDEV.S](#stdevs) · [AVERAGEX](#averagex)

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

**Relacionadas:** [GEOMEANX](#geomeanx) · [PRODUCT](#product) · [RRI](#rri)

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

**Relacionadas:** [GEOMEAN](#geomean) · [PRODUCTX](#productx)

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

**Relacionadas:** [NORM.DIST](#normdist) · [NORM.S.INV](#normsinv) · [RAND](#rand)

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

**Relacionadas:** [RANKX](#rankx) · [RANK](#rank)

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

**Relacionadas:** [LINESTX](#linestx) · [SELECTCOLUMNS](#selectcolumns)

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

**Relacionadas:** [LINEST](#linest) · [VALUES](#values)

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

**Relacionadas:** [TOPN](#topn) · [RAND](#rand)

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

**Relacionadas:** [TOPN](#topn) · [ADDCOLUMNS](#addcolumns) · [SUMX](#sumx) · [MEDIAN](#median) · [STDEV.S](#stdevs) · [LINEST](#linest)

[↑ volver al índice](#indice)

---


## Manipulación de tablas

Crean, transforman, combinan y comparan tablas, físicas (tablas calculadas) o virtuales (dentro de una medida).

### ADDCOLUMNS

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 4, 8, 10

**Qué es.** Agrega columnas calculadas a una tabla.

**Sintaxis**

```dax
ADDCOLUMNS(<tabla>, "<nombre1>", <expresión1> [, "<nombre2>", <expresión2>, ...])
```

**Parámetros**

- **nombre**: entre comillas.
- **expresión**: evaluada en el contexto de fila de cada registro.

**Cómo funciona.** Mantiene todas las columnas originales y suma las nuevas. Si la expresión es una medida, hay transición de contexto.

**Cuándo no funciona**

- Si el nombre ya existe en la tabla, error.
- Usar columnas agregadas con SUMMARIZE (en vez de ADDCOLUMNS) puede dar resultados incorrectos: el patrón recomendado es ADDCOLUMNS(SUMMARIZE(...)).

**Ejemplo**

```dax
Resumen Categorías =
ADDCOLUMNS(
    VALUES(Productos[Categoria]),
    "Ventas", [Ventas Totales],
    "Margen %", [Margen %])
```

**Resultado.** Tabla con una fila por categoría y sus indicadores.

**Relacionadas:** [SELECTCOLUMNS](#selectcolumns) · [SUMMARIZE](#summarize) · [SUMMARIZECOLUMNS](#summarizecolumns)

[↑ volver al índice](#indice)

---

### SELECTCOLUMNS

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8, 10

**Qué es.** Crea una tabla solo con las columnas que se indiquen (y con los nombres que se elijan).

**Sintaxis**

```dax
SELECTCOLUMNS(<tabla>, "<nombre1>", <expresión1> [, ...])
```

**Parámetros**

- **expresión**: columna existente o cálculo.

**Cómo funciona.** Como un SELECT de SQL: proyecta y renombra.

**Cuándo no funciona**

- No elimina duplicados: envolver en DISTINCT si se necesita.

**Ejemplo**

```dax
Lista Clientes = SELECTCOLUMNS(Clientes, "Nombre", Clientes[Cliente], "Ciudad", Clientes[Ciudad])
```

**Resultado.** Tabla de dos columnas renombradas.

**Relacionadas:** [ADDCOLUMNS](#addcolumns) · [DISTINCT](#distinct)

[↑ volver al índice](#indice)

---

### SUMMARIZE

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8, 10

**Qué es.** Agrupa una tabla por una o más columnas (como GROUP BY).

**Sintaxis**

```dax
SUMMARIZE(<tabla>, <columna_agrupar1> [, <columna_agrupar2>, ...])
```

**Parámetros**

- **columna_agrupar**: pueden ser de tablas relacionadas.

**Cómo funciona.** Devuelve las combinaciones existentes de las columnas. Para agregar métricas, envolver en ADDCOLUMNS.

**Cuándo no funciona**

- Agregar columnas calculadas dentro de SUMMARIZE está desaconsejado (resultados inesperados por el contexto).

**Ejemplo**

```dax
Ventas Ciudad Categoría =
ADDCOLUMNS(
    SUMMARIZE(Ventas, Clientes[Ciudad], Productos[Categoria]),
    "Total", [Ventas Totales])
```

**Resultado.** Una fila por cada combinación ciudad-categoría con ventas.

**Relacionadas:** [SUMMARIZECOLUMNS](#summarizecolumns) · [GROUPBY](#groupby) · [ADDCOLUMNS](#addcolumns)

[↑ volver al índice](#indice)

---

### SUMMARIZECOLUMNS

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Consulta · **Sesión:** 8, 10

**Qué es.** Agrupa y agrega en una sola función; es la que Power BI usa internamente para cada visual.

**Sintaxis**

```dax
SUMMARIZECOLUMNS(<columna_agrupar1> [, ...] [, <filtro>] [, "<nombre>", <expresión>, ...])
```

**Parámetros**

- **filtro**: tablas de filtro (por ejemplo TREATAS o FILTER).

**Cómo funciona.** Elimina automáticamente filas donde todas las expresiones son BLANK. Muy rápida.

**Cuándo no funciona**

- Históricamente no funcionaba dentro de medidas con transición de contexto; en versiones recientes sí, pero sigue siendo mejor en tablas calculadas y consultas.

**Ejemplo**

```dax
EVALUATE
SUMMARIZECOLUMNS(
    Calendario[Año], Productos[Categoria],
    "Ventas", [Ventas Totales])
```

**Resultado.** Lo mismo que vería una matriz Año × Categoría.

**Relacionadas:** [SUMMARIZE](#summarize) · [EVALUATE](#evaluate) · [TREATAS](#treatas)

[↑ volver al índice](#indice)

---

### GROUPBY

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Agrupa y agrega usando CURRENTGROUP(), sin transición de contexto.

**Sintaxis**

```dax
GROUPBY(<tabla>, <columna_agrupar1> [, ...] [, "<nombre>", <iteradorX>(CURRENTGROUP(), <expresión>)])
```

**Parámetros**

- Las agregaciones deben ser iteradores sobre CURRENTGROUP().

**Cómo funciona.** Útil para agrupar tablas virtuales (resultado de otras funciones) donde SUMMARIZE no llega.

**Cuándo no funciona**

- No acepta medidas ni CALCULATE en las agregaciones.

**Ejemplo**

```dax
Máximo por Ciudad =
GROUPBY(Ventas, Clientes[Ciudad], "Venta Máx", MAXX(CURRENTGROUP(), Ventas[Monto]))
```

**Resultado.** La venta más grande de cada ciudad.

**Relacionadas:** [SUMMARIZE](#summarize) · [CURRENTGROUP](#currentgroup)

[↑ volver al índice](#indice)

---

### CURRENTGROUP

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Dentro de GROUPBY, representa las filas del grupo actual.

**Sintaxis**

```dax
CURRENTGROUP()
```

**Parámetros**

- No tiene parámetros.

**Cómo funciona.** Se usa como tabla del iterador de agregación.

**Cuándo no funciona**

- Fuera de GROUPBY da error.

**Ejemplo**

```dax
GROUPBY(Ventas, Productos[Categoria], "Unidades", SUMX(CURRENTGROUP(), Ventas[Cantidad]))
```

**Resultado.** Unidades por categoría.

**Relacionadas:** [GROUPBY](#groupby)

[↑ volver al índice](#indice)

---

### CROSSJOIN

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Producto cartesiano - todas las combinaciones entre las filas de dos o más tablas.

**Sintaxis**

```dax
CROSSJOIN(<tabla1>, <tabla2> [, ...])
```

**Parámetros**

- Los nombres de columnas no deben repetirse.

**Cómo funciona.** Si una tabla tiene 10 filas y la otra 12, el resultado tiene 120.

**Cuándo no funciona**

- Con tablas grandes explota en tamaño.
- Columnas con el mismo nombre → error (renombrar con SELECTCOLUMNS).

**Ejemplo**

```dax
Plantilla Metas = CROSSJOIN(VALUES(Vendedores[Vendedor]), VALUES(Calendario[AñoMes]))
```

**Resultado.** Una fila por vendedor y mes para cargar metas.

**Relacionadas:** [GENERATE](#generate) · [NATURALINNERJOIN](#naturalinnerjoin)

[↑ volver al índice](#indice)

---

### UNION

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Apila tablas con la misma cantidad de columnas (como UNION ALL de SQL).

**Sintaxis**

```dax
UNION(<tabla1>, <tabla2> [, ...])
```

**Parámetros**

- Mismo número de columnas; se combinan por posición.

**Cómo funciona.** Conserva duplicados. Los nombres de columna los toma de la primera tabla.

**Cuándo no funciona**

- Si las columnas están en distinto orden, mezcla datos sin avisar.
- Para combinar archivos grandes es mejor "Anexar consultas" en Power Query.

**Ejemplo**

```dax
Ventas Total = UNION(Ventas2024, Ventas2025)
```

**Resultado.** Una sola tabla con ambos años.

**Relacionadas:** [INTERSECT](#intersect) · [EXCEPT](#except) · [DISTINCT](#distinct)

[↑ volver al índice](#indice)

---

### INTERSECT

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Filas que aparecen en ambas tablas (identificación de valores comunes).

**Sintaxis**

```dax
INTERSECT(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Mismo número de columnas.

**Cómo funciona.** Compara filas completas. El orden de los argumentos importa si hay duplicados.

**Cuándo no funciona**

- Columnas en distinto orden o con distinto tipo → no encuentra coincidencias.

**Ejemplo**

```dax
Clientes Retenidos =
VAR Este = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2025)
VAR Anterior = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2024)
RETURN COUNTROWS(INTERSECT(Este, Anterior))
```

**Resultado.** Clientes que compraron en ambos años.

**Relacionadas:** [EXCEPT](#except) · [UNION](#union)

[↑ volver al índice](#indice)

---

### EXCEPT

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Filas de la primera tabla que no están en la segunda.

**Sintaxis**

```dax
EXCEPT(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Mismo número de columnas.

**Cómo funciona.** Diferencia de conjuntos; el orden importa.

**Cuándo no funciona**

- Invertir los argumentos da un resultado totalmente distinto (nuevos vs. perdidos).

**Ejemplo**

```dax
Clientes Nuevos =
VAR Este = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2025)
VAR Anterior = CALCULATETABLE(VALUES(Ventas[IdCliente]), Calendario[Año] = 2024)
RETURN COUNTROWS(EXCEPT(Este, Anterior))
```

**Resultado.** Clientes que compraron en 2025 pero no en 2024.

**Relacionadas:** [INTERSECT](#intersect) · [UNION](#union)

[↑ volver al índice](#indice)

---

### NATURALINNERJOIN

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Une dos tablas por las columnas con el mismo nombre, conservando solo coincidencias (INNER JOIN).

**Sintaxis**

```dax
NATURALINNERJOIN(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Las columnas de unión deben tener el mismo nombre y tipo, y provenir del mismo linaje o no tener linaje.

**Cómo funciona.** Detecta automáticamente las columnas en común.

**Cuándo no funciona**

- Con dos tablas físicas del modelo sin relación, suele fallar por el linaje: usar SELECTCOLUMNS para "romper" el linaje (por ejemplo `"Id", [Id] + 0`).

**Ejemplo**

```dax
Detalle =
NATURALINNERJOIN(
    SELECTCOLUMNS(Ventas, "IdProducto", Ventas[IdProducto] + 0, "Monto", Ventas[Monto]),
    SELECTCOLUMNS(Productos, "IdProducto", Productos[IdProducto] + 0, "Categoria", Productos[Categoria]))
```

**Resultado.** Tabla de ventas con la categoría, solo para productos existentes.

**Relacionadas:** [NATURALLEFTOUTERJOIN](#naturalleftouterjoin) · [SELECTCOLUMNS](#selectcolumns)

[↑ volver al índice](#indice)

---

### NATURALLEFTOUTERJOIN

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Une dos tablas conservando todas las filas de la izquierda (LEFT JOIN).

**Sintaxis**

```dax
NATURALLEFTOUTERJOIN(<tabla_izq>, <tabla_der>)
```

**Parámetros**

- Igual que NATURALINNERJOIN.

**Cómo funciona.** Las filas sin pareja quedan con BLANK en las columnas de la derecha.

**Cuándo no funciona**

- Mismo problema de linaje que NATURALINNERJOIN.

**Ejemplo**

```dax
Ventas Con Categoría =
NATURALLEFTOUTERJOIN(
    SELECTCOLUMNS(Ventas, "IdProducto", Ventas[IdProducto] + 0, "Monto", Ventas[Monto]),
    SELECTCOLUMNS(Productos, "IdProducto", Productos[IdProducto] + 0, "Categoria", Productos[Categoria]))
```

**Resultado.** Todas las ventas, con categoría vacía si el producto no existe.

**Relacionadas:** [NATURALINNERJOIN](#naturalinnerjoin)

[↑ volver al índice](#indice)

---

### GENERATE

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 8

**Qué es.** Para cada fila de la tabla 1, evalúa la tabla 2 y combina los resultados (como CROSS APPLY).

**Sintaxis**

```dax
GENERATE(<tabla1>, <tabla2_expr>)
```

**Parámetros**

- **tabla2_expr**: se evalúa en el contexto de cada fila de tabla1.

**Cómo funciona.** Útil para "top N por grupo" o expandir rangos de fechas.

**Cuándo no funciona**

- Las filas de tabla1 cuya tabla2 queda vacía desaparecen (para conservarlas usar GENERATEALL).

**Ejemplo**

```dax
Top 3 por Categoría =
GENERATE(
    VALUES(Productos[Categoria]),
    TOPN(3, CALCULATETABLE(VALUES(Productos[Producto])), [Ventas Totales]))
```

**Resultado.** Los 3 productos más vendidos de cada categoría.

**Relacionadas:** [GENERATEALL](#generateall) · [TOPN](#topn) · [CROSSJOIN](#crossjoin)

[↑ volver al índice](#indice)

---

### GENERATEALL

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** Complementaria

**Qué es.** Igual que GENERATE, pero conserva las filas de tabla1 aunque tabla2 quede vacía.

**Sintaxis**

```dax
GENERATEALL(<tabla1>, <tabla2_expr>)
```

**Parámetros**

- Igual que GENERATE.

**Cómo funciona.** Equivale a OUTER APPLY.

**Cuándo no funciona**

- Puede generar muchas filas con vacíos.

**Ejemplo**

```dax
Todas Categorías Top = GENERATEALL(VALUES(Productos[Categoria]), TOPN(1, CALCULATETABLE(VALUES(Productos[Producto])), [Ventas Totales]))
```

**Resultado.** Cada categoría con su producto top (o vacío).

**Relacionadas:** [GENERATE](#generate)

[↑ volver al índice](#indice)

---

### GENERATESERIES

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Medida · **Sesión:** 6, 8

**Qué es.** Crea una tabla de una columna [Value] con una serie numérica.

**Sintaxis**

```dax
GENERATESERIES(<inicio>, <fin> [, <incremento>])
```

**Parámetros**

- **incremento**: por defecto 1; puede ser decimal.

**Cómo funciona.** Base de parámetros "¿Y si...?", tablas de amortización y secuencias.

**Cuándo no funciona**

- Incremento ≤ 0 → error. Si inicio > fin devuelve tabla vacía.

**Ejemplo**

```dax
Tabla Amortización =
ADDCOLUMNS(
    GENERATESERIES(1, 24),
    "Cuota",   -PMT(0.015, 24, 10000000),
    "Interés", -IPMT(0.015, [Value], 24, 10000000),
    "Capital", -PPMT(0.015, [Value], 24, 10000000))
```

**Resultado.** Tabla de amortización de 24 cuotas.

**Relacionadas:** [ADDCOLUMNS](#addcolumns) · [PMT](#pmt) · [CALENDAR](#calendar)

[↑ volver al índice](#indice)

---

### DATATABLE

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** 8

**Qué es.** Crea una tabla escrita a mano, con nombres y tipos de columna.

**Sintaxis**

```dax
DATATABLE("<col1>", <TIPO1>, "<col2>", <TIPO2>, { {v1, v2}, {v3, v4} })
```

**Parámetros**

- **TIPO**: `INTEGER`, `DOUBLE`, `STRING`, `BOOLEAN`, `CURRENCY`, `DATETIME`.
- Los valores deben ser constantes.

**Cómo funciona.** Para tablas de parámetros, metas o rangos pequeños.

**Cuándo no funciona**

- No acepta expresiones (como TODAY()), solo constantes.

**Ejemplo**

```dax
Rangos Edad =
DATATABLE("Rango", STRING, "Min", INTEGER, "Max", INTEGER,
    { {"18-25", 18, 25}, {"26-40", 26, 40}, {"41+", 41, 120} })
```

**Resultado.** Tabla de segmentación por edad.

**Relacionadas:** [Constructor de tabla { }](#constructor-de-tabla--) · [ROW](#row)

[↑ volver al índice](#indice)

---

### ROW

`Manipulación de tablas` · **Nivel:** Básico · **Devuelve:** Tabla · **Se usa en:** Tabla calculada, Consulta · **Sesión:** 8, 10

**Qué es.** Crea una tabla de una sola fila con las columnas indicadas.

**Sintaxis**

```dax
ROW("<nombre1>", <expresión1> [, "<nombre2>", <expresión2>, ...])
```

**Parámetros**

- **expresión**: escalares (pueden ser medidas).

**Cómo funciona.** Muy usada en DAX Studio para probar medidas.

**Cuándo no funciona**

- Las expresiones deben devolver un solo valor.

**Ejemplo**

```dax
EVALUATE ROW("Ventas", [Ventas Totales], "Clientes", [Clientes Activos])
```

**Resultado.** Una fila con los dos indicadores.

**Relacionadas:** [EVALUATE](#evaluate) · [DATATABLE](#datatable)

[↑ volver al índice](#indice)

---

### TOPN

`Manipulación de tablas` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Medida, Tabla calculada · **Sesión:** 3, 8, 10

**Qué es.** Devuelve las primeras N filas de una tabla según una expresión.

**Sintaxis**

```dax
TOPN(<n>, <tabla>, <orden_expr1> [, <ASC|DESC> [, ...]])
```

**Parámetros**

- **orden**: DESC (por defecto) para los mayores.

**Cómo funciona.** Si hay empates en el puesto N, devuelve todas las filas empatadas (puede dar más de N).

**Cuándo no funciona**

- Devuelve una tabla, no ordena el visual: el orden visible lo define el visual.

**Ejemplo**

```dax
Ventas Top 5 Productos =
CALCULATE([Ventas Totales], TOPN(5, ALL(Productos[Producto]), [Ventas Totales]))
```

**Resultado.** Ventas sumadas de los 5 productos más vendidos.

**Relacionadas:** [RANKX](#rankx) · [GENERATE](#generate) · [CONCATENATEX](#concatenatex)

[↑ volver al índice](#indice)

---

### ADDMISSINGITEMS

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Consulta · **Sesión:** Complementaria

**Qué es.** Agrega a un resultado agrupado las combinaciones sin datos (para mostrar ceros o vacíos).

**Sintaxis**

```dax
ADDMISSINGITEMS(<columna1> [, ...], <tabla_resumen>, <columna_agrupar1> [, ...])
```

**Parámetros**

- **tabla_resumen**: resultado de SUMMARIZECOLUMNS u otra agrupación.

**Cómo funciona.** La usa Power BI cuando se activa "Mostrar elementos sin datos".

**Cuándo no funciona**

- Rara vez se necesita escribirla a mano.

**Ejemplo**

```dax
EVALUATE
ADDMISSINGITEMS(Productos[Categoria],
    SUMMARIZECOLUMNS(Productos[Categoria], "V", [Ventas Totales]),
    Productos[Categoria])
```

**Resultado.** Todas las categorías, incluso sin ventas.

**Relacionadas:** [SUMMARIZECOLUMNS](#summarizecolumns)

[↑ volver al índice](#indice)

---

### FILTERS

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Medida · **Sesión:** Complementaria

**Qué es.** Devuelve los valores filtrados directamente en una columna.

**Sintaxis**

```dax
FILTERS(<columna>)
```

**Parámetros**

- **columna**: columna a inspeccionar.

**Cómo funciona.** Similar a VALUES, pero solo refleja filtros directos (no cruzados).

**Cuándo no funciona**

- Si no hay filtro directo devuelve todos los valores.

**Ejemplo**

```dax
Filtros Ciudad = CONCATENATEX(FILTERS(Clientes[Ciudad]), Clientes[Ciudad], ", ")
```

**Resultado.** Lista de ciudades seleccionadas en el segmentador.

**Relacionadas:** [VALUES](#values) · [ISFILTERED](#isfiltered)

[↑ volver al índice](#indice)

---

### SUBSTITUTEWITHINDEX

`Manipulación de tablas` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Tabla calculada · **Sesión:** Complementaria

**Qué es.** Reemplaza columnas comunes entre dos tablas por un índice numérico.

**Sintaxis**

```dax
SUBSTITUTEWITHINDEX(<tabla>, "<nombre_índice>", <tabla_índices>, <orden_expr> [, <ASC|DESC>])
```

**Parámetros**

- **tabla_índices**: tabla con los valores a indexar.

**Cómo funciona.** Útil para preparar matrices o datos para gráficos personalizados.

**Cuándo no funciona**

- Las columnas comunes deben tener el mismo nombre.

**Ejemplo**

```dax
SUBSTITUTEWITHINDEX(Ventas, "IdxCat", VALUES(Productos[Categoria]), Productos[Categoria], ASC)
```

**Resultado.** Ventas con un índice numérico de categoría.

**Relacionadas:** [GENERATESERIES](#generateseries)

[↑ volver al índice](#indice)

---


## Funciones de ventana

Funciones modernas para moverse entre filas ordenadas - fila anterior, siguiente, ventana móvil, numeración y ranking - con particiones, como las funciones de ventana de SQL.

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

**Relacionadas:** [WINDOW](#window) · [INDEX](#index) · [DATEADD](#dateadd) · [ORDERBY](#orderby)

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

**Relacionadas:** [OFFSET](#offset) · [DATESINPERIOD](#datesinperiod) · [TOTALYTD](#totalytd)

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

**Relacionadas:** [OFFSET](#offset) · [TOPN](#topn) · [MAXX](#maxx)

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

**Relacionadas:** [RANKX](#rankx) · [ROWNUMBER](#rownumber)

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


## Cálculos visuales

Funciones que solo existen dentro de un cálculo visual (botón "Nuevo cálculo" en un visual). Operan sobre la cuadrícula del visual, no sobre el modelo, y simplifican acumulados, promedios móviles y comparaciones.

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

**Relacionadas:** [MOVINGAVERAGE](#movingaverage) · [TOTALYTD](#totalytd) · [WINDOW](#window)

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

**Relacionadas:** [RUNNINGSUM](#runningsum) · [DATESINPERIOD](#datesinperiod)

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

**Relacionadas:** [NEXT](#next) · [OFFSET](#offset)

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

**Relacionadas:** [COLLAPSEALL](#collapseall) · [EXPAND](#expand) · [ISINSCOPE](#isinscope)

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

**Relacionadas:** [LOOKUPVALUE](#lookupvalue)

[↑ volver al índice](#indice)

---


## Consultas DAX (DAX Studio y vista de consultas)

Instrucciones para escribir consultas que devuelven tablas, probar medidas y analizar el modelo desde DAX Studio o la vista de consultas DAX de Power BI Desktop.

### EVALUATE

`Consultas DAX (DAX Studio y vista de consultas)` · **Nivel:** Intermedio · **Devuelve:** Tabla · **Se usa en:** Consulta · **Sesión:** 10

**Qué es.** Instrucción que ejecuta una expresión de tabla y muestra el resultado.

**Sintaxis**

```dax
EVALUATE <expresión_de_tabla>
```

**Parámetros**

- **expresión_de_tabla**: cualquier tabla (nombre de tabla, FILTER, SUMMARIZECOLUMNS, ROW, { }...).

**Cómo funciona.** Es el punto de partida de toda consulta. Se pueden poner varios EVALUATE en la misma consulta.

**Cuándo no funciona**

- Si la expresión devuelve un escalar, error: envolver en { } o ROW().

**Ejemplo**

```dax
EVALUATE
TOPN(10, Productos, [Ventas Totales], DESC)

EVALUATE { [Ventas Totales] }
```

**Resultado.** Los 10 productos más vendidos; y el total como tabla de una celda.

**Relacionadas:** [DEFINE](#define) · [ORDER BY](#order-by) · [SUMMARIZECOLUMNS](#summarizecolumns) · [ROW](#row)

[↑ volver al índice](#indice)

---

### DEFINE

`Consultas DAX (DAX Studio y vista de consultas)` · **Nivel:** Intermedio · **Devuelve:** Concepto · **Se usa en:** Consulta · **Sesión:** 10

**Qué es.** Bloque para declarar medidas, variables, tablas, columnas o funciones que existen solo durante la consulta.

**Sintaxis**

```dax
DEFINE
    MEASURE <Tabla>[<Nombre>] = <expresión>
    VAR <nombre> = <expresión>
    TABLE <Nombre> = <expresión_tabla>
    COLUMN <Tabla>[<Nombre>] = <expresión>
    FUNCTION <Nombre> = (<parámetros>) => <expresión>
EVALUATE ...
```

**Parámetros**

- Las definiciones van antes del primer EVALUATE.

**Cómo funciona.** Permite probar una medida nueva sin modificar el modelo. En la vista de consultas DAX existe la opción "Actualizar modelo" para pasar las medidas definidas al modelo.

**Cuándo no funciona**

- Si la medida ya existe en el modelo, la definición de la consulta la reemplaza solo durante la consulta (útil para comparar versiones).

**Ejemplo**

```dax
DEFINE
    MEASURE Ventas[Ticket Promedio] = DIVIDE([Ventas Totales], DISTINCTCOUNT(Ventas[IdVenta]))
EVALUATE
SUMMARIZECOLUMNS(Clientes[Ciudad], "Ticket", [Ticket Promedio])
```

**Resultado.** Ticket promedio por ciudad, sin tocar el modelo.

**Relacionadas:** [EVALUATE](#evaluate) · [FUNCTION (funciones definidas por el usuario)](#function-funciones-definidas-por-el-usuario)

[↑ volver al índice](#indice)

---

### ORDER BY

`Consultas DAX (DAX Studio y vista de consultas)` · **Nivel:** Básico · **Devuelve:** Concepto · **Se usa en:** Consulta · **Sesión:** 10

**Qué es.** Ordena el resultado de un EVALUATE.

**Sintaxis**

```dax
EVALUATE <tabla>
ORDER BY <expresión1> [ASC|DESC] [, <expresión2> [ASC|DESC]]
```

**Parámetros**

- **expresión**: columna del resultado.

**Cómo funciona.** Igual que en SQL.

**Cuándo no funciona**

- Solo se puede ordenar por columnas que estén en el resultado.

**Ejemplo**

```dax
EVALUATE
SUMMARIZECOLUMNS(Productos[Categoria], "Ventas", [Ventas Totales])
ORDER BY [Ventas] DESC
```

**Resultado.** Categorías de mayor a menor venta.

**Relacionadas:** [EVALUATE](#evaluate) · [START AT](#start-at)

[↑ volver al índice](#indice)

---

### START AT

`Consultas DAX (DAX Studio y vista de consultas)` · **Nivel:** Intermedio · **Devuelve:** Concepto · **Se usa en:** Consulta · **Sesión:** Complementaria

**Qué es.** Indica desde qué valor empieza el resultado ordenado (paginación).

**Sintaxis**

```dax
ORDER BY <columna> START AT <valor>
```

**Parámetros**

- **valor**: uno por cada columna de ORDER BY.

**Cómo funciona.** Útil para paginar resultados grandes.

**Cuándo no funciona**

- Requiere ORDER BY.

**Ejemplo**

```dax
EVALUATE Clientes
ORDER BY Clientes[Cliente] START AT "M"
```

**Resultado.** Clientes desde la letra M.

**Relacionadas:** [ORDER BY](#order-by)

[↑ volver al índice](#indice)

---

### INFO.VIEW.MEASURES

`Consultas DAX (DAX Studio y vista de consultas)` · **Nivel:** Avanzado · **Devuelve:** Tabla · **Se usa en:** Consulta · **Sesión:** 10

**Qué es.** Lista todas las medidas del modelo con su expresión, tabla, formato y descripción.

**Sintaxis**

```dax
INFO.VIEW.MEASURES()
```

**Parámetros**

- No tiene parámetros. Existen también INFO.VIEW.TABLES(), INFO.VIEW.COLUMNS() e INFO.VIEW.RELATIONSHIPS().

**Cómo funciona.** Documenta el modelo automáticamente; el resultado se puede copiar a Excel.

**Cuándo no funciona**

- Las funciones INFO.* (sin VIEW) exigen permisos de administrador del modelo y no sirven en tablas calculadas; las INFO.VIEW.* sí. En versiones antiguas de Power BI Desktop no existen.

**Ejemplo**

```dax
EVALUATE
SELECTCOLUMNS(INFO.VIEW.MEASURES(), "Medida", [Name], "Tabla", [Table], "Fórmula", [Expression])
```

**Resultado.** Diccionario de medidas del modelo.

**Relacionadas:** [EVALUATE](#evaluate)

[↑ volver al índice](#indice)

---

### EVALUATEANDLOG

`Consultas DAX (DAX Studio y vista de consultas)` · **Nivel:** Avanzado · **Devuelve:** Escalar o Tabla · **Se usa en:** Medida, Depuración · **Sesión:** 10

**Qué es.** Devuelve el mismo resultado de la expresión, y además registra los valores intermedios para depurar.

**Sintaxis**

```dax
EVALUATEANDLOG(<expresión> [, "<etiqueta>"] [, <máx_filas>])
```

**Parámetros**

- **etiqueta**: nombre para identificar el registro.

**Cómo funciona.** Los registros se ven con DAX Debug Output o con el seguimiento (trace) en DAX Studio.

**Cuándo no funciona**

- Solo registra en Power BI Desktop; quitarla antes de publicar porque afecta el rendimiento.

**Ejemplo**

```dax
Margen Debug = EVALUATEANDLOG([Ventas Totales] - [Costo Total], "margen")
```

**Resultado.** Mismo margen, con un registro de cómo se calculó en cada celda.

**Relacionadas:** [VAR / RETURN](#var--return)

[↑ volver al índice](#indice)

---


## Jerarquías padre-hijo

Para tablas donde cada fila apunta a su "padre" (organigramas, plan de cuentas contable, categorías anidadas).

### PATH

`Jerarquías padre-hijo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve la ruta completa desde la raíz hasta la fila, como texto separado por barras.

**Sintaxis**

```dax
PATH(<columna_id>, <columna_id_padre>)
```

**Parámetros**

- **columna_id**: llave de la fila.
- **columna_id_padre**: llave del padre (vacía en la raíz).

**Cómo funciona.** Recorre la jerarquía hacia arriba y arma una cadena como "1|4|12".

**Cuándo no funciona**

- Si hay ciclos (A es padre de B y B de A) o ids repetidos, error.

**Ejemplo**

```dax
Ruta = PATH(Cuentas[IdCuenta], Cuentas[IdPadre])
```

**Resultado.** Devuelve "1|11|1105" para la cuenta Caja.

**Relacionadas:** [PATHITEM](#pathitem) · [PATHLENGTH](#pathlength) · [PATHCONTAINS](#pathcontains)

[↑ volver al índice](#indice)

---

### PATHITEM

`Jerarquías padre-hijo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Devuelve el elemento en una posición de la ruta.

**Sintaxis**

```dax
PATHITEM(<ruta>, <posición> [, <tipo>])
```

**Parámetros**

- **tipo**: 0 = texto (por defecto), 1 = entero.

**Cómo funciona.** Con LOOKUPVALUE se arman columnas Nivel 1, Nivel 2, Nivel 3 para una jerarquía navegable.

**Cuándo no funciona**

- Si la posición no existe, devuelve BLANK.

**Ejemplo**

```dax
Nivel 1 =
LOOKUPVALUE(Cuentas[Nombre], Cuentas[IdCuenta], PATHITEM(Cuentas[Ruta], 1, 1))
```

**Resultado.** Nombre de la cuenta raíz (por ejemplo "Activo").

**Relacionadas:** [PATH](#path) · [PATHITEMREVERSE](#pathitemreverse) · [LOOKUPVALUE](#lookupvalue)

[↑ volver al índice](#indice)

---

### PATHITEMREVERSE

`Jerarquías padre-hijo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Igual que PATHITEM, contando desde el final.

**Sintaxis**

```dax
PATHITEMREVERSE(<ruta>, <posición> [, <tipo>])
```

**Parámetros**

- **posición**: 1 = la propia fila, 2 = su padre.

**Cómo funciona.** Obtiene el padre inmediato.

**Cuándo no funciona**

- Posición inexistente → BLANK.

**Ejemplo**

```dax
Padre = PATHITEMREVERSE(Cuentas[Ruta], 2)
```

**Resultado.** Id del padre directo.

**Relacionadas:** [PATHITEM](#pathitem)

[↑ volver al índice](#indice)

---

### PATHLENGTH

`Jerarquías padre-hijo` · **Nivel:** Avanzado · **Devuelve:** Escalar · **Se usa en:** Columna calculada · **Sesión:** Complementaria

**Qué es.** Número de niveles de la ruta.

**Sintaxis**

```dax
PATHLENGTH(<ruta>)
```

**Parámetros**

- **ruta**: resultado de PATH.

**Cómo funciona.** Indica la profundidad de cada fila.

**Cuándo no funciona**

- Sin casos comunes.

**Ejemplo**

```dax
Profundidad = PATHLENGTH(Cuentas[Ruta])
```

**Resultado.** 3 para una subcuenta.

**Relacionadas:** [PATH](#path)

[↑ volver al índice](#indice)

---

### PATHCONTAINS

`Jerarquías padre-hijo` · **Nivel:** Avanzado · **Devuelve:** Booleano · **Se usa en:** Columna calculada, Seguridad RLS · **Sesión:** Complementaria

**Qué es.** VERDADERO si un elemento está en la ruta.

**Sintaxis**

```dax
PATHCONTAINS(<ruta>, <elemento>)
```

**Parámetros**

- **elemento**: id a buscar.

**Cómo funciona.** Base de la seguridad jerárquica (un jefe ve a todo su equipo).

**Cuándo no funciona**

- El tipo del elemento debe coincidir con el de la ruta (texto).

**Ejemplo**

```dax
-- Filtro de rol en Empleados
PATHCONTAINS(Empleados[Ruta], LOOKUPVALUE(Empleados[IdEmpleado], Empleados[Correo], USERPRINCIPALNAME()))
```

**Resultado.** Cada jefe ve su fila y la de todos sus subordinados.

**Relacionadas:** [PATH](#path) · [USERPRINCIPALNAME](#userprincipalname)

[↑ volver al índice](#indice)

---
