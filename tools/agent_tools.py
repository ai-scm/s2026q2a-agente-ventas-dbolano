"""
tools/agent_tools.py
Envuelve las tools existentes como herramientas de LangChain/LangGraph.
El agente llama estas funciones cuando lo decide el LLM.
"""

import json
import pandas as pd
from langchain_core.tools import tool

from tools.sql_tool    import ejecutar_sql
from tools.chart_tool  import grafico_barras, grafico_torta, grafico_linea
from tools.export_tool import exportar


# ── Tool 1: SQL ──────────────────────────────────────────────────────────────
@tool
def tool_sql(query: str) -> str:
    """
    Ejecuta una consulta SQL sobre la tabla `ventas` y devuelve los resultados.
    se usa  para responder cualquier pregunta sobre datos de ventas.
    La tabla tiene columnas: id, vendedor, sede, producto, categoria,
    cantidad, precio, total, fecha, metodo_pago.
    Devuelve los resultados como JSON string.
    """
    try:
        df = ejecutar_sql(query)
        if df.empty:
            return "La consulta no devolvió resultados."
        # Guardamos el DataFrame en el estado global para que otras tools lo usen
        _estado["ultimo_df"]     = df
        _estado["ultima_query"]  = query
        return df.to_json(orient="records", force_ascii=False)
    except Exception as e:
        return f"Error al ejecutar SQL: {str(e)}"


# ── Tool 2: Gráfico ──────────────────────────────────────────────────────────
@tool
def tool_grafico(tipo: str, col_x: str, col_y: str, titulo: str = "") -> str:
    """
    Genera un gráfico a partir de los últimos resultados SQL obtenidos.
    Llama esta tool DESPUÉS de tool_sql.
    
    Args:
        tipo  : Tipo de gráfico — "barras", "torta" o "linea".
        col_x : Nombre de la columna para el eje X o etiquetas.
        col_y : Nombre de la columna para el eje Y o valores.
        titulo: Título opcional del gráfico.
    
    Returns:
        Ruta del archivo de imagen generado.
    """
    df = _estado.get("ultimo_df")
    if df is None or df.empty:
        return "No hay datos disponibles. Ejecuta tool_sql primero."

    try:
        tipo = tipo.lower().strip()
        if tipo == "barras":
            ruta = grafico_barras(df, col_x, col_y, titulo)
        elif tipo == "torta":
            ruta = grafico_torta(df, col_x, col_y, titulo)
        elif tipo == "linea":
            ruta = grafico_linea(df, col_x, col_y, titulo)
        else:
            return f"Tipo de gráfico '{tipo}' no reconocido. Usa: barras, torta, linea."
        return f"Gráfico generado correctamente: {ruta}"
    except Exception as e:
        return f"Error al generar gráfico: {str(e)}"


# ── Tool 3: Exportar ─────────────────────────────────────────────────────────
@tool
def tool_exportar(nombre: str, formato: str = "csv") -> str:
    """
    Exporta los últimos resultados SQL a un archivo CSV o Excel.
    Llama esta tool DESPUÉS de tool_sql.

    Args:
        nombre  : Nombre del archivo a guardar (sin extensión).
        formato : "csv" o "excel".

    Returns:
        Ruta del archivo exportado.
    """
    df = _estado.get("ultimo_df")
    if df is None or df.empty:
        return "No hay datos disponibles. Ejecuta tool_sql primero."

    try:
        ruta = exportar(df, nombre=nombre, formato=formato)
        return f"Archivo exportado correctamente: {ruta}"
    except Exception as e:
        return f"Error al exportar: {str(e)}"


# Estado compartido entre tools 
# Almacena el último DataFrame resultado de tool_sql
# para que tool_grafico y tool_exportar puedan usarlo.
_estado: dict = {
    "ultimo_df":    None,
    "ultima_query": None,
}

# Lista de tools registradas para el agente
TOOLS = [tool_sql, tool_grafico, tool_exportar]