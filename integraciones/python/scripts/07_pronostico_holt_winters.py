# =====================================================================
# 07 · Pronóstico de ventas mensuales (Holt-Winters, statsmodels)
# ---------------------------------------------------------------------
# Dónde    : Power Query > consulta `ventas` > Ejecutar script de Python
# Entrada  : `dataset` con Fecha y Monto
# Salida   : `serie` (Mes, Valor, Tipo = Real / Pronóstico, intervalos)
# Qué hace : agrega por mes, ajusta suavizamiento exponencial con
#            tendencia y estacionalidad multiplicativa y proyecta 6
#            meses. El intervalo aproximado usa la desviación de los
#            residuos.
# Ojo      : con menos de 2 años de datos la estacionalidad es frágil.
# =====================================================================
import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

HORIZONTE = 6

df = dataset.copy()  # noqa: F821
df["Fecha"] = pd.to_datetime(df["Fecha"])
df["Monto"] = pd.to_numeric(df["Monto"])

mensual = df.set_index("Fecha")["Monto"].resample("MS").sum()

estacional = "mul" if len(mensual) >= 24 else None
modelo = ExponentialSmoothing(
    mensual, trend="add", seasonal=estacional, seasonal_periods=12 if estacional else None
).fit()

pron = modelo.forecast(HORIZONTE)
desv = np.std(modelo.resid, ddof=1)

real = pd.DataFrame({"Mes": mensual.index, "Valor": mensual.values, "Tipo": "Real"})
futuro = pd.DataFrame({
    "Mes": pron.index,
    "Valor": pron.values,
    "Tipo": "Pronóstico",
    "Inferior95": pron.values - 1.96 * desv,
    "Superior95": pron.values + 1.96 * desv,
})
serie = pd.concat([real, futuro], ignore_index=True)

del df, mensual, modelo, pron, desv, real, futuro, estacional, HORIZONTE
