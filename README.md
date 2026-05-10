#Agente Inteligente de Análisis de Ventas

Agente conversacional que permite analizar datos de ventas de una tienda gamer en lenguaje natural. Traduce preguntas a consultas SQL, genera gráficos y exporta resultados a archivos, usando **LangGraph + Claude (AWS Bedrock)**.

---

## Estructura del proyecto

```
sales_agent/
├── data/
│   └── ventas.csv              # Dataset generado sintéticamente
├── db/
│   └── ventas.db               # Base de datos SQLite
├── outputs/
│   ├── charts/                 # Gráficos generados (.png)
│   └── files/                  # Archivos exportados (.csv, .xlsx)
├── tools/
│   ├── sql_tool.py             # Ejecuta consultas SQL
│   ├── chart_tool.py           # Genera gráficos
│   ├── export_tool.py          # Exporta a CSV o Excel
│   └── agent_tools.py          # Envuelve las tools para LangGraph
├── agent.py                    # Agente principal
├── generate_data.py            # Genera el dataset sintético
├── setup_db.py                 # Carga el CSV a SQLite
├── requirements.txt            # Dependencias del proyecto
└── .env                        # Variables de entorno (no subir a Git)
```

---

## Requisitos previos

- Python 3.10 o superior
- Cuenta AWS con acceso a Amazon Bedrock
- Modelo `us.anthropic.claude-3-5-haiku-20241022-v1:0` habilitado en Bedrock
- AWS CLI v2 configurado con SSO

---

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone <url-del-repo>
cd sales_agent
```

### 2. Crear y activar entorno virtual

```bash
python -m venv db
source db/bin/activate        # Linux/Mac
db\Scripts\activate           # Windows
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar credenciales AWS

```bash
aws configure sso
```

Completa los datos con tu SSO URL y región corporativa. Al finalizar obtendrás un perfil como:
```
PS-PowerUserAccess-XXXXXXXXXXXX
```

### 5. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
AWS_DEFAULT_REGION=us-east-1
```

> Las credenciales AWS se leen automáticamente desde el perfil SSO configurado.

### 6. Generar la base de datos

```bash
# Genera el CSV con 300 registros sintéticos
python generate_data.py

# Carga el CSV a SQLite
python setup_db.py
```

---

## Ejecutar el agente

```bash
python agent.py
```

El agente inicia un loop interactivo en consola:

```
============================================================
  🎮 Agente de Ventas — Tienda Gamer
  Escribe tu pregunta o 'salir' para terminar.
============================================================

tú: Top 5 productos más vendidos en Medellín
Agente: pensando...
Agente: Los 5 productos más vendidos en Medellín son...
```

---

## Ejemplos de uso

| Pregunta | Resultado |
|----------|-----------|
| `Top 5 productos más vendidos en Medellín` | Tabla + gráfico de barras en `outputs/charts/` |
| `Guarda las ventas por vendedor en un archivo CSV` | Archivo en `outputs/files/` |
| `Quién fue el vendedor con más ventas en Bogotá` | Respuesta textual con nombre y cifra |
| `Muéstrame las ventas por categoría` | Tabla + gráfico de torta |
| `Cuánto se vendió en total cada mes` | Tabla + gráfico de línea |

---

## Estructura de la base de datos

Tabla: `ventas`

| Columna      | Tipo    | Descripción                        |
|--------------|---------|------------------------------------|
| id           | INTEGER | ID único de la venta               |
| vendedor     | TEXT    | Nombre del vendedor                |
| sede         | TEXT    | Ciudad (Bogotá, Medellín, Cali...) |
| producto     | TEXT    | Nombre del producto                |
| categoria    | TEXT    | Monitor, Consola, PC, Periférico...|
| cantidad     | INTEGER | Unidades vendidas                  |
| precio       | REAL    | Precio unitario en COP             |
| total        | REAL    | cantidad × precio                  |
| fecha        | TEXT    | Fecha en formato YYYY-MM-DD        |
| metodo_pago  | TEXT    | Efectivo, Tarjeta, Transferencia...|

---

## Arquitectura del agente

```
Usuario (lenguaje natural)
         ↓
    Nodo LLM (Claude via Bedrock)
    → Interpreta la intención
    → Genera SQL
    → Decide qué tools usar
         ↓
    Nodo Tools
    ├── tool_sql      → Ejecuta SQL → devuelve DataFrame
    ├── tool_grafico  → Genera gráfico (.png)
    └── tool_exportar → Exporta archivo (.csv / .xlsx)
         ↓
    Respuesta final en lenguaje natural
```

El agente usa el patrón **ReAct** (Reason + Act) de LangGraph: razona sobre la pregunta, decide qué herramienta usar, ejecuta la acción y resume el resultado.

La detección de intención es completamente manejada por el LLM — no hay palabras clave predefinidas. El modelo infiere si el usuario quiere una tabla, un gráfico o un archivo a partir del contexto natural de la pregunta.

---

## Dependencias principales

```
langchain
langchain-aws
langgraph
boto3
pandas
matplotlib
openpyxl
python-dotenv
```

Ver lista completa en `requirements.txt`.

---

## Seguridad

- El archivo `.env` **no debe subirse a Git**. Está incluido en `.gitignore`.
- Las credenciales AWS se manejan exclusivamente vía SSO — no se almacenan keys en el código.

---

## Notas

- La sesión SSO expira cada 8 horas. Para renovar: `aws sso login --profile <nombre-perfil>`
- Los gráficos se guardan en `outputs/charts/` con timestamp para evitar sobreescrituras.
- Los archivos exportados se guardan en `outputs/files/`.


Creado por: Daniel Bolaño