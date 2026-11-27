// fnLimpiarTexto · Limpia un texto: espacios raros, dobles espacios y mayúsculas
// Uso: Agregar columna > Invocar función personalizada > fnLimpiarTexto([Ciudad])
//      o Transformar columnas existentes:
//      = Table.TransformColumns(Paso, {{"Ciudad", fnLimpiarTexto, type text}})
(texto as nullable text) as nullable text =>
if texto = null then null else
let
    SinEspacioDuro = Text.Replace(texto, Character.FromNumber(160), " "),   // espacio no separable (web/Excel)
    SinControl     = Text.Clean(SinEspacioDuro),                           // saltos de línea y tabulaciones
    Palabras       = List.Select(Text.Split(Text.Trim(SinControl), " "), each _ <> ""),
    UnEspacio      = Text.Combine(Palabras, " "),
    TipoTitulo     = Text.Proper(UnEspacio)
in
    TipoTitulo
