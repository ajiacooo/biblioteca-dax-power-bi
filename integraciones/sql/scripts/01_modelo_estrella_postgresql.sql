-- =====================================================================
-- 01 · Preparar un modelo estrella en PostgreSQL para Power BI
-- ---------------------------------------------------------------------
-- Idea: Power BI funciona mejor con una tabla de hechos delgada y
-- dimensiones limpias. Las vistas hacen ese trabajo en la base de datos
-- y Power BI solo las lee (Importar o DirectQuery).
-- Supone tablas crudas: ventas_raw, productos_raw, clientes_raw.
-- =====================================================================

CREATE SCHEMA IF NOT EXISTS bi;

-- Dimensión de productos
CREATE OR REPLACE VIEW bi.dim_producto AS
SELECT
    id_producto                     AS "IdProducto",
    INITCAP(TRIM(nombre))           AS "Producto",
    INITCAP(TRIM(categoria))        AS "Categoria",
    INITCAP(TRIM(subcategoria))     AS "Subcategoria",
    precio_lista::NUMERIC(14, 0)    AS "Precio"
FROM productos_raw
WHERE activo = TRUE;

-- Dimensión de clientes
CREATE OR REPLACE VIEW bi.dim_cliente AS
SELECT
    id_cliente                      AS "IdCliente",
    TRIM(nombre)                    AS "Cliente",
    INITCAP(TRIM(ciudad))           AS "Ciudad",
    COALESCE(segmento, 'Sin dato')  AS "Segmento",
    fecha_registro::DATE            AS "FechaRegistro"
FROM clientes_raw;

-- Hechos: una fila por venta, solo llaves y números
CREATE OR REPLACE VIEW bi.fact_ventas AS
SELECT
    v.id_venta                                   AS "IdVenta",
    v.fecha::DATE                                AS "Fecha",
    v.fecha_envio::DATE                          AS "FechaEnvio",
    v.id_producto                                AS "IdProducto",
    v.id_cliente                                 AS "IdCliente",
    v.cantidad                                   AS "Cantidad",
    v.precio_unitario                            AS "PrecioUnitario",
    COALESCE(v.descuento, 0)                     AS "Descuento",
    ROUND(v.cantidad * v.precio_unitario * (1 - COALESCE(v.descuento, 0)))  AS "Monto",
    v.costo                                      AS "Costo"
FROM ventas_raw v
WHERE v.estado <> 'ANULADA';

-- Índices que ayudan a DirectQuery (filtros por fecha y por llaves)
CREATE INDEX IF NOT EXISTS ix_ventas_fecha    ON ventas_raw (fecha);
CREATE INDEX IF NOT EXISTS ix_ventas_producto ON ventas_raw (id_producto);
CREATE INDEX IF NOT EXISTS ix_ventas_cliente  ON ventas_raw (id_cliente);
