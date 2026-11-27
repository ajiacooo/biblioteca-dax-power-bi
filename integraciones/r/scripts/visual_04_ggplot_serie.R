# =====================================================================
# Visual 04 · Serie de tiempo con tendencia suavizada (ggplot2)
# ---------------------------------------------------------------------
# Dónde    : Objeto visual de R
# Campos   : Calendario[Fecha] (jerarquía desactivada: clic derecho >
#            Fecha), [Ventas Totales]
# Muestra  : ventas diarias agregadas por semana + tendencia LOESS.
# =====================================================================
library(ggplot2)

df <- dataset
names(df) <- c("Fecha", "Ventas")
df$Fecha  <- as.Date(df$Fecha)
df$Semana <- as.Date(cut(df$Fecha, "week"))
semanal   <- aggregate(Ventas ~ Semana, data = df, FUN = sum)

p <- ggplot(semanal, aes(x = Semana, y = Ventas / 1e6)) +
  geom_line(colour = "grey55") +
  geom_smooth(method = "loess", formula = y ~ x, span = 0.3, colour = "#b8860b", se = TRUE) +
  labs(x = NULL, y = "Ventas semanales (millones)", title = "Ventas semanales y tendencia") +
  theme_minimal(base_size = 13) +
  theme(plot.title = element_text(face = "bold"))

print(p)
