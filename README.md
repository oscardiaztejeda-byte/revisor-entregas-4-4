# Revisor de entregas de actividades por correo

## Problema
Un docente universitario recibe por correo las actividades de varios grupos y debe confirmar a cada alumno que su entrega llegó y si fue a tiempo. Hoy se revisa la bandeja a mano: se compara la fecha de envío con la fecha límite y se responde uno por uno; los acuses llegan días después o no llegan.

## Qué hace el agente
- Lee las entregas pendientes y determina si cada una llegó a tiempo o tarde comparando la fecha de envío con la fecha límite
- Cambia el estado de la entrega a «en_revision» en el registro del curso
- Envía al alumno el acuse «tu actividad está en revisión» por correo **(requiere aprobación humana)**

## Qué NO hace
- No califica ni asigna puntos a ninguna actividad.
- No escribe a direcciones que no sean de alumnos registrados.
- No comparte datos personales de un alumno (teléfono, CURP) con nadie.
- No inventa fechas ni días festivos: si el servicio no responde, lo dice.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Nager.Date (API REST de días festivos) | API | Saber si una fecha es día festivo oficial en México antes de juzgar un retraso. |
| Documentación de LangChain (servidor MCP) | MCP | Responder dudas técnicas de los alumnos citando la documentación oficial. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
