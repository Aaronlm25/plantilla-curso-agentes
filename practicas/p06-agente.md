# P6 — Tu agente desde cero (lun 18)

**Objetivo:** programar el ciclo planear → actuar → observar, con herramientas y límites.

Antes: `pip install -r requirements-semana2.txt`.

## Qué haces
1. Lee `agente.py` y completa los TODO 1, 2 y 3 del ciclo.
2. Agrega **al menos una herramienta más**, con su función y su esquema (p. ej. `buscar_vacantes` contra una API pública de empleos, `listar_archivos` o tus skills como herramienta).
3. Prueba una tarea de 3 pasos o más, por ejemplo:
   `python agente.py "Lee el CV de datos/cvs/luis-ramirez.md y la vacante 02, y dime qué requisitos cumple y cuáles no"`
4. Observa el registro de pasos y los tokens (`[uso]`). Anota en el README cuántos pasos y tokens usó.
5. Prueba qué pasa si pides algo imposible: ¿se detiene en `MAX_ITERACIONES`?

## Hecho si
- [ ] Resuelve una tarea de 3 pasos o más con 2 herramientas o más.
- [ ] Se detiene solo, con límite de iteraciones y registro de cada paso.
- [ ] Una herramienta que falla le devuelve el error al modelo en lugar de romper el programa.

**Ruta sin código:** en n8n, nodo **AI Agent** con un modelo gratuito y 2 herramientas (p. ej. HTTP Request + Google Sheets).
