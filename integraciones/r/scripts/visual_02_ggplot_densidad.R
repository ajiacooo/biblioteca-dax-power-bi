# =====================================================================
# Visual 02 · Densidades por grupo con ggplot2 (escala logarítmica)
# ---------------------------------------------------------------------
# Dónde    : Objeto visual de R
# Campos   : Ventas[IdVenta] (evita que se agrupen filas iguales),
#            Ventas[Monto], Clientes[Segmento]
# Muestra  : la forma de la distribución del monto en cada segmento.
# =====================================================================
library(ggplot2)

df <- dataset
names(df) <- c("IdVenta", "Monto", "Segmento")

p <- ggplot(df, aes(x = Monto, fill = Segmento)) +
  geom_density(alpha = 0.45, colour = NA) +
  scale_x_log10(labels = function(x) paste0(format(x / 1e6, big.mark = ".", decimal.mark = ","), " M")) +
  labs(x = "Monto por venta (escala log)", y = "Densidad", fill = NULL,
       title = "Distribución del monto por segmento") +
  theme_minimal(base_size = 13) +
  theme(legend.position = "top", plot.title = element_text(face = "bold"))

print(p)
