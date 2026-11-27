# Git y GitHub con proyectos de Power BI (.pbip)

[← Integraciones](../README.md)

**Qué es.** Guardar un informe como **Proyecto de Power BI (`.pbip`)** en vez de `.pbix`. El proyecto es una
carpeta de archivos de texto (el modelo en **TMDL**, el informe en JSON/PBIR) que Git puede versionar: se ve
exactamente qué medida cambió, quién la cambió y cuándo, y se puede volver atrás.

| `.pbix` | `.pbip` |
|---|---|
| Un archivo binario | Una carpeta con archivos de texto |
| Git solo sabe que "cambió" | Git muestra la línea de DAX que cambió |
| Difícil trabajar entre varios | Se trabaja en ramas y se fusionan cambios |

---

## Paso a paso

1. Power BI Desktop → **Archivo → Guardar como → Proyecto de Power BI (*.pbip)**. Se crea:

```
MiInforme.pbip                      <- se abre con doble clic
MiInforme.Report/                   <- páginas y visuales
MiInforme.SemanticModel/
    definition/
        tables/Ventas.tmdl          <- columnas y MEDIDAS de la tabla Ventas
        relationships.tmdl
        functions.tmdl              <- funciones DAX definidas por el usuario (UDF)
.gitignore                          <- Power BI lo crea solo
```

2. Revisar que el `.gitignore` excluya caché y configuración local (ver [`gitignore-pbip.txt`](gitignore-pbip.txt)).
3. En una terminal dentro de la carpeta:

```bash
git init
git add .
git commit -m "Versión inicial del informe"
```

4. Crear un repositorio en GitHub y subirlo:

```bash
git remote add origin https://github.com/TU_USUARIO/mi-informe.git
git branch -M main
git push -u origin main
```

5. Flujo diario: cambiar en Power BI → **guardar** → `git add .` → `git commit -m "Agrega medida Ventas YTD"` → `git push`.

---

## Fichas

### Ver el historial de una medida

**Qué es.** Saber cómo cambió una fórmula a lo largo del tiempo.

**Sintaxis**

```bash
git log -p -- "MiInforme.SemanticModel/definition/tables/Ventas.tmdl"
```

**Cómo funciona.** En TMDL cada medida es un bloque de texto (`measure 'Ventas YTD' = ...`), así que el *diff* muestra solo las líneas que cambiaron.

**Cuándo no funciona.** Si el modelo se guardó en el formato antiguo (`model.bim`, un solo JSON enorme), el diff es difícil de leer: activar **Opciones → Características en versión preliminar → Almacenar el modelo semántico con el formato TMDL** si tu versión aún lo muestra como opción.

---

### Editar medidas como texto (vista TMDL)

**Qué es.** La **vista TMDL** de Power BI Desktop (icono `</>` a la izquierda) permite ver y editar el modelo como código, pegar varias medidas a la vez y aplicarlas.

**Ejemplo**

```tmdl
createOrReplace
    ref table Ventas
        measure 'Ventas Totales' = SUM(Ventas[Monto])
            formatString: $ #,0
        measure 'Margen %' = DIVIDE([Ventas Totales] - [Costo Total], [Ventas Totales])
            formatString: 0.0 %
```

**Cuándo no funciona.** La indentación importa (tabulaciones o espacios consistentes); un error de sangría impide aplicar el script.

---

### Buenas prácticas

- No subir datos confidenciales: el `.pbip` no guarda los datos importados (están en `cache.abf`, que se excluye), pero sí las **consultas** y, a veces, rutas internas.
- Nunca guardar tokens o contraseñas en consultas M dentro del repositorio (ver [Kobo Toolbox](../kobo-toolbox/README.md)): usar parámetros y dejarlos vacíos antes de subir.
- Un commit por cambio lógico ("Agrega medidas de inteligencia de tiempo"), no uno al final del semestre.

## Fuentes

- Microsoft Learn - [Proyectos de Power BI Desktop (PBIP)](https://learn.microsoft.com/es-es/power-bi/developer/projects/projects-overview)
- Microsoft Learn - [Vista TMDL](https://learn.microsoft.com/es-es/power-bi/transform-model/desktop-tmdl-view)
