"""
setup_db.py
Lee data/ventas.csv y crea db/ventas.db con la tabla `ventas`.
Ejecutar una sola vez (o cada vez que quieras resetear la DB).
"""

import sqlite3
import pandas as pd
import os

CSV_PATH = "data/ventas.csv"
DB_PATH  = "db/ventas.db"

# Leer CSV 
def cargar_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["fecha"])
    # Garantizar tipos correctos
    df["id"]       = df["id"].astype(int)
    df["cantidad"] = df["cantidad"].astype(int)
    df["precio"]   = df["precio"].astype(float)
    df["total"]    = df["total"].astype(float)
    df["fecha"]    = df["fecha"].dt.strftime("%Y-%m-%d")  # guardar como texto ISO
    return df

#Crear tabla en SQLite
DDL = """
CREATE TABLE IF NOT EXISTS ventas (
    id          INTEGER PRIMARY KEY,
    vendedor    TEXT    NOT NULL,
    sede        TEXT    NOT NULL,
    producto    TEXT    NOT NULL,
    categoria   TEXT    NOT NULL,
    cantidad    INTEGER NOT NULL,
    precio      REAL    NOT NULL,
    total       REAL    NOT NULL,
    fecha       TEXT    NOT NULL,   -- formato YYYY-MM-DD
    metodo_pago TEXT    NOT NULL
);
"""

def crear_db(df: pd.DataFrame, db_path: str) -> None:
    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    with sqlite3.connect(db_path) as conn:
        conn.execute("DROP TABLE IF EXISTS ventas;")  # reset limpio
        conn.execute(DDL)
        df.to_sql("ventas", conn, if_exists="append", index=False)
        conn.commit()

# Verificación rápida
def verificar_db(db_path: str) -> None:
    with sqlite3.connect(db_path) as conn:
        total_filas = conn.execute("SELECT COUNT(*) FROM ventas;").fetchone()[0]
        sedes       = conn.execute("SELECT DISTINCT sede FROM ventas;").fetchall()
        muestra     = conn.execute("SELECT * FROM ventas LIMIT 3;").fetchall()

    print(f"\n Base de datos creada: {db_path}")
    print(f"   Total de registros : {total_filas}")
    print(f"   Sedes encontradas  : {[s[0] for s in sedes]}")
    print("\n   Muestra (3 filas):")
    cols = ["id","vendedor","sede","producto","categoria","cantidad","precio","total","fecha","metodo_pago"]
    for fila in muestra:
        print("  ", dict(zip(cols, fila)))

#Main
if __name__ == "__main__":
    print(" Leyendo CSV...")
    df = cargar_csv(CSV_PATH)

    print("  Creando base de datos SQLite...")
    crear_db(df, DB_PATH)

    verificar_db(DB_PATH)
    print("\n Listo. Puedes continuar con la Etapa 2 (tools).")
