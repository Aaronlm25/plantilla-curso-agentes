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

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`skills_runner.py` y la carpeta `skills/reporte-institucional/` con `SKILL.md`, `assets/` y `scripts/generar.py`).
2. **Reporte de resultados** → `entregas/P4.pdf` (o `entregas/P4.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P4: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p4
     git add .
     git commit -m "P4: <qué hiciste>"
     git push -u origin p4
     git checkout main
     git merge p4
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p4`
4. **En Classroom**, en la tarea de la P4: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P4.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P4.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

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
