# Información

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Preguntan algo sobre un valor o sobre el contexto (¿está vacío?, ¿es número?, ¿qué nivel de la jerarquía estoy viendo?) y devuelven VERDADERO/FALSO o un dato del entorno.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [ISBLANK](#isblank) | VERDADERO si el valor está vacío. | Básico | 2, 3 |
| [ISERROR](#iserror) | VERDADERO si la expresión produce error. | Básico | Complementaria |
| [ISNUMBER](#isnumber) | VERDADERO si el valor es numérico. | Básico | Complementaria |
| [ISTEXT](#istext) | VERDADERO si el valor es texto. | Básico | Complementaria |
| [ISNONTEXT](#isnontext) | VERDADERO si el valor no es texto (incluye BLANK). | Básico | Complementaria |
| [ISLOGICAL](#islogical) | VERDADERO si el valor es VERDADERO o FALSO. | Básico | Complementaria |
| [ISINSCOPE](#isinscope) | VERDADERO si la columna es el nivel actual de agrupación en el visual (por ejemplo, en una matriz). | Avanzado | 3 |
| [CONTAINS](#contains) | VERDADERO si en una tabla existe al menos una fila con los valores indicados. | Intermedio | Complementaria |
| [CONTAINSROW](#containsrow) | VERDADERO si una fila (tupla de valores) existe en una tabla. Es lo que hace el operador IN. | Intermedio | Complementaria |
| [USERPRINCIPALNAME](#userprincipalname) | Devuelve el correo del usuario que está viendo el informe. | Avanzado | Complementaria |
| [USERNAME](#username) | Devuelve el nombre del usuario actual (en Desktop, DOMINIO\usuario; en el servicio, el correo). | Avanzado | Complementaria |
| [ISEMPTY](#isempty) | VERDADERO si una tabla (física o virtual) no tiene filas. | Intermedio | 8 |

## Fichas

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

**Relacionadas:** [BLANK](00-fundamentos.md#blank) · [COALESCE](04-logicas.md#coalesce)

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

**Relacionadas:** [IFERROR](04-logicas.md#iferror)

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

**Relacionadas:** [ISTEXT](#istext) · [VALUE](03-texto.md#value)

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

**Relacionadas:** [HASONEVALUE](02-filtro.md#hasonevalue) · [ISFILTERED](02-filtro.md#isfiltered)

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

**Relacionadas:** [CONTAINS](#contains) · [Operadores DAX](00-fundamentos.md#operadores-dax)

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

**Relacionadas:** [USERNAME](#username) · [LOOKUPVALUE](02-filtro.md#lookupvalue)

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

**Relacionadas:** [COUNTROWS](01-agregacion.md#countrows) · [RELATEDTABLE](07-relaciones.md#relatedtable)

[↑ volver al índice](#indice)

---

