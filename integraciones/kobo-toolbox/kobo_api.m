// Kobo Toolbox -> Power BI · todas las respuestas de un formulario (API v2)
// Pegar en: Obtener datos > Consulta en blanco > Editor avanzado
// Al conectar, elegir autenticación "Anónima" (el token va en el encabezado).
let
    Servidor  = "https://kf.kobotoolbox.org",     // servidor global; en la UE: https://eu.kobotoolbox.org
    Activo    = "aBcD1234EfGh5678",                // uid del formulario (aparece en la URL del proyecto)
    Token     = TokenKobo,                         // parámetro de texto con tu token (Configuración de cuenta > Seguridad > API)
    Tamano    = 1000,

    Pagina = (Inicio as number) as list =>
        Json.Document(
            Web.Contents(Servidor, [
                RelativePath = "api/v2/assets/" & Activo & "/data.json",
                Query        = [start = Text.From(Inicio), limit = Text.From(Tamano)],
                Headers      = [Authorization = "Token " & Token]
            ])
        )[results],

    Paginas   = List.Generate(
                    () => [i = 0, r = Pagina(0)],
                    each List.Count([r]) > 0,
                    each [i = [i] + Tamano, r = Pagina([i] + Tamano)],
                    each [r]),
    Registros = List.Combine(Paginas),
    Tabla     = Table.FromRecords(Registros, null, MissingField.UseNull),

    // Kobo nombra las preguntas dentro de grupos como "grupo/pregunta": quedarse con la última parte
    Limpias   = Table.TransformColumnNames(Tabla, each List.Last(Text.Split(_, "/"))),
    Fechas    = Table.TransformColumnTypes(Limpias, {{"_submission_time", type datetime}}, "en-US")
in
    Fechas
