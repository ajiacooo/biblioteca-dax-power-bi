# =====================================================================
# Visual 02 · Distribución: histograma + densidad + caja (seaborn)
# ---------------------------------------------------------------------
# Dónde    : Objeto visual de Python
# Campos   : Ventas[IdVenta] (para que no se agrupen filas repetidas),
#            Ventas[Monto] y Productos[Categoria]
# Qué muestra: la forma de la distribución del monto por venta y los
#            atípicos por categoría.
# =====================================================================
import matplotlib.pyplot as plt
import seaborn as sns

df = dataset.copy()  # noqa: F821
df = df.rename(columns={df.columns[1]: "Monto", df.columns[2]: "Categoria"})

sns.set_theme(style="whitegrid")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

sns.histplot(df["Monto"] / 1e6, bins=40, kde=True, ax=ax1, color="#b8860b")
ax1.axvline(df["Monto"].median() / 1e6, ls="--", color="black", label="Mediana")
ax1.axvline(df["Monto"].mean() / 1e6, ls=":", color="firebrick", label="Promedio")
ax1.set(xlabel="Monto por venta (millones)", ylabel="Frecuencia", title="Distribución del monto")
ax1.legend()

sns.boxplot(data=df, x="Categoria", y=df["Monto"] / 1e6, ax=ax2, color="#f6ecd2")
ax2.set(xlabel="", ylabel="Monto (millones)", title="Monto por categoría")
ax2.tick_params(axis="x", rotation=20)

plt.tight_layout()
plt.show()
