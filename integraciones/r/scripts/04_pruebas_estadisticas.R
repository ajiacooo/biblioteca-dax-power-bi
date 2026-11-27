# =====================================================================
# 04 · Pruebas de hipótesis en una sola tabla
# ---------------------------------------------------------------------
# Dónde    : Power Query > consulta que una Ventas con Clientes y
#            Productos (Combinar consultas) > Ejecutar script de R
# Entrada  : `dataset` con Monto, Segmento, Ciudad y Categoria
# Salida   : `pruebas` (prueba, estadístico, valor p, conclusión al 5 %)
# Pruebas  : t de Welch (Persona vs Empresa), ANOVA (monto por ciudad),
#            chi-cuadrado (categoría vs segmento) y Shapiro-Wilk.
# =====================================================================
df <- dataset
df$Monto <- as.numeric(df$Monto)

t_res  <- t.test(Monto ~ Segmento, data = df[df$Segmento %in% c("Persona", "Empresa"), ])
anova_res <- summary(aov(Monto ~ Ciudad, data = df))[[1]]
chi_res <- suppressWarnings(chisq.test(table(df$Categoria, df$Segmento)))
muestra <- if (nrow(df) > 5000) sample(df$Monto, 5000) else df$Monto   # Shapiro admite máx. 5000
sh_res <- shapiro.test(muestra)

pruebas <- data.frame(
  Prueba       = c("t de Welch: monto Persona vs Empresa",
                   "ANOVA: monto por ciudad",
                   "Chi-cuadrado: categoría vs segmento",
                   "Shapiro-Wilk: normalidad del monto"),
  Estadistico  = c(unname(t_res$statistic), anova_res$`F value`[1],
                   unname(chi_res$statistic), unname(sh_res$statistic)),
  ValorP       = c(t_res$p.value, anova_res$`Pr(>F)`[1], chi_res$p.value, sh_res$p.value)
)
pruebas$Conclusion5 <- ifelse(pruebas$ValorP < 0.05, "Se rechaza H0", "No se rechaza H0")
rm(df, t_res, anova_res, chi_res, muestra, sh_res)
