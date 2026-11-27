# Bases de datos SQL (PostgreSQL, SQL Server, MySQL)

[← Integraciones](../README.md)

**Qué es.** Conectar Power BI directamente a una base de datos relacional en lugar de a archivos. Es la forma
más común en empresas: los datos viven en un servidor y Power BI los lee.

## Importar vs. DirectQuery

| | Importar | DirectQuery |
|---|---|---|
| Dónde quedan los datos | Copiados dentro del `.pbix` | En la base de datos |
| Velocidad del informe | Muy rápida | Depende del servidor |
| Frescura | La de la última actualización | Casi en tiempo real |
| DAX disponible | Todo | Algunas funciones limitadas o lentas |
| Cuándo usarlo | Casi siempre (por defecto) | Datos enormes o que deben verse al minuto |

---

## Paso a paso (PostgreSQL)

1. **Obtener datos → Base de datos PostgreSQL** (el controlador viene incluido en Power BI Desktop).
2. Servidor: `host:puerto` (por ejemplo `localhost:5432`); base de datos: `tienda`.
3. Elegir **Importar** o **DirectQuery**.
4. Credenciales: pestaña **Base de datos**, usuario y contraseña de PostgreSQL.
5. En el Navegador, elegir las **vistas** del esquema `bi` (no las tablas crudas).
6. Para SQL Server el camino es igual con **Obtener datos → SQL Server**; para MySQL hay que instalar el conector MySQL de Oracle.

> En el servicio de Power BI, una base de datos local (en tu PC o en la red de la universidad) necesita una
> **puerta de enlace de datos local** para actualizar.

---

## Fichas

### Vistas de modelo estrella · `01_modelo_estrella_postgresql.sql`

**Qué es.** Vistas SQL que entregan a Power BI una tabla de hechos y dimensiones ya limpias.

**Sintaxis**

```sql
CREATE OR REPLACE VIEW bi.fact_ventas AS
SELECT ... FROM ventas_raw WHERE ...;
```

**Cómo funciona.** La limpieza (textos, nulos, filtros de anuladas, cálculo del monto) se hace una sola vez en la base de datos. Los alias entre comillas (`"IdVenta"`) mantienen los mismos nombres del modelo de ejemplo, así las medidas de la biblioteca funcionan sin cambios.

**Cuándo no funciona**
- Vistas con muchos `JOIN` y cálculos pesados vuelven lento DirectQuery: en ese caso, materializar (`CREATE MATERIALIZED VIEW` + `REFRESH`).
- Si cambias el nombre de una columna en la vista, se rompen las medidas que la usan.

**Ejemplo** → [scripts/01_modelo_estrella_postgresql.sql](scripts/01_modelo_estrella_postgresql.sql)

---

### Consulta nativa con plegado · `02_consulta_nativa_plegable.m`

**Qué es.** Escribir SQL propio en Power Query sin perder el **plegado de consultas** (*query folding*), es decir, que los pasos siguientes también los ejecute la base de datos.

**Sintaxis**

```m
Value.NativeQuery(Fuente, "SELECT ...", null, [EnableFolding = true])
```

**Cómo funciona.** Sin `EnableFolding`, todo paso posterior a una consulta nativa se ejecuta en Power BI (más lento). Con él, Power Query envuelve tu SQL y le agrega los filtros como subconsulta. Se verifica con clic derecho en el paso → **Ver consulta nativa** (si está habilitado, el paso se pliega).

**Cuándo no funciona**
- No todos los conectores admiten `EnableFolding`.
- Pasos como agregar columnas con funciones M sin equivalente en SQL rompen el plegado desde ese punto.
- Escribir SQL en el cuadro *Opciones avanzadas* del conector desactiva el plegado.

**Ejemplo** → [scripts/02_consulta_nativa_plegable.m](scripts/02_consulta_nativa_plegable.m)

---

### Buenas prácticas

- Traer solo las columnas necesarias (cada columna ocupa memoria).
- Filtrar por fecha en la fuente (por ejemplo, últimos 3 años).
- Usar **actualización incremental** cuando la tabla de hechos es grande (requiere parámetros `RangeStart` y `RangeEnd`).
- Hacer en SQL lo que es de la fila (limpieza, montos) y en DAX lo que depende del filtro (porcentajes, acumulados).

## Fuentes

- Microsoft Learn - [Conector de PostgreSQL](https://learn.microsoft.com/es-es/power-query/connectors/postgresql)
- Microsoft Learn - [Plegado de consultas en consultas nativas](https://learn.microsoft.com/es-es/power-query/native-query-folding)
- Microsoft Learn - [DirectQuery en Power BI](https://learn.microsoft.com/es-es/power-bi/connect-data/desktop-directquery-about)
