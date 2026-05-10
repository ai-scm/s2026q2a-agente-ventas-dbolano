"""
tools/sql_tool.py
Herramienta para ejecutar consultas SQL sobre la base de datos de ventas.
Devuelve los resultados como un DataFrame de pandas.
"""

import sqlite3
import pandas as pd

DB_PATH = "db/ventas.db"

# Schema de la tabla(para contexto del agente)
SCHEMA = """
Tabla: ventas
Columnas:
  - id          INTEGER  : ID único de la venta
  - vendedor    TEXT     : Nombre del vendedor
  - sede        TEXT     : Ciudad (Bogotá, Medellín, Cali, Barranquilla, Bucaramanga)
  - producto    TEXT     : Nombre del producto
  - categoria   TEXT     : Categoría (Monitor, Consola, PC, Periférico, Silla, Accesorio)
  - cantidad    INTEGER  : Unidades vendidas
  - precio      REAL     : Precio unitario en pesos colombianos
  - total       REAL     : cantidad × precio
  - fecha       TEXT     : Fecha en formato YYYY-MM-DD
  - metodo_pago TEXT     : (Efectivo, Tarjeta Crédito, Tarjeta Débito, Transferencia, Cuotas)
"""


def ejecutar_sql(query: str) -> pd.DataFrame:
    """
    Ejecuta una consulta SQL y devuelve los resultados como DataFrame.

    Args:
        query: Consulta SQL válida sobre la tabla `ventas`.

    Returns:
        DataFrame con los resultados. Vacío si no hay resultados.

    Raises:
        ValueError: Si la consulta está vacía.
        sqlite3.Error: Si hay un error de sintaxis SQL.
    """
    if not query or not query.strip():
        raise ValueError("La consulta SQL no puede estar vacía.")

    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(query, conn)

    return df


def obtener_schema() -> str:
    """Devuelve el schema de la tabla como string (útil para el system prompt del agente)."""
    return SCHEMA.strip()


# Prueba independiente
if __name__ == "__main__":
    pruebas = [
        ("Total de registros", "SELECT COUNT(*) AS total FROM ventas;"),
        ("Top 5 productos más vendidos", """
            SELECT producto, SUM(cantidad) AS total_vendido
            FROM ventas
            GROUP BY producto
            ORDER BY total_vendido DESC
            LIMIT 5;
        """),
        ("Ventas por sede", """
            SELECT sede, SUM(total) AS ingresos
            FROM ventas
            GROUP BY sede
            ORDER BY ingresos DESC;
        """),
    ]

    for nombre, query in pruebas:
        print(f"\n🔍 {nombre}")
        print("-" * 40)
        df = ejecutar_sql(query)
        print(df.to_string(index=False))

    print("\nsql_tool funcionando correctamente.")