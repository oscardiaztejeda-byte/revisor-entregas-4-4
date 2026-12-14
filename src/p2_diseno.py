# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.

# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres el asistente de un docente universitario que revisa las entregas de actividades que los alumnos envían por correo.
Usa listar_entregas_pendientes y leer_entrega para conocer las entregas; usa verificar_puntualidad para saber si una entrega llegó a tiempo.
Si un alumno justifica un retraso por un día festivo, usa es_dia_festivo_mx. Si el correo trae una duda técnica sobre LangChain, LangGraph, RAG o agentes, usa buscar_documentacion.
Después de revisar una entrega, márcala con registrar_estado como en_revision. Cuando se pida, envía al alumno el acuse «tu actividad está en revisión» con enviar_correo, solo a su correo registrado (consúltalo con consultar_alumno).
No califiques actividades. Nunca inventes fechas, días festivos ni enlaces. Si falta un dato (por ejemplo el número de entrega), pídelo. Responde en español y de forma breve."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = False      # en RAM: casos repetibles en Colab. La celda de reinicio demuestra qué pasaría con True.
MAX_MENSAJES = 20          # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde (lo pide la rúbrica).
MEMORIA = {
    "corto_plazo": "La conversación del hilo con el docente (mensajes y llamadas a herramientas), guardada por el checkpointer con el thread_id.",
    "largo_plazo": "Preferencias estables del docente (por ejemplo, firma del acuse o tono de los correos), guardadas en el store por usuario.",
    "al_reiniciar": "Con PERSISTENTE=False (mi elección) se pierden el hilo y las preferencias, incluida una aprobación pendiente: el docente debe volver a pedir la revisión. Con True ambos se recuperan del archivo SQLite (ver celda de reinicio).",
}

# ── Decisión de diseño: ¿LangChain o LangGraph? Justificada con un requisito NO funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Pausar antes de enviar cualquier correo hasta que el docente apruebe (interrupt), con el estado del hilo guardado por el checkpointer.",
    "alternativa": "LangChain create_agent, que oculta el bucle y no deja poner la política entre «el modelo pide» y «se ejecuta».",
    "razon": "El nodo de herramientas con política, interrupt y bitácora solo es posible controlando las aristas del grafo.",
    "enrutamiento": "Después de «agente», si el último mensaje trae tool_calls va a «herramientas»; si no, termina.",
    "paro": "El modelo responde con texto, se alcanza recursion_limit (límite de pasos) o el docente rechaza la acción.",
}

# ── Tabla de decisiones de diseño: (decisión, opción elegida, alternativa, razón).
DECISIONES_DISENO = [
    ("Framework", "LangGraph", "LangChain create_agent", "Necesito pausa humana antes del correo y control de las aristas."),
    ("Memoria de corto plazo", "Checkpointer en RAM con thread_id", "Checkpointer SQLite", "Las pruebas deben empezar limpias y ser repetibles; el costo es perder una aprobación pendiente si se reinicia."),
    ("Memoria de largo plazo", "Store por usuario", "Un archivo JSON suelto", "Se consulta por namespace y forma parte del mismo ciclo."),
    ("Modelo", "Gemini gemini-3.1-flash-lite (gratuito)", "Un modelo de pago", "Costo cero para el curso; los datos son sintéticos."),
    ("Historial visible", "20 mensajes", "Todo el historial", "Menos tokens por vuelta; una revisión rara vez necesita más contexto."),
]
