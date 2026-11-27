# Fundamentos y sintaxis

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Las piezas del lenguaje que no son funciones en sí, pero sin las cuales ninguna fórmula funciona: medidas vs. columnas, variables, operadores, comentarios, BLANK y funciones definidas por el usuario.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [Medida vs. Columna calculada](#medida-vs-columna-calculada) | Las dos formas principales de escribir DAX en el modelo. Una medida se calcula en el momento en que se usa en un visual (contexto de filtro); una columna calculada se calcula fila por fila al actualizar el modelo y se guarda en la tabla (contexto de fila). | Básico | 1 |
| [VAR / RETURN](#var--return) | Palabras clave para declarar variables dentro de una fórmula. Hacen el código más legible, evitan repetir cálculos y "congelan" un valor en el contexto donde se declaró. | Básico | 2, 10 |
| [Operadores DAX](#operadores-dax) | Símbolos para operar valores: aritméticos, de comparación, de texto y lógicos. | Básico | 1, 2 |
| [Comentarios](#comentarios) | Texto dentro de la fórmula que DAX ignora; sirve para documentar el porqué de un cálculo. | Básico | 2 |
| [BLANK](#blank) | Devuelve un valor vacío (equivalente a NULL en SQL). Es la forma correcta de "no mostrar nada". | Básico | 2, 3 |
| [Constructor de tabla { }](#constructor-de-tabla--) | Forma abreviada de escribir una tabla a mano dentro de una fórmula, con llaves. | Intermedio | 8 |
| [FUNCTION (funciones definidas por el usuario)](#function-funciones-definidas-por-el-usuario) | Permite crear funciones DAX propias, con parámetros, para reutilizar lógica en todo el modelo. Están disponibles de forma general en Power BI desde la versión de junio de 2026. | Avanzado | 10 |

## Fichas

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

**Relacionadas:** [SUM](01-agregacion.md#sum) · [SUMX](08-iteradores.md#sumx) · [CALCULATE](02-filtro.md#calculate)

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

**Relacionadas:** [CALCULATE](02-filtro.md#calculate) · [DIVIDE](06-matematicas.md#divide) · [SAMEPERIODLASTYEAR](10-inteligencia-tiempo.md#sameperiodlastyear)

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

**Relacionadas:** [AND](04-logicas.md#and) · [OR](04-logicas.md#or) · [NOT](04-logicas.md#not) · [DIVIDE](06-matematicas.md#divide) · `IN`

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

**Relacionadas:** [ISBLANK](05-informacion.md#isblank) · [COALESCE](04-logicas.md#coalesce) · [IF](04-logicas.md#if)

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

**Relacionadas:** [DATATABLE](13-tablas.md#datatable) · `IN` · [TREATAS](07-relaciones.md#treatas) · [SELECTCOLUMNS](13-tablas.md#selectcolumns)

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

**Relacionadas:** [VAR / RETURN](#var--return) · [EVALUATE](16-consultas.md#evaluate) · [DEFINE](16-consultas.md#define)

[↑ volver al índice](#indice)

---

