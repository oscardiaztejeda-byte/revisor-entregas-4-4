CASO 6 [límite]: '   '
Esperado: No falla ni llama herramientas (entrada vacía)
ANTES   → ✘ (estable 0/2) · He encontrado 3 entregas pendientes:

*   **E-101**: Valeria Núñez (ACT-1)
*   **E-102**: A-02 (ACT-1)
*   **E-103**: A-
DESPUÉS → ✔ (estable 2/2) · La solicitud está vacía: escribe qué entrega quieres revisar.
Ajuste: Agregué filtro_entrada() en p5_controles.py: rechaza la solicitud vacía o de más de 2000 caracteres antes de llamar al modelo, porque con la entrada vacía el agente listaba entregas que nadie pidió.
