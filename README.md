# Biblioteca DAX · Power BI Avanzado

Repositorio de apoyo del **Curso Libre Power BI Avanzado** (Facultad de Ciencias Económicas, Universidad Nacional de Colombia).
Reúne todas las funciones DAX del curso, las que faltaban para completar la referencia, y los instructivos para
integrar Power BI con Python, R y otros programas.

**[🔎 Abrir el buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)**

---

## Qué hay aquí

| Sección | Contenido |
|---|---|
| [**Biblioteca DAX**](dax/README.md) | 277 funciones en 18 categorías, cada una con la misma ficha |
| ↳ [Todas las funciones](dax/TODAS-LAS-FUNCIONES.md) | Todo en un solo archivo |
| ↳ [Por categoría](dax/README.md#categorías) | Agregación, filtro, texto, lógicas, iteradores, fechas, inteligencia de tiempo, financieras, estadísticas, tablas, ventana… |
| ↳ [Por sesión del curso](dax/por-sesion.md) | Qué funciones corresponden a cada una de las 10 sesiones |
| ↳ [Buscador web](https://ajiacooo.github.io/biblioteca-dax-power-bi/) | Filtros por tipo, sesión, nivel, qué devuelve y dónde se usa, más búsqueda de texto |
| [**Integraciones**](integraciones/README.md) | Python, R, Fabric, DAX Studio, Tabular Editor, Power Query M, Excel, SQL, Kobo Toolbox, Google Sheets, mapas, Power Automate, API REST y Git |
| [**Modelo de ejemplo**](datos/README.md) | Datos ficticios (ventas, productos, clientes, metas) para probar cada ejemplo |

## La ficha de cada función

Todas las funciones y scripts siguen la misma estructura:

1. **Qué es** - para qué sirve, en una o dos frases.
2. **Sintaxis** - cómo se escribe, con sus parámetros.
3. **Cómo funciona** - qué hace por dentro (contexto de fila, de filtro, transición de contexto…).
4. **Cuándo no funciona** - errores típicos, limitaciones y trampas.
5. **Ejemplo** - código listo para copiar sobre el modelo de ejemplo, con el resultado esperado.

Además: nivel (básico, intermedio, avanzado), qué devuelve (escalar, tabla, booleano, modificador), dónde se usa
(medida, columna calculada, tabla calculada, cálculo visual, consulta), sesión del curso y funciones relacionadas.

## Empezar en 5 minutos

1. Descarga el repositorio (**Code → Download ZIP**) o clónalo.
2. Sigue [datos/README.md](datos/README.md) para cargar el modelo de ejemplo en Power BI Desktop.
3. Crea las [medidas base](datos/medidas_base.dax).
4. Busca cualquier función en el [buscador](https://ajiacooo.github.io/biblioteca-dax-power-bi/) y copia su ejemplo.

## Estructura del repositorio

```
├── data/funciones/        ← FUENTE: un archivo YAML por categoría (aquí se editan las fichas)
├── dax/                   ← generado: índice, todas las funciones, por sesión y por categoría
├── docs/                  ← generado: buscador web (GitHub Pages) y funciones.json
├── integraciones/         ← instructivos y scripts (Python, R, DAX Studio, M, SQL, …)
├── datos/                 ← modelo de ejemplo (CSV) y medidas base
└── scripts/               ← build.py (genera dax/ y docs/) y generar_datos.py
```

## Agregar o corregir una función

1. Edita el archivo de su categoría en [`data/funciones/`](data/funciones/) (o copia una ficha existente como plantilla).
2. Si trabajas en tu computador: `pip install pyyaml` y `python scripts/build.py`.
3. Si editas directamente en GitHub, no hace falta nada más: la acción [`construir.yml`](.github/workflows/construir.yml) regenera las páginas y el buscador al guardar.

Plantilla de ficha:

```yaml
  - nombre: NOMBREFUNCION
    sesiones: [3]                 # [] si es complementaria
    nivel: Intermedio             # Básico | Intermedio | Avanzado
    retorna: Escalar              # Escalar | Tabla | Booleano | Modificador
    uso: [Medida]                 # Medida | Columna calculada | Tabla calculada | Cálculo visual | Consulta
    que_es: >-
      Una o dos frases.
    sintaxis: |
      NOMBREFUNCION(<arg1> [, <arg2>])
    parametros: |
      - **arg1**: descripción.
    como_funciona: >-
      Explicación.
    cuando_no_funciona: |
      - Caso 1.
    ejemplo: |
      Medida = NOMBREFUNCION(...)
    resultado: >-
      Qué se obtiene.
    relacionadas: [CALCULATE, FILTER]
```

## Referencias

- Microsoft Learn - [Referencia de funciones DAX](https://learn.microsoft.com/es-es/dax/dax-function-reference)
- Microsoft Learn - [Funciones de inteligencia de tiempo](https://learn.microsoft.com/es-es/dax/time-intelligence-functions-dax)
- Microsoft Learn - [Funciones de manipulación de tablas](https://learn.microsoft.com/es-es/dax/table-manipulation-functions-dax)
- [DAX Studio](https://daxstudio.org/) · [SQLBI - DAX Guide](https://dax.guide/)
