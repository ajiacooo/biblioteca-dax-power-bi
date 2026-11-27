# =====================================================================
# 03 · Regresión lineal con lm() y resultados como tabla
# ---------------------------------------------------------------------
# Dónde    : Power Query > consulta `ventas` > Ejecutar script de R
# Entrada  : `dataset` con Cantidad, PrecioUnitario, Descuento, Fecha
# Salida   : `coeficientes` (estimación, error, t, p, IC 95 %)
#            `ajuste` (R², R² ajustado, F, n)
# Modelo   : log(Cantidad) ~ log(PrecioUnitario) + Descuento + Diciembre
# =====================================================================
df <- dataset
df$Fecha          <- as.Date(df$Fecha)
df$Cantidad       <- as.numeric(df$Cantidad)
df$PrecioUnitario <- as.numeric(df$PrecioUnitario)
df$Descuento      <- as.numeric(df$Descuento)
df$Descuento[is.na(df$Descuento)] <- 0
df$Diciembre      <- as.integer(format(df$Fecha, "%m") == "12")
df <- df[df$Cantidad > 0 & df$PrecioUnitario > 0, ]

modelo <- lm(log(Cantidad) ~ log(PrecioUnitario) + Descuento + Diciembre, data = df)
s  <- summary(modelo)
ic <- confint(modelo)

coeficientes <- data.frame(
  Variable      = rownames(s$coefficients),
  Coeficiente   = s$coefficients[, 1],
  ErrorEstandar = s$coefficients[, 2],
  t             = s$coefficients[, 3],
  ValorP        = s$coefficients[, 4],
  IC95_Inf      = ic[, 1],
  IC95_Sup      = ic[, 2],
  row.names = NULL
)
ajuste <- data.frame(
  R2            = s$r.squared,
  R2Ajustado    = s$adj.r.squared,
  F             = unname(s$fstatistic[1]),
  Observaciones = nobs(modelo)
)
rm(df, modelo, s, ic)
