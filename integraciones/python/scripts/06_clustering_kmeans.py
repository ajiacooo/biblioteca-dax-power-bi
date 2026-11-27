# =====================================================================
# 06 · Agrupamiento de clientes con K-Means (scikit-learn)
# ---------------------------------------------------------------------
# Dónde    : Power Query > consulta `ventas` > Ejecutar script de Python
# Entrada  : `dataset` con IdCliente, IdVenta, Monto, Cantidad
# Salida   : `clusters` (IdCliente + variables + Cluster)
#            `centroides` (perfil promedio de cada grupo)
# Qué hace : estandariza las variables, elige k con el coeficiente de
#            silueta entre 2 y 6 y asigna cada cliente a un grupo.
# =====================================================================
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

df = dataset.copy()  # noqa: F821
df["Monto"] = pd.to_numeric(df["Monto"])
df["Cantidad"] = pd.to_numeric(df["Cantidad"])

X = df.groupby("IdCliente").agg(
    Compras=("IdVenta", "nunique"),
    VentasTotales=("Monto", "sum"),
    UnidadesTotales=("Cantidad", "sum"),
)
X["TicketPromedio"] = X["VentasTotales"] / X["Compras"]

Z = StandardScaler().fit_transform(X)

mejor_k, mejor_s = 2, -1
for k in range(2, 7):
    etiquetas = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(Z)
    s = silhouette_score(Z, etiquetas)
    if s > mejor_s:
        mejor_k, mejor_s = k, s

km = KMeans(n_clusters=mejor_k, n_init=10, random_state=42).fit(Z)
X["Cluster"] = ["Grupo " + str(c + 1) for c in km.labels_]

clusters = X.reset_index()
centroides = clusters.groupby("Cluster", as_index=False).agg(
    Clientes=("IdCliente", "count"),
    ComprasProm=("Compras", "mean"),
    VentasProm=("VentasTotales", "mean"),
    TicketProm=("TicketPromedio", "mean"),
)
centroides["Silueta"] = mejor_s

del df, X, Z, km, etiquetas, mejor_k, mejor_s, k, s
