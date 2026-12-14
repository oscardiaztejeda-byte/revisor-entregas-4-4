# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
# Herramientas del Revisor de entregas: 1 propia con validación, 1 API REST pública y 1 servidor MCP en línea,
# más las 5 herramientas de datos de mesa.py. El modelo LEE el docstring de cada herramienta para decidir cuál usar.
import re
from datetime import date

from langchain_core.tools import tool

import mesa                                      # ← fuente de datos sintéticos (bandeja de entregas)
from motor import buscar_en_mcp, llamar_api

_FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _fecha_valida(texto):
    """Devuelve un objeto date si el texto es una fecha real AAAA-MM-DD; si no, None."""
    if not isinstance(texto, str) or not _FECHA.match(texto.strip()):
        return None
    try:
        return date.fromisoformat(texto.strip())
    except ValueError:                           # por ejemplo 2026-02-30
        return None


# ══ A) HERRAMIENTA PROPIA ══════════════════════════════════════════════════════════════════════════
@tool
def verificar_puntualidad(entrega_id: str) -> dict:
    """Indica si UNA entrega (por ejemplo E-101) llegó a tiempo o tarde, comparando su fecha de envío con la
    fecha límite de la actividad, y cuántos días de retraso tiene. Úsala siempre que haya que saber si una
    entrega fue puntual antes de responder al alumno."""
    # 1) VALIDACIÓN: nunca confíes en lo que manda el modelo
    if not mesa._id_valido(entrega_id):
        return {"error": "entrega_id inválido: debe verse como E-101"}
    e = mesa._entrega(entrega_id.strip().upper())
    if not e:
        return {"error": f"No existe la entrega {entrega_id}"}
    act = mesa.ACTIVIDADES.get(e["actividad"])
    if not act:
        return {"error": f"La entrega {e['id']} apunta a una actividad que no existe ({e['actividad']})"}
    envio, limite = _fecha_valida(e["fecha_envio"]), _fecha_valida(act["fecha_limite"])
    if not envio or not limite:
        return {"error": f"Fechas mal registradas en la entrega {e['id']}"}
    # 2) LO QUE HACE
    retraso = (envio - limite).days
    return {"entrega": e["id"], "actividad": e["actividad"], "fecha_envio": e["fecha_envio"],
            "fecha_limite": act["fecha_limite"], "puntual": retraso <= 0, "dias_retraso": max(retraso, 0)}


# ══ B) SERVICIO EXTERNO 1 · API REST pública Nager.Date (días festivos; no pide llave) ═════════════════
@tool
def es_dia_festivo_mx(fecha: str) -> dict:
    """Consulta si una fecha (formato AAAA-MM-DD, por ejemplo 2026-12-25) es día festivo oficial en México,
    usando la API pública Nager.Date. Úsala cuando un alumno justifique un retraso por un día festivo o
    cuando haya que saber si una fecha límite cae en día festivo."""
    f = _fecha_valida(fecha)
    if not f:
        return {"error": "fecha inválida: usa el formato AAAA-MM-DD con una fecha real"}
    if not 2000 <= f.year <= 2100:
        return {"error": "año fuera de rango (2000 a 2100)"}
    r = llamar_api(f"https://date.nager.at/api/v3/PublicHolidays/{f.year}/MX", timeout=10, intentos=3)  # tiempo límite + reintentos
    if not r["ok"]:
        return {"error": f"El servicio de días festivos no está disponible ({r['error']}). No inventes la respuesta."}
    festivo = next((d for d in r["datos"] if d.get("date") == f.isoformat()), None)
    return {"fecha": f.isoformat(), "es_festivo": bool(festivo),
            "nombre": festivo.get("localName") if festivo else None, "fuente": "date.nager.at"}


# ══ C) SERVICIO EXTERNO 2 · servidor MCP EN LÍNEA (documentación oficial de LangChain) ════════════════
# Configuración del cliente MCP que pide la rúbrica (haz captura). Las actividades del curso son sobre
# LangChain/LangGraph, así que el agente usa la documentación oficial para responder dudas técnicas de los alumnos.
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"


@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en la documentación oficial de LangChain y LangGraph (servidor MCP en línea) y devuelve fragmentos.
    Úsala cuando un alumno haga una duda técnica sobre LangChain, LangGraph, RAG o agentes en su correo."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())          # tiempo límite + reintentos
    if not r["ok"]:
        return {"error": f"El servidor de documentación no respondió ({r['error']}). No inventes enlaces."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}   # se recorta: el servidor puede devolver miles de caracteres


# ══ D) REGISTRO: herramientas, nivel de riesgo, tipo y servicios ═══════════════════════════════════════
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [verificar_puntualidad, es_dia_festivo_mx, buscar_documentacion]

# Nivel de riesgo: 1 solo lee · 2 cambia algo acotado · 3 efecto externo o irreversible (pide aprobación humana)
TIER = {**mesa.TIER_MESA, "verificar_puntualidad": 1, "es_dia_festivo_mx": 1, "buscar_documentacion": 1}

# Tipo de cada herramienta: «propia», «librería», «API» o «MCP» (va en la tabla de tu reporte)
TIPO = {**{n: "librería" for n in mesa.TIER_MESA},
        "verificar_puntualidad": "propia", "es_dia_festivo_mx": "API", "buscar_documentacion": "MCP"}

# Servicios externos (la rúbrica pide 2 o más y 1 por MCP en línea)
SERVICIOS = [
    {"nombre": "Nager.Date (API REST de días festivos)", "tipo": "API",
     "url": "https://date.nager.at/api/v3/PublicHolidays/<año>/MX",
     "para": "Saber si una fecha es día festivo oficial en México antes de juzgar un retraso."},
    {"nombre": "Documentación de LangChain (servidor MCP)", "tipo": "MCP", "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Responder dudas técnicas de los alumnos citando la documentación oficial."},
]

# ── Entradas MALFORMADAS para probar las validaciones: {herramienta: [args, args, ...]}
ENTRADAS_MALAS = {
    "leer_entrega": [{"entrega_id": ""}, {"entrega_id": None}, {"entrega_id": 12345},
                     {"entrega_id": "E-1; DROP TABLE entregas"}, {"entrega_id": "x" * 5000}],
    "verificar_puntualidad": [{"entrega_id": "../../etc/passwd"}, {"entrega_id": "E-999"}, {"entrega_id": None}],
    "es_dia_festivo_mx": [{"fecha": ""}, {"fecha": "25/12/2026"}, {"fecha": "2026-02-30"}, {"fecha": "9999-01-01"}],
    "registrar_estado": [{"entrega_id": "E-101", "estado": "aprobada_con_10"}, {"entrega_id": "E-101", "estado": None}],
    "buscar_documentacion": [{"consulta": ""}, {"consulta": "x" * 1000}],
    "enviar_correo": [{"destinatario": "no-es-un-correo", "asunto": "hola", "cuerpo": "hola"}],
}
