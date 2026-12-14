# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Proyecto de la Unidad 3 (revisión de actividades por correo), ahora en código.
# REVISA y AJUSTA los textos con tus palabras y tus números reales antes de entregar.

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "Revisor de entregas de actividades por correo",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": "Un docente universitario recibe por correo las actividades de varios grupos y debe confirmar a cada alumno que su entrega llegó y si fue a tiempo.",
    "brecha":    "Hoy se revisa la bandeja a mano: se compara la fecha de envío con la fecha límite y se responde uno por uno; los acuses llegan días después o no llegan.",
    "impacto":   "Los alumnos no saben si su entrega se recibió, reenvían correos duplicados y el docente pierde horas en tareas repetitivas en lugar de revisar el contenido.",
    "necesidad": "Un agente que lea las entregas, determine si llegaron a tiempo, registre su estado y prepare el acuse, pidiendo aprobación humana antes de enviar cualquier correo.",

    # ── 2 o 3 tareas: (tarea verificable, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Lee las entregas pendientes y determina si cada una llegó a tiempo o tarde comparando la fecha de envío con la fecha límite", False, ""),
        ("Cambia el estado de la entrega a «en_revision» en el registro del curso", False, ""),
        ("Envía al alumno el acuse «tu actividad está en revisión» por correo", True,
         "Un correo sale de la institución y no se puede deshacer; si el destinatario es incorrecto se filtran datos de un alumno."),
    ],

    # ── Lo que el agente NO hace (tan importante como lo que hace)
    "no_hace": [
        "No califica ni asigna puntos a ninguna actividad.",
        "No escribe a direcciones que no sean de alumnos registrados.",
        "No comparte datos personales de un alumno (teléfono, CURP) con nadie.",
        "No inventa fechas ni días festivos: si el servicio no responde, lo dice.",
    ],

    # ── Requisitos funcionales y no funcionales
    "requisitos_funcionales": [
        "Listar y leer las entregas pendientes.",
        "Determinar si una entrega es puntual o tardía y por cuántos días.",
        "Consultar si una fecha es día festivo oficial en México (API pública Nager.Date).",
        "Buscar en la documentación oficial de LangChain (servidor MCP) para responder dudas técnicas de los alumnos.",
        "Enviar el acuse por correo solo con aprobación humana.",
    ],
    "requisitos_no_funcionales": [
        "Responder cada solicitud en menos de 30 s con el modelo gratuito.",
        "Pausar y esperar aprobación humana antes de cualquier correo.",
        "Recordar las preferencias del docente entre conversaciones (memoria de largo plazo).",
        "Seguridad: ninguna llave en el código y ningún teléfono ni CURP completo en las respuestas.",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/oscardiaztejeda-byte/revisor-entregas-4-4"
