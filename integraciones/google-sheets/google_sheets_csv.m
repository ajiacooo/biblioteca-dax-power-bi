// Google Sheets -> Power BI usando el enlace de exportación CSV
// Requisito: la hoja compartida como "Cualquier persona con el enlace - Lector".
// ID  = la parte de la URL entre /d/ y /edit
// gid = número de la pestaña (aparece al final de la URL: #gid=0)
let
    Id      = "1AbCdEfGhIjKlMnOpQrStUvWxYz0123456789",
    Gid     = "0",
    Fuente  = Csv.Document(
                Web.Contents("https://docs.google.com", [
                    RelativePath = "spreadsheets/d/" & Id & "/export",
                    Query        = [format = "csv", gid = Gid]
                ]),
                [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Encabezados = Table.PromoteHeaders(Fuente, [PromoteAllScalars = true])
in
    Encabezados
