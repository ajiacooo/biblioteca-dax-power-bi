# Filtro y contexto

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Las funciones que controlan qué filas "ve" una medida. CALCULATE es el centro: todas las demás sirven para agregar, quitar o leer filtros.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [CALCULATE](#calculate) | Evalúa una expresión en un contexto de filtro modificado. Es la función más importante de DAX. | Intermedio | 2, 3, 4, 5 |
| [CALCULATETABLE](#calculatetable) | Igual que CALCULATE pero devuelve una tabla filtrada en lugar de un número. | Intermedio | 3, 8 |
| [FILTER](#filter) | Devuelve las filas de una tabla que cumplen una condición. Es un iterador. | Intermedio | 2, 3, 8, 10 |
| [ALL](#all) | Quita los filtros de una tabla o de columnas específicas. También devuelve todas sus filas o valores. | Intermedio | 2, 3 |
| [ALLEXCEPT](#allexcept) | Quita todos los filtros de una tabla excepto los de las columnas indicadas. | Intermedio | 3 |
| [ALLSELECTED](#allselected) | Quita los filtros del propio visual, pero respeta los que vienen de fuera (segmentadores, filtros de página). | Avanzado | 3 |
| [REMOVEFILTERS](#removefilters) | Quita filtros dentro de CALCULATE. Es la forma explícita y legible de ALL como modificador. | Intermedio | 2, 3 |
| [KEEPFILTERS](#keepfilters) | Hace que un filtro de CALCULATE se sume (intersección) al filtro existente en lugar de reemplazarlo. | Avanzado | 3 |
| [VALUES](#values) | Devuelve los valores distintos visibles de una columna (o las filas visibles de una tabla). | Intermedio | 2, 3, 8 |
| [DISTINCT](#distinct) | Devuelve los valores únicos de una columna o tabla, sin agregar la fila en blanco de integridad referencial. | Intermedio | 2, 8 |
| [SELECTEDVALUE](#selectedvalue) | Devuelve el valor de una columna cuando hay exactamente uno seleccionado; si no, un valor alterno. | Intermedio | 2, 3, 6 |
| [HASONEVALUE](#hasonevalue) | VERDADERO si la columna tiene exactamente un valor visible en el contexto. | Intermedio | 3 |
| [HASONEFILTER](#hasonefilter) | VERDADERO si la columna tiene exactamente un valor filtrado directamente. | Avanzado | Complementaria |
| [ISFILTERED](#isfiltered) | VERDADERO si una columna o tabla tiene un filtro directo. | Intermedio | 3 |
| [ISCROSSFILTERED](#iscrossfiltered) | VERDADERO si una columna o tabla está filtrada directa o indirectamente (por relación). | Avanzado | Complementaria |
| [EARLIER](#earlier) | Devuelve el valor de una columna en un contexto de fila "exterior" (anterior). Hoy se reemplaza casi siempre con VAR. | Avanzado | 3 |
| [EARLIEST](#earliest) | Igual que EARLIER, pero toma el contexto de fila más externo. | Avanzado | Complementaria |
| [LOOKUPVALUE](#lookupvalue) | Busca un valor en otra tabla según una o varias condiciones, como un BUSCARV, sin necesitar relación. | Intermedio | 3, 8 |
| [ALLNOBLANKROW](#allnoblankrow) | Como ALL, pero sin la fila en blanco que DAX agrega por relaciones rotas. | Avanzado | Complementaria |
| [SELECTEDMEASURE](#selectedmeasure) | En grupos de cálculo, representa "la medida que el usuario puso en el visual". | Avanzado | 10 |

## Fichas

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

**Relacionadas:** [CALCULATE](#calculate) · [ALL](#all) · [VALUES](#values) · [COUNTROWS](01-agregacion.md#countrows)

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

**Relacionadas:** [VALUES](#values) · [SUMMARIZE](13-tablas.md#summarize)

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

**Relacionadas:** [SELECTEDVALUE](#selectedvalue) · [ISINSCOPE](05-informacion.md#isinscope) · [ISFILTERED](#isfiltered)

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

**Relacionadas:** [ISCROSSFILTERED](#iscrossfiltered) · [HASONEFILTER](#hasonefilter) · [ISINSCOPE](05-informacion.md#isinscope)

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

**Relacionadas:** [VAR / RETURN](00-fundamentos.md#var--return) · [RANKX](08-iteradores.md#rankx) · [EARLIEST](#earliest)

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

**Relacionadas:** [EARLIER](#earlier) · [VAR / RETURN](00-fundamentos.md#var--return)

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

**Relacionadas:** [RELATED](07-relaciones.md#related) · [TREATAS](07-relaciones.md#treatas)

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

**Relacionadas:** [CALCULATE](#calculate) · [DATESYTD](10-inteligencia-tiempo.md#datesytd)

[↑ volver al índice](#indice)

---

