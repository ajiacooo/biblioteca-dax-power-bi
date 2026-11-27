// 02 · Consulta SQL nativa que conserva el plegado de consultas (query folding)
// Pegar en el Editor avanzado de una consulta en blanco.
// Cambia servidor y base de datos. Conector: PostgreSQL (para SQL Server: Sql.Database).
// Si tu conector no admite EnableFolding, quita ese registro: la consulta funciona,
// pero los pasos siguientes se harán en Power BI y no en la base de datos.
let
    Servidor   = "localhost:5432",
    BaseDatos  = "tienda",
    Fuente     = PostgreSQL.Database(Servidor, BaseDatos),
    Consulta   = Value.NativeQuery(
                    Fuente,
                    "SELECT * FROM bi.fact_ventas WHERE ""Fecha"" >= DATE '2024-01-01'",
                    null,
                    [EnableFolding = true]
                 ),
    // Este filtro se "pliega": Power Query lo traduce a SQL y lo ejecuta la base de datos
    ConMonto   = Table.SelectRows(Consulta, each [Monto] > 0)
in
    ConMonto
