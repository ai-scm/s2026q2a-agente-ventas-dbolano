"""
tools/chart_tool.py
Herramienta para generar gráficos a partir de un DataFrame.
Guarda los gráficos en la carpeta outputs/charts/.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os
from datetime import datetime

OUTPUT_DIR = "outputs/charts"


def _preparar_salida() -> str:
    """Crea el directorio de salida si no existe y devuelve la ruta."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return timestamp


def grafico_barras(df: pd.DataFrame, col_x: str, col_y: str, titulo: str = "") -> str:
    """
    Genera un gráfico de barras.

    Args:
        df     : DataFrame con los datos.
        col_x  : Columna para el eje X (categorías).
        col_y  : Columna para el eje Y (valores numéricos).
        titulo : Título del gráfico.

    Returns:
        Ruta del archivo de imagen guardado.
    """
    ts = _preparar_salida()
    ruta = os.path.join(OUTPUT_DIR, f"barras_{ts}.png")

    fig, ax = plt.subplots(figsize=(10, 5))
    colores = plt.cm.viridis([i / len(df) for i in range(len(df))])

    ax.bar(df[col_x].astype(str), df[col_y], color=colores, edgecolor="white")
    ax.set_title(titulo or f"{col_y} por {col_x}", fontsize=14, fontweight="bold")
    ax.set_xlabel(col_x, fontsize=11)
    ax.set_ylabel(col_y, fontsize=11)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(ruta, dpi=150)
    plt.close()

    print(f"Gráfico de barras guardado: {ruta}")
    return ruta


def grafico_torta(df: pd.DataFrame, col_etiqueta: str, col_valor: str, titulo: str = "") -> str:
    """
    Genera un gráfico de torta (pie chart).

    Args:
        df           : DataFrame con los datos.
        col_etiqueta : Columna con las etiquetas de cada sector.
        col_valor    : Columna con los valores numéricos.
        titulo       : Título del gráfico.

    Returns:
        Ruta del archivo de imagen guardado.
    """
    ts = _preparar_salida()
    ruta = os.path.join(OUTPUT_DIR, f"torta_{ts}.png")

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(
        df[col_valor],
        labels=df[col_etiqueta].astype(str),
        autopct="%1.1f%%",
        startangle=140,
        colors=plt.cm.Set3.colors[:len(df)],
    )
    ax.set_title(titulo or f"Distribución de {col_valor}", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(ruta, dpi=150)
    plt.close()

    print(f"🥧 Gráfico de torta guardado: {ruta}")
    return ruta


def grafico_linea(df: pd.DataFrame, col_x: str, col_y: str, titulo: str = "") -> str:
    """
    Genera un gráfico de línea (útil para series de tiempo).

    Args:
        df     : DataFrame con los datos.
        col_x  : Columna para el eje X (fechas o categorías ordenadas).
        col_y  : Columna para el eje Y (valores numéricos).
        titulo : Título del gráfico.

    Returns:
        Ruta del archivo de imagen guardado.
    """
    ts = _preparar_salida()
    ruta = os.path.join(OUTPUT_DIR, f"linea_{ts}.png")

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df[col_x].astype(str), df[col_y], marker="o", linewidth=2, color="#4C72B0")
    ax.fill_between(range(len(df)), df[col_y], alpha=0.1, color="#4C72B0")
    ax.set_title(titulo or f"{col_y} a lo largo de {col_x}", fontsize=14, fontweight="bold")
    ax.set_xlabel(col_x, fontsize=11)
    ax.set_ylabel(col_y, fontsize=11)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(ruta, dpi=150)
    plt.close()

    print(f"Gráfico de línea guardado: {ruta}")
    return ruta


#Prueba independiente
if __name__ == "__main__":
    # Datos de prueba sin necesitar la DB
    df_barras = pd.DataFrame({
        "producto": ["PC Gamer RTX", "PS5", "Monitor LG", "Silla Secretlab", "Teclado HyperX"],
        "total_vendido": [45, 38, 30, 22, 18],
    })

    df_torta = pd.DataFrame({
        "sede":     ["Bogotá", "Medellín", "Cali", "Barranquilla", "Bucaramanga"],
        "ingresos": [42000000, 31000000, 21000000, 15000000, 11000000],
    })

    df_linea = pd.DataFrame({
        "mes":     ["Ene", "Feb", "Mar", "Abr", "May", "Jun"],
        "ventas":  [12000000, 15000000, 11000000, 18000000, 22000000, 19000000],
    })

    grafico_barras(df_barras, "producto", "total_vendido", "Top 5 Productos Más Vendidos")
    grafico_torta(df_torta,   "sede",     "ingresos",      "Ingresos por Sede")
    grafico_linea(df_linea,   "mes",      "ventas",        "Ventas Mensuales 2024")

    print("\nchart_tool funcionando correctamente.")
    print(f"   Revisa la carpeta: {OUTPUT_DIR}/")