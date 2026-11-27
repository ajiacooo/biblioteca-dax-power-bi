// =====================================================================
// 02 · Formato automático de todas las medidas (Tabular Editor 2)
// ---------------------------------------------------------------------
// Regla: si el nombre termina en "%" -> porcentaje; si contiene
// "Ventas", "Costo", "Margen" o "Meta" -> moneda sin decimales;
// en otro caso -> número con separador de miles.
// Además formatea el código DAX de todas las medidas (DAX Formatter,
// requiere internet).
// =====================================================================
foreach (var m in Model.AllMeasures)
{
    if (m.Name.EndsWith("%"))
        m.FormatString = "0.0 %";
    else if (m.Name.Contains("Ventas") || m.Name.Contains("Costo") || m.Name.Contains("Margen") || m.Name.Contains("Meta"))
        m.FormatString = "$ #,0";
    else
        m.FormatString = "#,0";

    if (string.IsNullOrEmpty(m.DisplayFolder))
        m.DisplayFolder = "Base";
}

Model.AllMeasures.FormatDax();
