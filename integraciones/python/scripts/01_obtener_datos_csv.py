# =====================================================================
# 01 · Obtener datos con Python (Inicio > Obtener datos > Más... > Script de Python)
# ---------------------------------------------------------------------
# Qué hace : lee los CSV del modelo de ejemplo, los limpia un poco y
#            entrega cada DataFrame como una tabla para Power BI.
# Entrada  : ninguna (el script lee archivos del disco).
# Salida   : todo DataFrame que quede en memoria aparece en el
#            Navegador de Power BI (aquí: ventas, productos, clientes,
#            resumen_mensual).
# Ojo      : usa rutas ABSOLUTAS; cambia CARPETA por la tuya.
# =====================================================================
from pathlib import Path

import pandas as pd

CARPETA = Path(r"C:\Users\TU_USUARIO\Documents\biblioteca-dax-power-bi\datos")  # <- cambia esta ruta

ventas = pd.read_csv(CARPETA / "ventas.csv", parse_dates=["Fecha", "FechaEnvio"])
productos = pd.read_csv(CARPETA / "productos.csv")
clientes = pd.read_csv(CARPETA / "clientes.csv", parse_dates=["FechaRegistro", "FechaNacimiento"])

# Limpieza mínima: descuento vacío = 0, texto sin espacios sobrantes
ventas["Descuento"] = ventas["Descuento"].fillna(0)
clientes["Ciudad"] = clientes["Ciudad"].str.strip()

# Una tabla derivada: ventas por mes (Power BI la recibe como tabla nueva)
resumen_mensual = (
    ventas.assign(AnioMes=ventas["Fecha"].dt.to_period("M").astype(str))
          .groupby("AnioMes", as_index=False)
          .agg(Ventas=("Monto", "sum"), Transacciones=("IdVenta", "count"))
)

# Variables auxiliares que NO deben aparecer como tablas: bórralas
del CARPETA, Path
