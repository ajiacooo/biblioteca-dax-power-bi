# Consultas DAX (DAX Studio y vista de consultas)

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Instrucciones para escribir consultas que devuelven tablas, probar medidas y analizar el modelo desde DAX Studio o la vista de consultas DAX de Power BI Desktop.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [EVALUATE](#evaluate) | Instrucción que ejecuta una expresión de tabla y muestra el resultado. | Intermedio | 10 |
| [DEFINE](#define) | Bloque para declarar medidas, variables, tablas, columnas o funciones que existen solo durante la consulta. | Intermedio | 10 |
| [ORDER BY](#order-by) | Ordena el resultado de un EVALUATE. | Básico | 10 |
| [START AT](#start-at) | Indica desde qué valor empieza el resultado ordenado (paginación). | Intermedio | Complementaria |
| [INFO.VIEW.MEASURES](#infoviewmeasures) | Lista todas las medidas del modelo con su expresión, tabla, formato y descripción. | Avanzado | 10 |
| [EVALUATEANDLOG](#evaluateandlog) | Devuelve el mismo resultado de la expresión, y además registra los valores intermedios para depurar. | Avanzado | 10 |

## Fichas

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

**Relacionadas:** [DEFINE](#define) · [ORDER BY](#order-by) · [SUMMARIZECOLUMNS](13-tablas.md#summarizecolumns) · [ROW](13-tablas.md#row)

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

**Relacionadas:** [EVALUATE](#evaluate) · [FUNCTION (funciones definidas por el usuario)](00-fundamentos.md#function-funciones-definidas-por-el-usuario)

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

**Relacionadas:** [VAR / RETURN](00-fundamentos.md#var--return)

[↑ volver al índice](#indice)

---

