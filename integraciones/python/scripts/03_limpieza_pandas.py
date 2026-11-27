# =====================================================================
# 03 · Limpiar y enriquecer una tabla dentro de Power Query
# ---------------------------------------------------------------------
# Dónde    : Power Query > seleccionar la consulta `ventas` >
#            Transformar > Ejecutar script de Python
# Entrada  : `dataset` -> la tabla actual de Power Query como DataFrame
# Salida   : el DataFrame que elijas en la tabla de resultados
#            (aquí `resultado`)
# Qué hace : tipos, textos, columnas nuevas y marca de valores atípicos
#            por rango intercuartílico (IQR).
# =====================================================================
import numpy as np
import pandas as pd

df = dataset.copy()  # noqa: F821  (Power BI crea la variable `dataset`)

# 1. Tipos: Power Query entrega fechas como texto u objeto
df["Fecha"] = pd.to_datetime(df["Fecha"], errors="coerce")
df["FechaEnvio"] = pd.to_datetime(df["FechaEnvio"], errors="coerce")
for col in ["Cantidad", "PrecioUnitario", "Monto", "Costo"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df["Descuento"] = pd.to_numeric(df["Descuento"], errors="coerce").fillna(0)

# 2. Columnas nuevas
df["DiasEnvio"] = (df["FechaEnvio"] - df["Fecha"]).dt.days
df["Margen"] = df["Monto"] - df["Costo"]
df["MargenPct"] = np.where(df["Monto"] > 0, df["Margen"] / df["Monto"], np.nan)

# 3. Atípicos por IQR sobre el monto
q1, q3 = df["Monto"].quantile([0.25, 0.75])
limite = q3 + 1.5 * (q3 - q1)
df["EsAtipico"] = df["Monto"] > limite

# 4. Resultado (evita tipos como Period o Categorical: Power BI no los reconoce)
resultado = df
del df  # así en el navegador solo aparece `resultado`
