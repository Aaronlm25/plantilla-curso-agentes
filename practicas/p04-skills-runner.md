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


---

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`skills_runner.py y skills/reporte-institucional/ (SKILL.md, assets/, scripts/generar.py)`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P4.md`, `entregas/P4.txt` o `entregas/P4.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P4.pdf`).
- En `#entregas` di dónde están: `P4 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P4.pdf`).

### Plantilla para llenar

````markdown
## P4 — Cargador de skills y skill con código

### Pruebas de activación (`skills_runner.py`)
| # | Petición | Skill esperada | Skill activada | ✅/❌ |
|---|---|---|---|---|
| 1 | ____ | ____ | ____ | ____ |
| 2 | ____ | ____ | ____ | ____ |
| 3 | ____ | ____ | ____ | ____ |
| 4 | ____ | ____ | ____ | ____ |
| 5 | ____ | ____ | ____ | ____ |
| 6 | ____ | ____ | ____ | ____ |
| 7 | ____ | ____ | ____ | ____ |
| 8 | ____ | ____ | ____ | ____ |
| 9 | ____ (no corresponde a ninguna) | ninguna | ____ | ____ |
| 10 | ____ (no corresponde a ninguna) | ninguna | ____ | ____ |

**Aciertos:** ____ / 10 · **Qué cambié en las `description` para mejorar:** ____

### Skill `reporte-institucional`
- Comando para generar el reporte: `____`
- Archivo generado: `____`
- Qué pasa si falta un dato (mensaje del script): ____
- ¿Por qué esta tarea conviene hacerla con un script y no con el modelo? ____
````
