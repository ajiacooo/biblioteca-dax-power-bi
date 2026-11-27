// fnCalendario · Crea una tabla calendario en Power Query
// Uso: Nueva consulta en blanco > Editor avanzado > pegar > nombrar "fnCalendario"
//      Luego invocar: fnCalendario(#date(2024, 1, 1), #date(2025, 12, 31))
(FechaInicio as date, FechaFin as date) as table =>
let
    Dias        = Duration.Days(FechaFin - FechaInicio) + 1,
    Lista       = List.Dates(FechaInicio, Dias, #duration(1, 0, 0, 0)),
    Tabla       = Table.FromList(Lista, Splitter.SplitByNothing(), {"Fecha"}),
    Tipo        = Table.TransformColumnTypes(Tabla, {{"Fecha", type date}}),
    #"Año"      = Table.AddColumn(Tipo, "Año", each Date.Year([Fecha]), Int64.Type),
    Mes         = Table.AddColumn(#"Año", "Mes", each Date.Month([Fecha]), Int64.Type),
    NombreMes   = Table.AddColumn(Mes, "Nombre Mes", each Date.MonthName([Fecha], "es-CO"), type text),
    Trimestre   = Table.AddColumn(NombreMes, "Trimestre", each "T" & Text.From(Date.QuarterOfYear([Fecha])), type text),
    #"AñoMes"   = Table.AddColumn(Trimestre, "AñoMes", each Date.ToText([Fecha], "yyyy-MM"), type text),
    DiaSemana   = Table.AddColumn(#"AñoMes", "Día Semana", each Date.DayOfWeek([Fecha], Day.Monday) + 1, Int64.Type),
    NombreDia   = Table.AddColumn(DiaSemana, "Nombre Día", each Date.DayOfWeekName([Fecha], "es-CO"), type text),
    FinSemana   = Table.AddColumn(NombreDia, "Es Fin de Semana", each Date.DayOfWeek([Fecha], Day.Monday) >= 5, type logical)
in
    FinSemana
