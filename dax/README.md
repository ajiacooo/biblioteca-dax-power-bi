# Biblioteca DAX

[← Inicio del repositorio](../README.md)

**277 funciones** documentadas con la misma ficha: qué es, sintaxis, parámetros, cómo funciona,
cuándo no funciona, ejemplo y resultado esperado.

## Tres formas de consultarla

1. **Todo en un solo lugar** → [TODAS-LAS-FUNCIONES.md](TODAS-LAS-FUNCIONES.md)
2. **Por tipo de función** → tabla de abajo, o [por sesión del curso](por-sesion.md)
3. **Con filtros** (categoría, sesión, nivel, qué devuelve, dónde se usa y búsqueda de texto) → [buscador web](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

## Categorías

| Tipo de función | # | De qué se trata |
|---|---|---|
| [Fundamentos y sintaxis](categorias/00-fundamentos.md) | 7 | Las piezas del lenguaje que no son funciones en sí, pero sin las cuales ninguna fórmula funciona: medidas vs. columnas, variables, operadores, comentarios, BLANK y funciones definidas por el usuario. |
| [Agregación](categorias/01-agregacion.md) | 13 | Resumen una columna completa en un solo número (suma, promedio, conteo, mínimo, máximo). Trabajan sobre las filas visibles en el contexto de filtro actual. |
| [Filtro y contexto](categorias/02-filtro.md) | 20 | Las funciones que controlan qué filas "ve" una medida. CALCULATE es el centro: todas las demás sirven para agregar, quitar o leer filtros. |
| [Texto](categorias/03-texto.md) | 22 | Para limpiar, cortar, unir y dar formato a cadenas. Muy usadas en columnas calculadas, títulos dinámicos y etiquetas. |
| [Lógicas y condicionales](categorias/04-logicas.md) | 10 | Toman decisiones: si se cumple una condición, devuelven un resultado; si no, otro. Base de segmentaciones, semáforos y banderas. |
| [Información](categorias/05-informacion.md) | 12 | Preguntan algo sobre un valor o sobre el contexto (¿está vacío?, ¿es número?, ¿qué nivel de la jerarquía estoy viendo?) y devuelven VERDADERO/FALSO o un dato del entorno. |
| [Matemáticas y trigonometría](categorias/06-matematicas.md) | 22 | Operaciones numéricas: división segura, redondeos, potencias, logaritmos y números aleatorios. |
| [Relaciones](categorias/07-relaciones.md) | 5 | Aprovechan (o modifican) las relaciones del modelo para traer datos de otra tabla, activar relaciones inactivas o cambiar la dirección del filtro. |
| [Iteradores (funciones X)](categorias/08-iteradores.md) | 9 | Recorren una tabla fila por fila, evalúan una expresión en cada fila y luego agregan los resultados. Son la respuesta cuando la agregación simple no alcanza (multiplicar columnas, promediar por grupo, rankings). |
| [Fecha y hora](categorias/09-fecha-hora.md) | 23 | Crean, descomponen y comparan fechas. Son la materia prima de la tabla calendario. |
| [Inteligencia de tiempo](categorias/10-inteligencia-tiempo.md) | 33 | Comparan y acumulan periodos (acumulado del año, mismo periodo del año anterior, móviles, saldos). Todas necesitan una tabla calendario continua, relacionada con los hechos y marcada como tabla de fechas. |
| [Financieras](categorias/11-financieras.md) | 22 | Valor del dinero en el tiempo: cuotas, intereses, valor presente y futuro, VPN, TIR, tasas equivalentes y depreciación. Siguen la convención de signos de Excel - el dinero que sale es negativo y el que entra es positivo. |
| [Estadísticas](categorias/12-estadisticas.md) | 29 | Tendencia central, dispersión, percentiles, distribuciones de probabilidad, intervalos de confianza y regresión lineal directamente en el modelo. |
| [Manipulación de tablas](categorias/13-tablas.md) | 21 | Crean, transforman, combinan y comparan tablas, físicas (tablas calculadas) o virtuales (dentro de una medida). |
| [Funciones de ventana](categorias/14-ventana.md) | 8 | Funciones modernas para moverse entre filas ordenadas - fila anterior, siguiente, ventana móvil, numeración y ranking - con particiones, como las funciones de ventana de SQL. |
| [Cálculos visuales](categorias/15-calculos-visuales.md) | 10 | Funciones que solo existen dentro de un cálculo visual (botón "Nuevo cálculo" en un visual). Operan sobre la cuadrícula del visual, no sobre el modelo, y simplifican acumulados, promedios móviles y comparaciones. |
| [Consultas DAX (DAX Studio y vista de consultas)](categorias/16-consultas.md) | 6 | Instrucciones para escribir consultas que devuelven tablas, probar medidas y analizar el modelo desde DAX Studio o la vista de consultas DAX de Power BI Desktop. |
| [Jerarquías padre-hijo](categorias/17-padre-hijo.md) | 5 | Para tablas donde cada fila apunta a su "padre" (organigramas, plan de cuentas contable, categorías anidadas). |

## Convenciones de las fichas

- **Devuelve**: `Escalar` (un valor), `Tabla`, `Booleano` (VERDADERO/FALSO) o `Modificador` (solo vive dentro de CALCULATE o de una función de ventana).
- **Se usa en**: Medida, Columna calculada, Tabla calculada, Cálculo visual o Consulta.
- **Sesión**: sesión del curso en la que aparece según la guía; *Complementaria* si no está en el programa.
- Los ejemplos usan el [modelo de ejemplo](../datos/README.md): tablas `Ventas`, `Productos`, `Clientes`, `Calendario` y medidas base como `[Ventas Totales]`.
