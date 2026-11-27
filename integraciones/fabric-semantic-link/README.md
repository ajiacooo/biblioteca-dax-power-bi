# Microsoft Fabric: notebooks y Semantic Link

[← Integraciones](../README.md)

**Qué es.** *Semantic Link* (paquete de Python `sempy`) conecta los notebooks de Microsoft Fabric con los
modelos semánticos de Power BI. Permite leer tablas, listar medidas y **evaluar medidas DAX desde Python**, de modo
que el análisis en Python usa exactamente los mismos números que el informe.

**Por qué importa ahora.** Microsoft anunció el retiro de los objetos visuales de Python y R en mayo de 2027 y
recomienda los notebooks de Fabric como alternativa para análisis avanzado. Esta es la ruta "moderna" de la sesión 9.

---

## Paso a paso

1. Tener acceso a una capacidad de Fabric (de la organización o una **prueba gratuita de Fabric** desde [app.fabric.microsoft.com](https://app.fabric.microsoft.com)).
2. Publicar el informe con el modelo de ejemplo en un área de trabajo asignada a esa capacidad.
3. En el área de trabajo: **Nuevo elemento → Notebook**.
4. Pegar el código de [`semantic_link_notebook.py`](semantic_link_notebook.py) en celdas y cambiar `MODELO`.
5. Ejecutar celda por celda (Shift + Enter). `sempy` ya viene instalado.

---

## Fichas

### `fabric.list_measures(modelo)`

**Qué es.** Lista las medidas del modelo con tabla, expresión DAX y formato.

**Cuándo no funciona.** Si el nombre del modelo no coincide exactamente o el modelo está en otra área de trabajo sin indicar `workspace=`.

---

### `fabric.read_table(modelo, tabla)`

**Qué es.** Trae una tabla del modelo como `FabricDataFrame` (compatible con pandas).

**Cuándo no funciona.** Tablas muy grandes: mejor agregar con `evaluate_measure` o `evaluate_dax` en lugar de traer todo.

---

### `fabric.evaluate_measure(modelo, measure, groupby_columns)`

**Qué es.** Calcula una o varias medidas agrupadas por columnas, sin escribir DAX.

**Sintaxis**

```python
fabric.evaluate_measure(modelo, measure=["Ventas Totales"], groupby_columns=["Calendario[Año]"])
```

**Cómo funciona.** SemPy arma la consulta DAX y la ejecuta en el modelo; la respuesta respeta relaciones, medidas y seguridad del modelo.

**Cuándo no funciona.** Las columnas se escriben como `Tabla[Columna]`; los nombres de medidas sin corchetes.

---

### `fabric.evaluate_dax(modelo, consulta)`

**Qué es.** Ejecuta una consulta DAX completa (`EVALUATE …`) y devuelve un DataFrame.

**Cómo funciona.** Igual que en [DAX Studio](../dax-studio/README.md), pero el resultado queda en Python para seguir el análisis.

**Cuándo no funciona.** Las columnas del resultado se llaman con corchetes (`"[Ventas]"`, `"Calendario[AñoMes]"`); renombrarlas antes de trabajar.

## Fuentes

- Microsoft Learn - [¿Qué es Semantic Link?](https://learn.microsoft.com/es-es/fabric/data-science/semantic-link-overview)
- Microsoft Learn - [Retiro de objetos visuales de R y Python](https://learn.microsoft.com/power-bi/connect-data/desktop-python-visuals)
