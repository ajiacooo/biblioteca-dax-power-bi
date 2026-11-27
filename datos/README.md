# Modelo de ejemplo

[← Inicio](../README.md)

Datos ficticios de una tienda de bicicletas en Colombia (2024-2025). Todas las fichas de la biblioteca usan
estos nombres de tablas y medidas, así que cualquier ejemplo se puede copiar y probar.

| Archivo | Filas | Contenido |
|---|---|---|
| `ventas.csv` | ~2.400 | Tabla de hechos: una fila por venta |
| `productos.csv` | 36 | Dimensión de productos (categoría, subcategoría, color, precio, SKU) |
| `clientes.csv` | 400 | Dimensión de clientes (ciudad, segmento, fechas, correo) |
| `metas.csv` | 24 | Meta mensual por `AñoMes` (sin relación: se usa con `TREATAS`) |
| `flujos_proyecto.csv` | 4 | Flujos de caja de un proyecto con periodo y fecha (para `XNPV`, `XIRR` y VPN periódico); cargarla como tabla `Flujos` |

Los datos se regeneran siempre iguales con `python scripts/generar_datos.py`.

## Paso a paso para montarlo

1. **Obtener datos → Texto/CSV** y cargar `ventas.csv`, `productos.csv`, `clientes.csv`, `metas.csv` y `flujos_proyecto.csv` (renombrar las tablas como `Ventas`, `Productos`, `Clientes`, `Metas` y `Flujos`).
2. En Power Query revisar tipos: fechas como *Fecha*, montos como *Número entero* o *Decimal*.
3. Crear la tabla calendario (**Modelado → Nueva tabla**) con el código de abajo y marcarla como tabla de fechas
   (**Herramientas de tabla → Marcar como tabla de fechas → columna Fecha**).
4. En la vista de modelo crear las relaciones:

| Desde (muchos) | Hacia (uno) | Estado |
|---|---|---|
| `Ventas[IdProducto]` | `Productos[IdProducto]` | Activa |
| `Ventas[IdCliente]` | `Clientes[IdCliente]` | Activa |
| `Ventas[Fecha]` | `Calendario[Fecha]` | Activa |
| `Ventas[FechaEnvio]` | `Calendario[Fecha]` | **Inactiva** (para `USERELATIONSHIP`) |

5. Crear las medidas base del archivo [`medidas_base.dax`](medidas_base.dax) en la tabla `Ventas`
   (o en una tabla vacía llamada `_Medidas`).

## Tabla calendario

```dax
Calendario =
ADDCOLUMNS(
    CALENDAR(DATE(2024, 1, 1), DATE(2025, 12, 31)),
    "Fecha", [Date],
    "Año", YEAR([Date]),
    "Mes", MONTH([Date]),
    "Nombre Mes", FORMAT([Date], "mmmm", "es-CO"),
    "Mes Corto", FORMAT([Date], "mmm", "es-CO"),
    "Trimestre", "T" & QUARTER([Date]),
    "AñoMes", FORMAT([Date], "yyyy-mm"),
    "Semana", WEEKNUM([Date], 21),
    "Día Semana", WEEKDAY([Date], 2),
    "Nombre Día", FORMAT([Date], "dddd", "es-CO"),
    "Es Fin de Semana", WEEKDAY([Date], 2) >= 6
)
```

> `CALENDAR` crea la columna `[Date]`; la copia `"Fecha"` permite usar `Calendario[Fecha]` como en las fichas.
> Ordena `Nombre Mes` por la columna `Mes` (**Herramientas de columna → Ordenar por columna**) para que enero vaya primero.

## Esquema

```
              Productos (1)                Clientes (1)
                    │                            │
                    └──────────► Ventas ◄────────┘
                                   │  ▲
                 Fecha (activa)    │  │  FechaEnvio (inactiva)
                                   ▼  │
                               Calendario (1)

  Metas[AñoMes]  ··· sin relación ···  Calendario[AñoMes]   (se conecta con TREATAS)
```
