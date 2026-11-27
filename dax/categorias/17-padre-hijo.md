# Jerarquías padre-hijo

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Para tablas donde cada fila apunta a su "padre" (organigramas, plan de cuentas contable, categorías anidadas).

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
| [PATH](#path) | Devuelve la ruta completa desde la raíz hasta la fila, como texto separado por barras. | Avanzado | Complementaria |
| [PATHITEM](#pathitem) | Devuelve el elemento en una posición de la ruta. | Avanzado | Complementaria |
| [PATHITEMREVERSE](#pathitemreverse) | Igual que PATHITEM, contando desde el final. | Avanzado | Complementaria |
| [PATHLENGTH](#pathlength) | Número de niveles de la ruta. | Avanzado | Complementaria |
| [PATHCONTAINS](#pathcontains) | VERDADERO si un elemento está en la ruta. | Avanzado | Complementaria |

## Fichas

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

**Relacionadas:** [PATH](#path) · [PATHITEMREVERSE](#pathitemreverse) · [LOOKUPVALUE](02-filtro.md#lookupvalue)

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

**Relacionadas:** [PATH](#path) · [USERPRINCIPALNAME](05-informacion.md#userprincipalname)

[↑ volver al índice](#indice)

---

