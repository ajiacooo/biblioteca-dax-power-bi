// fnApiPaginada · Descarga todas las páginas de una API Socrata (datos.gov.co)
// Uso: fnApiPaginada("https://www.datos.gov.co", "resource/32sa-8pi3.json", 1000)
// Ventaja frente a Python: se actualiza en el servicio sin puerta de enlace personal.
(BaseUrl as text, Ruta as text, TamanoPagina as number) as table =>
let
    Pagina = (Desplazamiento as number) as list =>
        Json.Document(
            Web.Contents(BaseUrl, [
                RelativePath = Ruta,
                Query = [#"$limit" = Text.From(TamanoPagina), #"$offset" = Text.From(Desplazamiento)]
            ])
        ),
    Paginas = List.Generate(
        () => [Offset = 0, Datos = Pagina(0)],
        each List.Count([Datos]) > 0,
        each [Offset = [Offset] + TamanoPagina, Datos = Pagina([Offset] + TamanoPagina)],
        each [Datos]
    ),
    Registros = List.Combine(Paginas),
    Tabla     = Table.FromRecords(Registros, null, MissingField.UseNull)
in
    Tabla
