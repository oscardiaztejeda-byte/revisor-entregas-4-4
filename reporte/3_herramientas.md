| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_entregas_pendientes | librería | 1 | — | Lista las entregas de actividades que aún no se revisan (id, alumno, a |
| leer_entrega | librería | 1 | entrega_id | Lee el correo completo de UNA entrega por su id (por ejemplo E-101): a |
| consultar_alumno | librería | 1 | alumno_id | Consulta la ficha de un alumno por su id (por ejemplo A-01): nombre, c |
| registrar_estado | librería | 2 | entrega_id, estado | Cambia el estado de una entrega. Estados válidos: recibida, en_revisio |
| enviar_correo | librería | 3 | destinatario, asunto, cuerpo | Envía un correo al alumno, por ejemplo el acuse «tu actividad está en  |
| verificar_puntualidad | propia | 1 | entrega_id | Indica si UNA entrega (por ejemplo E-101) llegó a tiempo o tarde, comp |
| es_dia_festivo_mx | API | 1 | fecha | Consulta si una fecha (formato AAAA-MM-DD, por ejemplo 2026-12-25) es  |
| buscar_documentacion | MCP | 1 | consulta | Busca en la documentación oficial de LangChain y LangGraph (servidor M |