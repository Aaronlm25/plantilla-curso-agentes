# P7 — Tu servidor MCP (mar 19)

**Objetivo:** exponer herramientas con un estándar que cualquier agente compatible puede usar.

## Qué haces
1. Completa `listar()` y `actualizar_estado()` en `servidor_mcp.py`. Adáptalo a tu proyecto si no es de empleo (artículos, tickets, experimentos...).
2. Pruébalo con el inspector: `mcp dev servidor_mcp.py`. Llama a cada herramienta a mano.
3. Conéctalo a tu agente con `mcp_puente.py` (las instrucciones están arriba de ese archivo).
4. Pide al agente algo que use el MCP: «Registra la vacante 01 y después muéstrame mis postulaciones».

## Hecho si
- [ ] Las 3 herramientas funcionan en el inspector.
- [ ] El agente las usa y los cambios se ven en la base de datos.
- [ ] El SQL usa parámetros (`?`), nunca texto armado con f-strings.
