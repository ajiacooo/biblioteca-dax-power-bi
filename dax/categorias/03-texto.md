# Texto

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Para limpiar, cortar, unir y dar formato a cadenas. Muy usadas en columnas calculadas, títulos dinámicos y etiquetas.

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [CONCATENATE](#concatenate) | Une dos textos en uno. | Básico | 2 |
| [CONCATENATEX](#concatenatex) | Recorre una tabla y une en un solo texto el resultado de una expresión por fila, con un separador. | Intermedio | 2, 3 |
| [LEFT](#left) | Toma los primeros caracteres de un texto. | Básico | 2 |
| [RIGHT](#right) | Toma los últimos caracteres de un texto. | Básico | 2 |
| [MID](#mid) | Extrae un fragmento de texto desde una posición dada. | Básico | 2 |
| [LEN](#len) | Cuenta cuántos caracteres tiene un texto. | Básico | 2 |
| [UPPER](#upper) | Convierte un texto a mayúsculas. | Básico | 2 |
| [LOWER](#lower) | Convierte un texto a minúsculas. | Básico | 2 |
| [TRIM](#trim) | Quita espacios al inicio y al final, y deja un solo espacio entre palabras. | Básico | 2 |
| [SUBSTITUTE](#substitute) | Reemplaza un texto por otro dentro de una cadena. | Básico | 2 |
| [REPLACE](#replace) | Reemplaza caracteres según su posición. | Intermedio | Complementaria |
| [SEARCH](#search) | Devuelve la posición donde empieza un texto dentro de otro, sin distinguir mayúsculas. | Intermedio | 2 |
| [FIND](#find) | Como SEARCH pero distingue mayúsculas y no acepta comodines. | Intermedio | Complementaria |
| [FORMAT](#format) | Convierte un número o fecha en texto con el formato indicado. | Intermedio | 2, 4 |
| [VALUE](#value) | Convierte un texto que representa un número en número. | Básico | 2 |
| [REPT](#rept) | Repite un texto un número de veces. | Básico | Complementaria |
| [UNICHAR](#unichar) | Devuelve el carácter Unicode de un código numérico (flechas, íconos, emojis). | Intermedio | Complementaria |
| [EXACT](#exact) | Compara dos textos distinguiendo mayúsculas. | Básico | Complementaria |
| [FIXED](#fixed) | Redondea un número y lo devuelve como texto, con o sin separador de miles. | Básico | Complementaria |
| [COMBINEVALUES](#combinevalues) | Une varios textos con un separador; pensada para crear llaves compuestas de relaciones. | Avanzado | 3 |
| [CONTAINSSTRING](#containsstring) | VERDADERO si un texto contiene otro (no distingue mayúsculas). | Intermedio | 2 |
| [CONTAINSSTRINGEXACT](#containsstringexact) | Igual que CONTAINSSTRING pero distingue mayúsculas. | Intermedio | Complementaria |

## Fichas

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

**Relacionadas:** [CONCATENATE](#concatenate) · [VALUES](02-filtro.md#values) · [TOPN](13-tablas.md#topn)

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

**Relacionadas:** [FIXED](#fixed) · [VALUE](#value) · [CALENDAR](09-fecha-hora.md#calendar)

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

**Relacionadas:** [FORMAT](#format) · [IFERROR](04-logicas.md#iferror)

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

**Relacionadas:** [REPT](#rept) · [IF](04-logicas.md#if)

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

**Relacionadas:** [FORMAT](#format) · [ROUND](06-matematicas.md#round)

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

**Relacionadas:** [CONCATENATE](#concatenate) · [RELATED](07-relaciones.md#related)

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

