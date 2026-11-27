# Tabular Editor

[← Integraciones](../README.md) · Sesión 10 del curso

**Qué es.** Un editor del modelo semántico (tablas, medidas, relaciones, grupos de cálculo) que trabaja directamente
sobre el modelo abierto en Power BI Desktop. **Tabular Editor 2** es gratuito y de código abierto; **Tabular Editor 3** es de pago
y añade un editor DAX avanzado, depurador y administrador de paquetes de funciones DAX (UDF).

**Para qué sirve en este curso**

- Crear decenas de medidas repetitivas con un script (YTD, año anterior, variación) en segundos.
- Dar formato y carpetas a todas las medidas de una vez.
- Crear **grupos de cálculo** (con `SELECTEDMEASURE()`).
- Exportar un diccionario de medidas para documentar el informe.

---

## Paso a paso

1. Descargar Tabular Editor 2 desde [github.com/TabularEditor/TabularEditor/releases](https://github.com/TabularEditor/TabularEditor/releases) (instalador `.msi`).
2. Abrir el `.pbix` en Power BI Desktop.
3. **Herramientas externas → Tabular Editor**. Se abre conectado al modelo.
4. Seleccionar objetos en el árbol de la izquierda (medidas, tablas…).
5. Ir a la pestaña **C# Script**, pegar un script y ejecutar con **F5**.
6. Guardar con **Ctrl + S**: los cambios aparecen en Power BI Desktop.
7. *(Opcional)* Guardar el script como **Custom Action** (botón de guardar en el editor de scripts) para reutilizarlo con clic derecho.

> Si algo sale mal, **Ctrl + Z** deshace en Tabular Editor antes de guardar. Después de guardar, Ctrl + Z en Power BI Desktop no deshace los cambios hechos por herramientas externas: guarda una copia del `.pbix` antes.

---

## Fichas de los scripts

### `01_inteligencia_tiempo_en_lote.csx`

**Qué es.** Script C# que, por cada medida seleccionada, crea tres medidas nuevas: `YTD`, `AA` (año anterior) y `Var %`.

**Sintaxis**

```csharp
foreach (var m in Selected.Measures)
    m.Table.AddMeasure("Nombre", "expresión DAX", "Carpeta");
```

**Cómo funciona.** `Selected.Measures` son las medidas seleccionadas en el árbol; `m.DaxObjectName` devuelve `[Nombre]` para armar la fórmula como texto; `AddMeasure` crea la medida en la misma tabla, dentro de la carpeta `Tiempo\<medida>`.

**Cuándo no funciona**
- Si no hay medidas seleccionadas, no hace nada.
- Si ya existe una medida con el mismo nombre, Tabular Editor le agrega un número al final.
- Supone `'Calendario'[Fecha]` marcada como tabla de fechas; si tu calendario se llama distinto, cambia la variable `fechas`.

**Ejemplo** → [scripts/01_inteligencia_tiempo_en_lote.csx](scripts/01_inteligencia_tiempo_en_lote.csx). Seleccionando `[Ventas Totales]`, `[Margen Total]` y `[Unidades]` se crean 9 medidas.

---

### `02_formato_y_carpetas.csx`

**Qué es.** Asigna formato a todas las medidas según su nombre, las mete en una carpeta si no tienen y formatea su código con DAX Formatter.

**Sintaxis**

```csharp
foreach (var m in Model.AllMeasures) { m.FormatString = "0.0 %"; }
Model.AllMeasures.FormatDax();
```

**Cómo funciona.** Recorre `Model.AllMeasures` y aplica reglas simples sobre `m.Name`.

**Cuándo no funciona**
- `FormatDax()` llama al servicio web de DAX Formatter: sin internet falla esa línea (el resto se aplica).
- Las reglas por nombre son simples; revisa medidas con nombres ambiguos.

**Ejemplo** → [scripts/02_formato_y_carpetas.csx](scripts/02_formato_y_carpetas.csx)

---

### `03_exportar_diccionario.csx`

**Qué es.** Exporta nombre, tabla, carpeta, formato, descripción y fórmula de todas las medidas a un archivo TSV.

**Sintaxis**

```csharp
var tsv = ExportProperties(Model.AllMeasures, "Name,Expression");
SaveFile(@"C:\Temp\archivo.tsv", tsv);
```

**Cómo funciona.** `ExportProperties` arma un texto separado por tabulaciones y `SaveFile` lo escribe. Se abre en Excel.

**Cuándo no funciona.** La carpeta de destino debe existir.

**Ejemplo** → [scripts/03_exportar_diccionario.csx](scripts/03_exportar_diccionario.csx)

---

### Grupo de cálculo de inteligencia de tiempo (sin script)

**Qué es.** Una tabla especial cuyos elementos transforman *cualquier* medida (YTD, AA, Var %), sin duplicar medidas.

**Pasos**

1. En Tabular Editor: clic derecho en **Tables → Create → Calculation Group**, nombre `Tiempo`.
2. Clic derecho en el grupo → **Create → Calculation Item** y crear:

```dax
-- Actual
SELECTEDMEASURE()

-- YTD
CALCULATE(SELECTEDMEASURE(), DATESYTD('Calendario'[Fecha]))

-- AA
CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR('Calendario'[Fecha]))

-- Var %
VAR Actual = SELECTEDMEASURE()
VAR Anterior = CALCULATE(SELECTEDMEASURE(), SAMEPERIODLASTYEAR('Calendario'[Fecha]))
RETURN DIVIDE(Actual - Anterior, Anterior)
```

3. Guardar (Ctrl + S). En Power BI, poner la columna del grupo en columnas de una matriz y cualquier medida en valores.

**Cuándo no funciona.** El ítem `Var %` devuelve un porcentaje aunque la medida sea moneda: define una *Format String Expression* en ese ítem (`"0.0 %"`). Desde 2023 los grupos de cálculo también se crean en la vista de modelo de Power BI Desktop.

## Fuentes

- [Documentación de Tabular Editor](https://docs.tabulareditor.com/)
- Microsoft Learn - [Grupos de cálculo](https://learn.microsoft.com/es-es/power-bi/transform-model/calculation-groups)
