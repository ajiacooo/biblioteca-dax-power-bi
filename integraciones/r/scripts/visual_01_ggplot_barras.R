# =====================================================================
# Visual 01 · Barras apiladas al 100 % con ggplot2
# ---------------------------------------------------------------------
# Dónde    : Visualizaciones > Objeto visual de R
# Campos   : Clientes[Ciudad], Productos[Categoria], [Ventas Totales]
# Muestra  : composición de las ventas de cada ciudad por categoría.
# =====================================================================
library(ggplot2)

df <- dataset
names(df) <- c("Ciudad", "Categoria", "Ventas")

p <- ggplot(df, aes(x = reorder(Ciudad, Ventas, sum), y = Ventas, fill = Categoria)) +
  geom_col(position = "fill", width = 0.7) +
  scale_y_continuous(labels = function(x) paste0(round(x * 100), " %")) +
  coord_flip() +
  labs(x = NULL, y = "Participación de las ventas", fill = NULL,
       title = "Mezcla de categorías por ciudad") +
  theme_minimal(base_size = 13) +
  theme(legend.position = "top", plot.title = element_text(face = "bold"))

print(p)   # en Power BI hay que imprimir el gráfico
