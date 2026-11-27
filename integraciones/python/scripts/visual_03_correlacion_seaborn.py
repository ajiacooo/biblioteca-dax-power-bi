# =====================================================================
# Visual 03 · Matriz de correlación (mapa de calor, seaborn)
# ---------------------------------------------------------------------
# Dónde    : Objeto visual de Python
# Campos   : Ventas[IdVenta] y varias columnas numéricas, por ejemplo
#            Cantidad, PrecioUnitario, Descuento, Monto, Costo
# Qué muestra: correlaciones de Pearson entre todas las variables
#            numéricas seleccionadas (triángulo inferior).
# =====================================================================
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

df = dataset.copy()  # noqa: F821
num = df.select_dtypes("number").drop(columns=[c for c in df.columns if c.lower().startswith("id")], errors="ignore")
corr = num.corr()
mascara = np.triu(np.ones_like(corr, dtype=bool))

fig, ax = plt.subplots(figsize=(7, 5.5))
sns.heatmap(corr, mask=mascara, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1,
            linewidths=0.5, square=True, cbar_kws={"shrink": 0.8}, ax=ax)
ax.set_title("Correlación entre variables", loc="left", fontweight="bold")
plt.tight_layout()
plt.show()
