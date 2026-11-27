# =====================================================================
# 01 · Obtener datos con R (Inicio > Obtener datos > Más... > Script de R)
# ---------------------------------------------------------------------
# Qué hace : lee los CSV del modelo de ejemplo y crea una tabla resumen.
# Salida   : cada data.frame en memoria aparece en el Navegador
#            (ventas, productos, resumen_categoria).
# Ojo      : rutas ABSOLUTAS y con / (o con \\). Cambia `carpeta`.
# =====================================================================
carpeta <- "C:/Users/TU_USUARIO/Documents/biblioteca-dax-power-bi/datos"   # <- cambia esta ruta

ventas    <- read.csv(file.path(carpeta, "ventas.csv"), encoding = "UTF-8")
productos <- read.csv(file.path(carpeta, "productos.csv"), encoding = "UTF-8")

ventas$Fecha     <- as.Date(ventas$Fecha)
ventas$Descuento[is.na(ventas$Descuento)] <- 0

unido <- merge(ventas, productos, by = "IdProducto")
resumen_categoria <- aggregate(cbind(Monto, Cantidad) ~ Categoria, data = unido, FUN = sum)

rm(carpeta, unido)   # que no aparezcan como tablas
