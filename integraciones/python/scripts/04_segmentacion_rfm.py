# =====================================================================
# 04 · Segmentación RFM de clientes (Recencia, Frecuencia, Monto)
# ---------------------------------------------------------------------
# Dónde    : Power Query > consulta `ventas` > Ejecutar script de Python
# Entrada  : `dataset` con IdCliente, IdVenta, Fecha, Monto
# Salida   : `rfm` (una fila por cliente) -> se relaciona con Clientes
# Qué hace : calcula R, F y M, los puntúa de 1 a 5 por quintiles y
#            asigna un segmento de negocio.
# =====================================================================
import pandas as pd

df = dataset.copy()  # noqa: F821
df["Fecha"] = pd.to_datetime(df["Fecha"])
df["Monto"] = pd.to_numeric(df["Monto"])

fecha_corte = df["Fecha"].max() + pd.Timedelta(days=1)

rfm = df.groupby("IdCliente").agg(
    Recencia=("Fecha", lambda s: (fecha_corte - s.max()).days),
    Frecuencia=("IdVenta", "nunique"),
    Monto=("Monto", "sum"),
).reset_index()

# Puntajes 1-5 (rank evita errores de qcut cuando hay valores repetidos)
rfm["R"] = pd.qcut(rfm["Recencia"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1]).astype(int)
rfm["F"] = pd.qcut(rfm["Frecuencia"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["M"] = pd.qcut(rfm["Monto"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["PuntajeRFM"] = rfm["R"].astype(str) + rfm["F"].astype(str) + rfm["M"].astype(str)


def segmento(r):
    if r.R >= 4 and r.F >= 4:
        return "Campeones"
    if r.R >= 3 and r.F >= 3:
        return "Leales"
    if r.R >= 4 and r.F <= 2:
        return "Nuevos"
    if r.R <= 2 and r.F >= 3:
        return "En riesgo"
    if r.R <= 2 and r.F <= 2:
        return "Perdidos"
    return "Potenciales"


rfm["Segmento"] = rfm.apply(segmento, axis=1)
del df  # así en el navegador solo aparece `rfm`
