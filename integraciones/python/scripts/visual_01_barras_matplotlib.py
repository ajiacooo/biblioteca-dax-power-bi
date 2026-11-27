# =====================================================================
# Visual 01 · Barras horizontales ordenadas con etiquetas (matplotlib)
# ---------------------------------------------------------------------
# Dónde    : panel Visualizaciones > Objeto visual de Python
# Campos   : Productos[Categoria] y la medida [Ventas Totales]
#            (Power BI crea el DataFrame `dataset` con esos campos)
# Ojo      : el visual es una IMAGEN estática; responde a filtros y
#            segmentadores, pero no tiene tooltips ni clic.
# =====================================================================
import matplotlib.pyplot as plt

df = dataset.copy()  # noqa: F821
df.columns = ["Categoria", "Ventas"]
df = df.groupby("Categoria", as_index=False)["Ventas"].sum().sort_values("Ventas")

fig, ax = plt.subplots(figsize=(8, 4.5))
barras = ax.barh(df["Categoria"], df["Ventas"] / 1e6, color="#b8860b")
ax.bar_label(barras, labels=[f"{v / 1e6:,.1f} M" for v in df["Ventas"]], padding=4, fontsize=9)
ax.set_xlabel("Ventas (millones de COP)")
ax.set_title("Ventas por categoría", loc="left", fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.show()
