"""
generate_data.py
Genera datos sintéticos de ventas para una tienda gamer colombiana.
Ejecutar una sola vez para producir data/ventas.csv
"""

import pandas as pd
import numpy as np
from datetime import date, timedelta
import random
import os

# Semilla para reproducibilidad
random.seed(42)
np.random.seed(42)

#Catálogo de productos por categoría
CATALOGO = {
    "Monitor": [
        ("Monitor LG UltraGear 27\" 144Hz",  780_000),
        ("Monitor Samsung Odyssey 32\" 165Hz", 1_200_000),
        ("Monitor ASUS ROG 24\" 240Hz",        1_800_000),
        ("Monitor AOC 27\" 4K",                1_500_000),
        ("Monitor BenQ 27.5\" 4K",             2_250_000),
    ],
    "Consola": [
        ("PlayStation 5 Standard",  3_200_000),
        ("Xbox Series X",           3_000_000),
        ("Nintendo Switch OLED",    1_700_000),
        ("PlayStation 5 Digital",   2_700_000),
        ("Xbox Series S",           1_800_000),
        ("Consola Asus ROG Xbox",    900_000),
    ],
    "PC": [
        ("PC Gamer RTX 4070 / i7-13",   8_500_000),
        ("PC Gamer RX 7800XT / Ryzen7", 7_200_000),
        ("PC Gamer AMD RX 7900X",       9_000_000),
        ("PC Gamer Intel i9-13900K",     12_000_000),
        ("Laptop ASUS ROG Zephyrus G14",6_800_000),
        ("Laptop Lenovo Legion 5 Pro",  5_900_000),
        ("Mini PC Intel NUC Gamer",     3_400_000),
    ],
    "Periférico": [
        ("Teclado Mecánico HyperX Alloy",   350_000),
        ("Mouse Logitech G502 X Plus",       280_000),
        ("Audífonos SteelSeries Arctis 7",  480_000),
        ("Headset Razer BlackShark V2",      320_000),
        ("Mousepad XL Razer Gigantus",        85_000),
        ("Webcam Logitech C922 Pro",         380_000),
        ("Control Xbox Series inalámbrico", 250_000),
        ("Control PlayStation DualSense",  350_000),
        ("Control Nintendo Switch Pro",  300_000),
        ("Control ASUS ROG Strix Impact II", 150_000),
        ("Control Inalámbrico Genérico", 80_000),
        ("Teclado Membrana Genérico", 60_000),
        ("Mouse Genérico", 40_000),

    ],
    "Silla": [
        ("Silla Gamer Secretlab Titan",    2_100_000),
        ("Silla Gamer DXRacer Formula",    1_200_000),
        ("Silla Gamer AKRacing Core",      1_500_000),
        ("Silla Ergonómica Herman Miller", 4_800_000),
        ("Silla Gamer Corsair T3 Rush",    1_000_000),
    ],
    "Accesorio": [
        ("Capturadora Elgato HD60 S+",  680_000),
        ("Hub USB-C 7 en 1",             95_000),
        ("Cable HDMI 2.1 3m",            45_000),
        ("Soporte Monitor Doble",        220_000),
        ("UPS APC 1200VA Gamer",         480_000),
        ("Micrófono Blue Yeti USB",      580_000),
        ("Micrófono Genérico USB",        150_000),
        ("Webcam Genérica HD",             120_000),
    ],
}

VENDEDORES = [
    "Carlos Mendoza", "Sofía Ramírez", "Andrés Torres",
    "Valentina López", "Juan Herrera", "Daniela Castro",
    "Miguel Ángel Ruiz", "Camila Gómez", "Santiago Díaz",
    "Isabella Moreno", "Jorge Perez", "Diana Osorio", "Daniela Bustamante"
]

SEDES = ["Bogotá", "Medellín", "Cali", "Barranquilla", "Bucaramanga"]

# Vendedores asignados principalmente a cada sede
SEDE_VENDEDOR = {
    "Bogotá":       ["Carlos Mendoza", "Sofía Ramírez", "Andrés Torres", "Valentina López"],
    "Medellín":     ["Juan Herrera", "Daniela Castro", "Miguel Ángel Ruiz"],
    "Cali":         ["Camila Gómez", "Santiago Díaz"],
    "Barranquilla": ["Isabella Moreno", "Jorge Perez"],
    "Bucaramanga":  ["Diana Osorio", "Daniela Bustamante"],
}

METODOS_PAGO = ["Efectivo", "Tarjeta Crédito", "Tarjeta Débito", "Transferencia", "Cuotas"]

# Generación de registros
def fecha_aleatoria(inicio: date, fin: date) -> date:
    delta = (fin - inicio).days
    return inicio + timedelta(days=random.randint(0, delta))

def generar_ventas(n: int = 300) -> pd.DataFrame:
    registros = []
    fecha_inicio = date(2024, 1, 1)
    fecha_fin    = date(2024, 12, 31)

    for i in range(1, n + 1):
        sede     = random.choice(SEDES)
        vendedor = random.choice(SEDE_VENDEDOR[sede])
        categoria = random.choice(list(CATALOGO.keys()))
        producto, precio_base = random.choice(CATALOGO[categoria])

        # Variación de precio ±5 %
        precio = round(precio_base * random.uniform(0.95, 1.05), -3)

        # Cantidad: periféricos y accesorios se venden en mayor volumen
        if categoria in ("Periférico", "Accesorio"):
            cantidad = random.randint(1, 5)
        else:
            cantidad = random.randint(1, 2)

        total       = round(precio * cantidad, 2)
        fecha       = fecha_aleatoria(fecha_inicio, fecha_fin)
        metodo_pago = random.choice(METODOS_PAGO)

        registros.append({
            "id":          i,
            "vendedor":    vendedor,
            "sede":        sede,
            "producto":    producto,
            "categoria":   categoria,
            "cantidad":    cantidad,
            "precio":      precio,
            "total":       total,
            "fecha":       fecha.isoformat(),   # "YYYY-MM-DD"
            "metodo_pago": metodo_pago,
        })

    return pd.DataFrame(registros)

#Main
if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = generar_ventas(300)
    df.to_csv("data/ventas.csv", index=False, encoding="utf-8")

    print(f" CSV generado: data/ventas.csv  ({len(df)} filas)")
    print("\nMuestra:")
    print(df.head(5).to_string(index=False))
    print("\nResumen por sede:")
    print(df.groupby("sede")["total"].sum().apply(lambda x: f"${x:,.0f}"))
