// =====================================================================
// 01 · Crear medidas de inteligencia de tiempo en lote (Tabular Editor 2)
// ---------------------------------------------------------------------
// Uso: selecciona una o varias medidas en el árbol (Ctrl + clic) >
//      pestaña "C# Script" > pega el código > Ejecutar (F5) >
//      Ctrl + S para guardar los cambios en Power BI Desktop.
// Crea, por cada medida seleccionada: YTD, Año anterior y Variación %.
// Supone una tabla 'Calendario' marcada como tabla de fechas con [Fecha].
// =====================================================================
var fechas = "'Calendario'[Fecha]";

foreach (var m in Selected.Measures)
{
    var carpeta = "Tiempo\\" + m.Name;

    var ytd = m.Table.AddMeasure(
        m.Name + " YTD",
        "TOTALYTD(" + m.DaxObjectName + ", " + fechas + ")",
        carpeta);
    ytd.FormatString = m.FormatString;

    var aa = m.Table.AddMeasure(
        m.Name + " AA",
        "CALCULATE(" + m.DaxObjectName + ", SAMEPERIODLASTYEAR(" + fechas + "))",
        carpeta);
    aa.FormatString = m.FormatString;

    var variacion = m.Table.AddMeasure(
        m.Name + " Var %",
        "VAR Actual = " + m.DaxObjectName + "\n" +
        "VAR Anterior = " + aa.DaxObjectName + "\n" +
        "RETURN DIVIDE(Actual - Anterior, Anterior)",
        carpeta);
    variacion.FormatString = "0.0 %";
}
