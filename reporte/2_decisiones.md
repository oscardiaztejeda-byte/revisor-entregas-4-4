| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent | Necesito pausa humana antes del correo y control de las aristas. |
| Memoria de corto plazo | Checkpointer en RAM con thread_id | Checkpointer SQLite | Las pruebas deben empezar limpias y ser repetibles; el costo es perder una aprobación pendiente si se reinicia. |
| Memoria de largo plazo | Store por usuario | Un archivo JSON suelto | Se consulta por namespace y forma parte del mismo ciclo. |
| Modelo | Gemini gemini-3.1-flash-lite (gratuito) | Un modelo de pago | Costo cero para el curso; los datos son sintéticos. |
| Historial visible | 20 mensajes | Todo el historial | Menos tokens por vuelta; una revisión rara vez necesita más contexto. |