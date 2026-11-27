#!/usr/bin/env python3
"""
Genera el modelo de ejemplo (datos ficticios) que usan las fichas de la biblioteca.
Siempre produce los mismos datos (semilla fija), así los resultados son replicables.

Uso:
  python scripts/generar_datos.py
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(2026)
SALIDA = Path(__file__).resolve().parent.parent / "datos"
SALIDA.mkdir(exist_ok=True)

CATALOGO = {
    "Bicicletas": [("Montaña", ["Rojo", "Negro", "Azul"], 2_800_000), ("Ruta", ["Negro", "Blanco"], 4_500_000),
                   ("Urbana", ["Azul", "Verde"], 1_600_000)],
    "Accesorios": [("Cascos", ["Negro", "Rojo"], 180_000), ("Luces", ["Negro"], 65_000),
                   ("Candados", ["Negro"], 90_000)],
    "Ropa": [("Jerseys", ["Rojo", "Azul", "Blanco"], 150_000), ("Guantes", ["Negro"], 55_000)],
    "Componentes": [("Llantas", ["Negro"], 120_000), ("Frenos", ["Negro"], 210_000), ("Cadenas", ["Plata"], 95_000)],
}
CIUDADES = [("Bogotá", 0.38), ("Medellín", 0.2), ("Cali", 0.14), ("Barranquilla", 0.1),
            ("Bucaramanga", 0.08), ("Cartagena", 0.05), ("Pereira", 0.05)]
SEGMENTOS = [("Persona", 0.7), ("Empresa", 0.2), ("Gobierno", 0.1)]
NOMBRES = ["Ana", "Luis", "Camila", "Andrés", "Valentina", "Juan", "Laura", "Santiago", "Daniela", "Felipe",
           "Mariana", "Sebastián", "Paula", "Nicolás", "Sara", "Mateo", "Juliana", "David", "Isabella", "Tomás"]
APELLIDOS = ["Gómez", "Rodríguez", "Martínez", "López", "García", "Pérez", "Díaz", "Ramírez", "Torres", "Rojas",
             "Vargas", "Moreno", "Castro", "Ortiz", "Suárez", "Gutiérrez", "Herrera", "Cárdenas"]


def elegir(pares):
    r, acum = random.random(), 0
    for v, p in pares:
        acum += p
        if r <= acum:
            return v
    return pares[-1][0]


def escribir(nombre, campos, filas):
    with (SALIDA / nombre).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(campos)
        w.writerows(filas)
    print(f"{nombre}: {len(filas)} filas")


# Productos
productos, pid = [], 100
for cat, subs in CATALOGO.items():
    for sub, colores, base in subs:
        for i, color in enumerate(colores):
            for linea in ["Básico", "Pro"]:
                pid += 1
                precio = int(round(base * (1.0 if linea == "Básico" else 1.45) * random.uniform(0.9, 1.1), -3))
                productos.append([pid, f"{sub} {linea} {color}", cat, sub, color, precio,
                                  f"{cat[:3].upper()}-{'PRO' if linea == 'Pro' else 'BAS'}-{pid}"])
escribir("productos.csv", ["IdProducto", "Producto", "Categoria", "Subcategoria", "Color", "Precio", "SKU"], productos)

# Clientes
clientes = []
for cid in range(1, 401):
    nombre = f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)}"
    registro = date(2022, 1, 1) + timedelta(days=random.randint(0, 1000))
    nacimiento = date(1960, 1, 1) + timedelta(days=random.randint(0, 16000))
    usuario = nombre.lower().replace(" ", ".").translate(str.maketrans("áéíóúñ", "aeioun"))
    dominio = random.choice(["gmail.com", "unal.edu.co", "outlook.com", "empresa.com.co"])
    clientes.append([cid, nombre, elegir(CIUDADES), elegir(SEGMENTOS), registro.isoformat(),
                     nacimiento.isoformat(), f"{usuario}{cid}@{dominio}"])
escribir("clientes.csv", ["IdCliente", "Cliente", "Ciudad", "Segmento", "FechaRegistro", "FechaNacimiento", "Correo"],
         clientes)

# Ventas (2024-2025) con estacionalidad: más ventas en diciembre y a mitad de año
ventas, vid = [], 10000
inicio, fin = date(2024, 1, 1), date(2025, 12, 31)
dia = inicio
while dia <= fin:
    factor = 1.0 + (0.6 if dia.month == 12 else 0) + (0.25 if dia.month in (6, 7) else 0) + (0.15 if dia.year == 2025 else 0)
    n = max(0, int(random.gauss(3.2 * factor, 1.2)))
    for _ in range(n):
        vid += 1
        prod = random.choice(productos)
        cli = random.choice(clientes)
        cantidad = random.choice([1, 1, 1, 2, 2, 3, 4, 6]) if prod[2] != "Bicicletas" else random.choice([1, 1, 2])
        precio = prod[5]
        descuento = random.choice([0, 0, 0, 0.05, 0.1]) if cli[3] != "Persona" else random.choice([0, 0, 0, 0, 0.05])
        monto = round(cantidad * precio * (1 - descuento))
        costo = round(cantidad * precio * random.uniform(0.55, 0.72))
        envio = dia + timedelta(days=random.choice([0, 1, 1, 2, 2, 3, 5, 8]))
        ventas.append([vid, dia.isoformat(), envio.isoformat(), prod[0], cli[0], cantidad, precio,
                       descuento if descuento else "", monto, costo])
    dia += timedelta(days=1)
escribir("ventas.csv", ["IdVenta", "Fecha", "FechaEnvio", "IdProducto", "IdCliente", "Cantidad", "PrecioUnitario",
                        "Descuento", "Monto", "Costo"], ventas)

# Metas mensuales (sin relación directa: se usan con TREATAS)
metas = []
for anio in (2024, 2025):
    for mes in range(1, 13):
        reales = sum(v[8] for v in ventas if v[1].startswith(f"{anio}-{mes:02d}"))
        metas.append([f"{anio}-{mes:02d}", int(round(reales * random.uniform(0.9, 1.15), -5))])
escribir("metas.csv", ["AñoMes", "Meta"], metas)

# Flujos de un proyecto (para XNPV y XIRR)
escribir("flujos_proyecto.csv", ["Periodo", "Fecha", "Valor"], [
    [0, "2025-01-01", -100_000_000], [1, "2025-12-31", 30_000_000],
    [2, "2026-12-31", 40_000_000], [3, "2027-12-31", 50_000_000]])
