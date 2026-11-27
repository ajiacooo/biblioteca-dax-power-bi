// fnCombinarCarpeta · Une todos los CSV de una carpeta en una sola tabla
// Uso: fnCombinarCarpeta("C:\Datos\ventas_mensuales")
// Agrega la columna "Archivo" para saber de dónde vino cada fila.
(Carpeta as text) as table =>
let
    Archivos   = Folder.Files(Carpeta),
    SoloCsv    = Table.SelectRows(Archivos, each Text.Lower([Extension]) = ".csv"),
    Leidos     = Table.AddColumn(SoloCsv, "Datos", each
                    Table.PromoteHeaders(Csv.Document([Content], [Delimiter = ",", Encoding = 65001]),
                                         [PromoteAllScalars = true])),
    Columnas   = Table.SelectColumns(Leidos, {"Name", "Datos"}),
    Renombrado = Table.RenameColumns(Columnas, {{"Name", "Archivo"}}),
    Expandido  = Table.ExpandTableColumn(Renombrado, "Datos", Table.ColumnNames(Renombrado{0}[Datos]))
in
    Expandido
