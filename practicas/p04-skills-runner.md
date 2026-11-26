# P4 — Cargador de skills y skill con código (jue 14)

**Objetivo:** entender la divulgación progresiva programándola tú, y saber cuándo una skill debe correr un script.

## Parte 1 — `skills_runner.py`
1. Completa los TODO 1, 2 y 3.
2. Escribe 10 peticiones de prueba (algunas para cada skill y 2 que no correspondan a ninguna) y anota en el README si se activó la skill correcta.
3. Si falla, **mejora las `description`**, no el código, y vuelve a probar.

## Parte 2 — skill `reporte-institucional`
1. `skills/reporte-institucional/SKILL.md` + `assets/plantilla.md` con el formato de la institución.
2. `skills/reporte-institucional/scripts/generar.py`: recibe un JSON con los datos del reporte y genera el documento final (Markdown → DOCX con `python-docx`, o PDF).
3. El SKILL.md dice **cuándo y cómo** correr el script.
4. (Opcional) TODO 4 del runner: que ejecute el script automáticamente.

## Hecho si
- [ ] La skill correcta se activa al menos 9 de 10 veces.
- [ ] El reporte se genera sin editarlo a mano y el script avisa con un mensaje claro si falta un dato.
