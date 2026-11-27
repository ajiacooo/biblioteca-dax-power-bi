# =====================================================================
# 02 · Transformar en Power Query con dplyr
# ---------------------------------------------------------------------
# Dónde    : Power Query > consulta `ventas` > Transformar >
#            Ejecutar script de R
# Entrada  : `dataset` (la tabla actual como data.frame)
# Salida   : `resultado` -> ventas mensuales por cliente con variación
#            frente a su compra anterior y promedio de sus últimos 3
#            meses con compra.
# =====================================================================
library(dplyr)

resultado <- dataset %>%
  mutate(Fecha = as.Date(Fecha),
         Monto = as.numeric(Monto),
         AnioMes = format(Fecha, "%Y-%m")) %>%
  group_by(IdCliente, AnioMes) %>%
  summarise(Ventas = sum(Monto), Compras = n(), .groups = "drop") %>%
  arrange(IdCliente, AnioMes) %>%
  group_by(IdCliente) %>%
  mutate(VentasPeriodoAnterior = lag(Ventas),
         Variacion = (Ventas - VentasPeriodoAnterior) / VentasPeriodoAnterior,
         PromMovil3 = (Ventas + coalesce(lag(Ventas, 1), 0) + coalesce(lag(Ventas, 2), 0)) /
                      (1 + (!is.na(lag(Ventas, 1))) + (!is.na(lag(Ventas, 2))))) %>%   # ojo: en R `!` va después de `+`, por eso los paréntesis
  ungroup() %>%
  as.data.frame()
