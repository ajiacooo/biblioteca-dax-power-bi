# =====================================================================
# Visual 04 · Dispersión con recta de regresión por grupo (seaborn)
# ---------------------------------------------------------------------
# Dónde    : Objeto visual de Python
# Campos   : Calendario[AñoMes], Clientes[Segmento],
#            [Ventas Totales] y [Unidades]
# Qué muestra: relación entre unidades y ventas por mes, con una recta
#            de MCO e intervalo de confianza para cada segmento.
# =====================================================================
import matplotlib.pyplot as plt
import seaborn as sns

df = dataset.copy()  # noqa: F821
df.columns = ["AnioMes", "Segmento", "Ventas", "Unidades"]
df["Ventas"] = df["Ventas"] / 1e6

sns.set_theme(style="whitegrid")
g = sns.lmplot(data=df, x="Unidades", y="Ventas", hue="Segmento", height=4.5, aspect=1.6,
               scatter_kws={"alpha": 0.7, "s": 40})
g.set_axis_labels("Unidades vendidas en el mes", "Ventas del mes (millones)")
g.figure.suptitle("Ventas vs. unidades por segmento", x=0.05, ha="left", fontweight="bold")
plt.tight_layout()
plt.show()
