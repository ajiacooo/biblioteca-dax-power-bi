// =====================================================================
// 03 · Exportar el diccionario de medidas a un archivo (Tabular Editor 2)
// ---------------------------------------------------------------------
// Genera un TSV (se abre en Excel) con nombre, tabla, carpeta, formato,
// descripción y fórmula de cada medida. Cambia la ruta de salida.
// =====================================================================
var tsv = ExportProperties(Model.AllMeasures, "Name,Parent,DisplayFolder,FormatString,Description,Expression");
SaveFile(@"C:\Temp\diccionario_medidas.tsv", tsv);
Info("Diccionario exportado con " + Model.AllMeasures.Count() + " medidas.");
