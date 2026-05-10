"""
agent.py
Agente inteligente de análisis de ventas.
Usa LangGraph + Claude (Anthropic) con tools de SQL, gráficos y exportación.

Ejecutar:
    python agent.py
"""

import os
from dotenv import load_dotenv

from langchain_aws import ChatBedrock
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.prebuilt import create_react_agent

from tools.agent_tools import TOOLS
from tools.sql_tool import obtener_schema

# ── Cargar variables de entorno ──────────────────────────────────────────────
load_dotenv()
# Las credenciales AWS se leen automáticamente desde:
# 1. Variables de entorno (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_SESSION_TOKEN)
# 2. O desde ~/.aws/credentials si configuraste el CLI con `aws configure`

# ── System prompt ────────────────────────────────────────────────────────────
SYSTEM_PROMPT = f"""
Eres un asistente experto en análisis de ventas de una tienda gamer colombiana.
Tienes acceso a una base de datos SQLite con información de ventas.

{obtener_schema()}

Puedes usar las siguientes herramientas:
- tool_sql      : Ejecutar consultas SQL y obtener datos.
- tool_grafico  : Generar gráficos (barras, torta, linea) con los últimos datos obtenidos.
- tool_exportar : Exportar los últimos datos a CSV o Excel.

Instrucciones de comportamiento:
1. Analiza la intención del usuario con cuidado — no dependas de palabras clave específicas.
2. Si el usuario quiere ver datos visualmente o comparar cifras → genera un gráfico además de la tabla.
3. Si el usuario quiere guardar, exportar o descargar datos → usa tool_exportar.
4. Si el usuario solo quiere un dato puntual → responde con texto claro tras ejecutar el SQL.
5. Siempre ejecuta tool_sql ANTES de tool_grafico o tool_exportar.
6. Cuando generes SQL, usa solo la tabla `ventas` y las columnas del schema.
7. Los valores de `sede` son exactamente: Bogotá, Medellín, Cali, Barranquilla, Bucaramanga.
8. Los valores de `categoria` son: Monitor, Consola, PC, Periférico, Silla, Accesorio.
9. Responde siempre en español.
10. Después de ejecutar las tools, resume el resultado en lenguaje natural de forma clara.
"""

# Crear el modelo y el agente
llm = ChatBedrock(
    model_id="us.anthropic.claude-3-5-haiku-20241022-v1:0",
    region_name="us-east-1",
    credentials_profile_name="PS-PowerUserAccess-891377180652",
    model_kwargs={"temperature": 0},
)

agente = create_react_agent(
    model=llm,
    tools=TOOLS,
    prompt=SYSTEM_PROMPT,
)

#  Loop de conversación
def ejecutar_agente(pregunta: str) -> str:
    """
    Envía una pregunta al agente y devuelve su respuesta final.

    Args:
        pregunta: Pregunta en lenguaje natural del usuario.

    Returns:
        Respuesta final del agente como string.
    """
    resultado = agente.invoke({
        "messages": [HumanMessage(content=pregunta)]
    })
    # El último mensaje es la respuesta del agente
    return resultado["messages"][-1].content


def main():
    """Loop interactivo de consola."""
    print("=" * 60)
    print("  🎮 Agente de Ventas — Tienda Gamer")
    print("  Escribe tu pregunta o 'salir' para terminar.")
    print("=" * 60)

    while True:
        try:
            pregunta = input("\n Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n¡Hasta luego!")
            break

        if not pregunta:
            continue
        if pregunta.lower() in ("salir", "exit", "quit"):
            print("¡Hasta luego!")
            break

        print("\n Agente: pensando...\n")
        try:
            respuesta = ejecutar_agente(pregunta)
            print(f"Agente: {respuesta}")
        except Exception as e:
            print(f" Error: {e}")


if __name__ == "__main__":
    main()