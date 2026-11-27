# =====================================================================
# Visual 03 · Dispersión con recta de regresión e intervalo (ggplot2)
# ---------------------------------------------------------------------
# Dónde    : Objeto visual de R
# Campos   : Productos[Producto], Productos[Precio], [Unidades]
# Muestra  : relación precio-unidades por producto con recta MCO
#            (geom_smooth method = "lm") y su intervalo del 95 %.
# =====================================================================
library(ggplot2)

df <- dataset
names(df) <- c("Producto", "Precio", "Unidades")

p <- ggplot(df, aes(x = Precio / 1e6, y = Unidades)) +
  geom_point(size = 3, alpha = 0.7, colour = "#b8860b") +
  geom_smooth(method = "lm", formula = y ~ x, colour = "black", fill = "grey80") +
  labs(x = "Precio (millones de COP)", y = "Unidades vendidas",
       title = "¿A mayor precio, menos unidades?") +
  theme_minimal(base_size = 13) +
  theme(plot.title = element_text(face = "bold"))

print(p)
