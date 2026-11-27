# =====================================================================
# 05 · Regresión lineal (MCO) con statsmodels y resultados como tabla
# ---------------------------------------------------------------------
# Dónde    : Power Query > consulta `ventas` > Ejecutar script de Python
# Entrada  : `dataset` con Cantidad, PrecioUnitario, Descuento, Fecha
# Salida   : `coeficientes` (variable, coef, error estándar, t, p, IC)
#            `ajuste` (R², R² ajustado, F, n)
# Qué hace : estima ln(Cantidad) ~ ln(Precio) + Descuento + diciembre,
#            de modo que el coeficiente del precio se lee como
#            elasticidad.
# =====================================================================
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

df = dataset.copy()  # noqa: F821
df["Fecha"] = pd.to_datetime(df["Fecha"])
for c in ["Cantidad", "PrecioUnitario"]:
    df[c] = pd.to_numeric(df[c])
df["Descuento"] = pd.to_numeric(df["Descuento"], errors="coerce").fillna(0)

df = df[(df["Cantidad"] > 0) & (df["PrecioUnitario"] > 0)].copy()
df["ln_cantidad"] = np.log(df["Cantidad"])
df["ln_precio"] = np.log(df["PrecioUnitario"])
df["diciembre"] = (df["Fecha"].dt.month == 12).astype(int)

modelo = smf.ols("ln_cantidad ~ ln_precio + Descuento + diciembre", data=df).fit(cov_type="HC1")

ic = modelo.conf_int()
coeficientes = pd.DataFrame({
    "Variable": modelo.params.index,
    "Coeficiente": modelo.params.values,
    "ErrorEstandar": modelo.bse.values,
    "t": modelo.tvalues.values,
    "ValorP": modelo.pvalues.values,
    "IC95_Inf": ic[0].values,
    "IC95_Sup": ic[1].values,
})
ajuste = pd.DataFrame([{
    "R2": modelo.rsquared,
    "R2Ajustado": modelo.rsquared_adj,
    "F": modelo.fvalue,
    "ValorP_F": modelo.f_pvalue,
    "Observaciones": int(modelo.nobs),
}])

del modelo, ic, df
