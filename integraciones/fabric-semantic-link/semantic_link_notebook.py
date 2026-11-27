# =====================================================================
# Semantic Link (SemPy) · leer medidas DAX de Power BI desde un notebook
# ---------------------------------------------------------------------
# Dónde : notebook de Microsoft Fabric en la misma área de trabajo (o con
#         acceso) que el modelo semántico publicado. SemPy ya viene
#         instalado en el entorno de Spark de Fabric.
# Cambia: MODELO por el nombre de tu modelo semántico.
# =====================================================================
import sempy.fabric as fabric

MODELO = "Biblioteca DAX - Modelo de ejemplo"

# 1. ¿Qué hay en el área de trabajo y en el modelo?
display(fabric.list_datasets())                       # modelos semánticos disponibles
display(fabric.list_measures(MODELO))                 # medidas con su expresión DAX

# 2. Leer una tabla completa del modelo como DataFrame
ventas = fabric.read_table(MODELO, "Ventas")
print(ventas.shape)

# 3. Evaluar una medida agrupada por columnas (sin escribir DAX)
por_anio = fabric.evaluate_measure(
    MODELO,
    measure=["Ventas Totales", "Margen %"],
    groupby_columns=["Calendario[Año]", "Productos[Categoria]"],
)
display(por_anio)

# 4. Ejecutar una consulta DAX completa
consulta = """
EVALUATE
SUMMARIZECOLUMNS(
    Calendario[AñoMes],
    "Ventas", [Ventas Totales],
    "Meta", [Meta]
)
ORDER BY Calendario[AñoMes]
"""
mensual = fabric.evaluate_dax(MODELO, consulta)

# 5. Seguir el análisis en Python con los mismos números del informe
mensual["Brecha"] = mensual["[Ventas]"] - mensual["[Meta]"]
display(mensual.sort_values("Brecha").head(5))       # los 5 meses más lejos de la meta
