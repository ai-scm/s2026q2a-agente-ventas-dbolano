"""
tools/export_tool.py
Herramienta para exportar un DataFrame a CSV o Excel.
Guarda los archivos en la carpeta outputs/files/.
"""

import pandas as pd
import os
from datetime import datetime

OUTPUT_DIR = "outputs/files"


def _preparar_ruta(nombre_base: str, extension: str) -> str:
    """Construye la ruta de salida asegurando que el directorio exista."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Si el nombre ya trae extensión, la respetamos; si no, la agregamos
    if not nombre_base.endswith(f".{extension}"):
        nombre_archivo = f"{nombre_base}.{extension}"
    else:
        nombre_archivo = nombre_base
    return os.path.join(OUTPUT_DIR, nombre_archivo)


def exportar_csv(df: pd.DataFrame, nombre: str = "resultado") -> str:
    """
    Exporta un DataFrame a un archivo CSV.

    Args:
        df     : DataFrame a exportar.
        nombre : Nombre del archivo (sin extensión).

    Returns:
        Ruta del archivo guardado.
    """
    ruta = _preparar_ruta(nombre, "csv")
    df.to_csv(ruta, index=False, encoding="utf-8-sig")  # utf-8-sig para compatibilidad con Excel
    print(f"CSV guardado: {ruta}  ({len(df)} filas)")
    return ruta


def exportar_excel(df: pd.DataFrame, nombre: str = "resultado", hoja: str = "Datos") -> str:
    """
    Exporta un DataFrame a un archivo Excel (.xlsx).

    Args:
        df     : DataFrame a exportar.
        nombre : Nombre del archivo (sin extensión).
        hoja   : Nombre de la hoja dentro del Excel.

    Returns:
        Ruta del archivo guardado.
    """
    ruta = _preparar_ruta(nombre, "xlsx")
    with pd.ExcelWriter(ruta, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name=hoja, index=False)
        # Ajuste automático de ancho de columnas
        ws = writer.sheets[hoja]
        for col in ws.columns:
            max_len = max(len(str(cell.value or "")) for cell in col)
            ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 40)

    print(f"Excel guardado: {ruta}  ({len(df)} filas)")
    return ruta


def exportar(df: pd.DataFrame, nombre: str = "resultado", formato: str = "csv") -> str:
    """
    Función unificada de exportación. Detecta el formato y llama la función correcta.

    Args:
        df      : DataFrame a exportar.
        nombre  : Nombre del archivo.
        formato : "csv" o "excel" / "xlsx".

    Returns:
        Ruta del archivo guardado.
    """
    fmt = formato.lower().strip()
    if fmt in ("excel", "xlsx"):
        return exportar_excel(df, nombre)
    else:
        return exportar_csv(df, nombre)


#Prueba independiente
if __name__ == "__main__":
    df_prueba = pd.DataFrame({
        "vendedor": ["Carlos Mendoza", "Sofía Ramírez", "Juan Herrera", "Camila Gómez"],
        "sede":     ["Bogotá", "Bogotá", "Medellín", "Cali"],
        "total_ventas": [45_200_000, 38_900_000, 31_500_000, 22_100_000],
    })

    ruta_csv   = exportar_csv(df_prueba,   nombre="ventas_por_vendedor")
    ruta_excel = exportar_excel(df_prueba, nombre="ventas_por_vendedor")

    print("\n export_tool funcionando correctamente.")
    print(f"   CSV   → {ruta_csv}")
    print(f"   Excel → {ruta_excel}")