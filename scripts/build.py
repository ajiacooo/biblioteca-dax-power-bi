#!/usr/bin/env python3
"""
Genera la biblioteca DAX a partir de los archivos YAML de data/funciones/.

Salidas:
  dax/README.md                    -> índice general (todas las categorías)
  dax/TODAS-LAS-FUNCIONES.md       -> todas las fichas en un solo lugar
  dax/por-sesion.md                -> funciones agrupadas por sesión del curso
  dax/categorias/<nn>-<slug>.md    -> una página por tipo de función
  docs/funciones.json              -> datos para el buscador
  docs/index.html                  -> buscador web con filtros (GitHub Pages)

Uso:
  pip install pyyaml
  python scripts/build.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "data" / "funciones"
DAX = RAIZ / "dax"
CATS = DAX / "categorias"
DOCS = RAIZ / "docs"

SESIONES = {
    1: "Repaso Power BI básico",
    2: "Introducción a DAX",
    3: "Relaciones e iteraciones",
    4: "Inteligencia temporal I",
    5: "Inteligencia temporal II",
    6: "Funciones financieras",
    7: "Funciones estadísticas",
    8: "Creación y manipulación de tablas",
    9: "Integración con Python y R",
    10: "DAX Editor y DAX Studio",
}

CAMPOS = ["nombre", "sesiones", "nivel", "retorna", "uso", "que_es", "sintaxis",
          "parametros", "como_funciona", "cuando_no_funciona", "ejemplo", "resultado",
          "relacionadas"]


def slug_github(texto: str) -> str:
    """Replica cómo GitHub genera los anclajes (#) de los títulos."""
    s = texto.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def a_texto(v) -> str:
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    return str(v)


def celda(t: str) -> str:
    """Escapa barras verticales para no romper tablas markdown."""
    return str(t).replace("|", "\\|")


def cargar() -> list[dict]:
    categorias = []
    for archivo in sorted(DATOS.glob("*.yml")):
        with archivo.open(encoding="utf-8") as f:
            cat = yaml.safe_load(f)
        cat["archivo"] = archivo.stem  # p. ej. 02-filtro
        for fn in cat["funciones"]:
            # YAML convierte TRUE/FALSE en booleanos: se devuelven a texto
            fn["nombre"] = a_texto(fn.get("nombre"))
            fn["relacionadas"] = [a_texto(r) for r in fn.get("relacionadas", [])]
            faltan = [c for c in CAMPOS if c not in fn]
            if faltan:
                sys.exit(f"[{archivo.name}] {fn.get('nombre')} - faltan campos: {faltan}")
            fn["categoria"] = cat["categoria"]
            fn["slug_categoria"] = cat["slug"]
            fn["archivo_categoria"] = cat["archivo"]
            for k in ("que_es", "como_funciona", "resultado"):
                fn[k] = str(fn[k]).strip()
            for k in ("sintaxis", "parametros", "cuando_no_funciona", "ejemplo"):
                fn[k] = str(fn[k]).rstrip()
        categorias.append(cat)
    return categorias


def indice_nombres(categorias):
    idx = {}
    for cat in categorias:
        for fn in cat["funciones"]:
            if fn["nombre"] in idx:
                sys.exit(f"Nombre duplicado: {fn['nombre']}")
            idx[fn["nombre"]] = fn
    return idx


def enlace(nombre, idx, desde_categoria=None, misma_pagina=False):
    fn = idx.get(nombre)
    if not fn:
        return f"`{nombre}`"
    ancla = slug_github(fn["nombre"])
    if misma_pagina:
        return f"[{nombre}](#{ancla})"
    if desde_categoria is not None:
        if fn["archivo_categoria"] == desde_categoria:
            return f"[{nombre}](#{ancla})"
        return f"[{nombre}]({fn['archivo_categoria']}.md#{ancla})"
    return f"[{nombre}](categorias/{fn['archivo_categoria']}.md#{ancla})"


def texto_sesiones(fn):
    if not fn["sesiones"]:
        return "Complementaria"
    return ", ".join(str(s) for s in fn["sesiones"])


def ficha_md(fn, idx, nivel_titulo="###", desde_categoria=None, misma_pagina=False):
    rel = " · ".join(enlace(r, idx, desde_categoria, misma_pagina) for r in fn["relacionadas"])
    return f"""{nivel_titulo} {fn['nombre']}

`{fn['categoria']}` · **Nivel:** {fn['nivel']} · **Devuelve:** {fn['retorna']} · **Se usa en:** {', '.join(fn['uso'])} · **Sesión:** {texto_sesiones(fn)}

**Qué es.** {fn['que_es']}

**Sintaxis**

```dax
{fn['sintaxis']}
```

**Parámetros**

{fn['parametros']}

**Cómo funciona.** {fn['como_funciona']}

**Cuándo no funciona**

{fn['cuando_no_funciona']}

**Ejemplo**

```dax
{fn['ejemplo']}
```

**Resultado.** {fn['resultado']}

**Relacionadas:** {rel}

[↑ volver al índice](#indice)

---
"""


def pagina_categoria(cat, idx):
    filas = "\n".join(
        f"| [{fn['nombre']}](#{slug_github(fn['nombre'])}) | {celda(fn['que_es'])} | {fn['nivel']} | {texto_sesiones(fn)} |"
        for fn in cat["funciones"])
    fichas = "\n".join(ficha_md(fn, idx, desde_categoria=cat["archivo"]) for fn in cat["funciones"])
    return f"""# {cat['categoria']}

[← Biblioteca DAX](../README.md) · [Todas las funciones](../TODAS-LAS-FUNCIONES.md) · [Por sesión](../por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

{cat['descripcion']}

## Indice

| Función | Qué es | Nivel | Sesión |
|---|---|---|---|
{filas}

## Fichas

{fichas}
"""


def pagina_todas(categorias, idx):
    partes = ["""# Todas las funciones DAX

[← Biblioteca DAX](README.md) · [Por sesión](por-sesion.md) · [Buscador con filtros](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

Este archivo reúne **todas las fichas** de la biblioteca, ordenadas por tipo de función.
Usa `Ctrl + F` para buscar, o el [buscador web](https://ajiacooo.github.io/biblioteca-dax-power-bi/) para filtrar por categoría, sesión, nivel o tipo de resultado.

## Indice
"""]
    for cat in categorias:
        nombres = " · ".join(f"[{fn['nombre']}](#{slug_github(fn['nombre'])})" for fn in cat["funciones"])
        partes.append(f"**{cat['categoria']}** ({len(cat['funciones'])}): {nombres}\n")
    for cat in categorias:
        partes.append(f"\n## {cat['categoria']}\n\n{cat['descripcion']}\n")
        partes.extend(ficha_md(fn, idx, misma_pagina=True) for fn in cat["funciones"])
    return "\n".join(partes)


def pagina_por_sesion(categorias, idx):
    todas = [fn for cat in categorias for fn in cat["funciones"]]
    partes = ["""# Funciones por sesión del curso

[← Biblioteca DAX](README.md) · [Todas las funciones](TODAS-LAS-FUNCIONES.md)

Agrupación según el contenido de la guía del Curso Libre Power BI Avanzado. Las funciones marcadas como
**complementarias** no están en el programa, pero completan la referencia.

## Indice
"""]
    partes.append(" · ".join(f"[Sesión {n}](#{slug_github(f'Sesión {n} - {t}')})" for n, t in SESIONES.items())
                  + " · [Complementarias](#complementarias)\n")
    for n, titulo in SESIONES.items():
        fns = [fn for fn in todas if n in fn["sesiones"]]
        partes.append(f"\n## Sesión {n} - {titulo}\n")
        if n == 9:
            partes.append("Esta sesión se trabaja en la sección de [integraciones con Python y R](../integraciones/README.md).\n")
        if not fns:
            continue
        partes.append("| Función | Tipo | Qué es |\n|---|---|---|")
        partes.extend(f"| {enlace(fn['nombre'], idx)} | {fn['categoria']} | {celda(fn['que_es'])} |" for fn in fns)
    comp = [fn for fn in todas if not fn["sesiones"]]
    partes.append("\n## Complementarias\n")
    partes.append("| Función | Tipo | Qué es |\n|---|---|---|")
    partes.extend(f"| {enlace(fn['nombre'], idx)} | {fn['categoria']} | {celda(fn['que_es'])} |" for fn in comp)
    return "\n".join(partes) + "\n"


def pagina_indice(categorias):
    total = sum(len(c["funciones"]) for c in categorias)
    filas = "\n".join(
        f"| [{c['categoria']}](categorias/{c['archivo']}.md) | {len(c['funciones'])} | {celda(c['descripcion'])} |"
        for c in categorias)
    return f"""# Biblioteca DAX

[← Inicio del repositorio](../README.md)

**{total} funciones** documentadas con la misma ficha: qué es, sintaxis, parámetros, cómo funciona,
cuándo no funciona, ejemplo y resultado esperado.

## Tres formas de consultarla

1. **Todo en un solo lugar** → [TODAS-LAS-FUNCIONES.md](TODAS-LAS-FUNCIONES.md)
2. **Por tipo de función** → tabla de abajo, o [por sesión del curso](por-sesion.md)
3. **Con filtros** (categoría, sesión, nivel, qué devuelve, dónde se usa y búsqueda de texto) → [buscador web](https://ajiacooo.github.io/biblioteca-dax-power-bi/)

## Categorías

| Tipo de función | # | De qué se trata |
|---|---|---|
{filas}

## Convenciones de las fichas

- **Devuelve**: `Escalar` (un valor), `Tabla`, `Booleano` (VERDADERO/FALSO) o `Modificador` (solo vive dentro de CALCULATE o de una función de ventana).
- **Se usa en**: Medida, Columna calculada, Tabla calculada, Cálculo visual o Consulta.
- **Sesión**: sesión del curso en la que aparece según la guía; *Complementaria* si no está en el programa.
- Los ejemplos usan el [modelo de ejemplo](../datos/README.md): tablas `Ventas`, `Productos`, `Clientes`, `Calendario` y medidas base como `[Ventas Totales]`.
"""


def construir():
    categorias = cargar()
    idx = indice_nombres(categorias)

    CATS.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    for viejo in CATS.glob("*.md"):
        viejo.unlink()

    for cat in categorias:
        (CATS / f"{cat['archivo']}.md").write_text(pagina_categoria(cat, idx), encoding="utf-8")
    (DAX / "TODAS-LAS-FUNCIONES.md").write_text(pagina_todas(categorias, idx), encoding="utf-8")
    (DAX / "por-sesion.md").write_text(pagina_por_sesion(categorias, idx), encoding="utf-8")
    (DAX / "README.md").write_text(pagina_indice(categorias), encoding="utf-8")

    datos = {
        "sesiones": {str(k): v for k, v in SESIONES.items()},
        "categorias": [{"nombre": c["categoria"], "slug": c["slug"], "archivo": c["archivo"],
                        "descripcion": c["descripcion"], "total": len(c["funciones"])} for c in categorias],
        "funciones": [{k: fn[k] for k in CAMPOS + ["categoria", "slug_categoria", "archivo_categoria"]}
                      for cat in categorias for fn in cat["funciones"]],
    }
    js = json.dumps(datos, ensure_ascii=False, indent=1)
    (DOCS / "funciones.json").write_text(js, encoding="utf-8")

    plantilla = (RAIZ / "scripts" / "plantilla_buscador.html").read_text(encoding="utf-8")
    html = plantilla.replace("/*__DATOS__*/null", json.dumps(datos, ensure_ascii=False))
    (DOCS / "index.html").write_text(html, encoding="utf-8")

    print(f"OK - {len(datos['funciones'])} funciones en {len(categorias)} categorías")


if __name__ == "__main__":
    construir()
