# P3 — Tu primera skill: `cv-profesional` (mié 13)

**Objetivo:** empaquetar conocimiento y formato en una skill reutilizable.

## Qué haces
1. Estudia `skills/resumen-ejecutivo/SKILL.md`: encabezado YAML, pasos, formato, ejemplo y «No hagas».
2. Crea `skills/cv-profesional/SKILL.md`:
   - `name: cv-profesional` (igual que el nombre de la carpeta, en minúsculas y con guiones).
   - Una `description` que diga **qué hace y cuándo usarla**.
   - Pasos para convertir datos sueltos en un CV y para **adaptarlo a una vacante** (el JSON de P2).
   - Reglas: no inventar experiencia, verbos de acción, una página como máximo.
3. Crea `skills/cv-profesional/assets/plantilla.md` con la estructura del CV.
4. Pruébala con los 3 CV de `datos/cvs/`: pega el contenido del SKILL.md como `--sistema` en `llm.py` o úsala en un cliente compatible con Agent Skills.

## Hecho si
- [ ] Con los 3 perfiles produce CV coherentes que respetan la plantilla.
- [ ] Al adaptarlo a una vacante, resalta lo que pide la vacante **sin inventar**.

> **Hoy eliges proyecto:** revisa el [menú](../proyectos/menu.md) y entrega tu propuesta (`docs/plantillas/PROPUESTA-PROYECTO.md`) a las 23:59. Esta skill del CV la hacen todos; la skill de tu proyecto es parte del Proyecto S1.


---

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`skills/cv-profesional/SKILL.md` y `skills/cv-profesional/assets/plantilla.md`).
2. **Reporte de resultados** → `entregas/P3.pdf` (o `entregas/P3.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P3: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p3
     git add .
     git commit -m "P3: <qué hiciste>"
     git push -u origin p3
     git checkout main
     git merge p3
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p3`
4. **En Classroom**, en la tarea de la P3: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P3.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P3.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

````markdown
## P3 — Skill `cv-profesional`

**Mi `description` (copiada del SKILL.md):** ____

**Por qué la escribí así (qué hace y cuándo usarla):** ____

### Prueba con los 3 CV ficticios
| CV | ¿Respetó la plantilla? | ¿Inventó algo? | Observación |
|---|---|---|---|
| ana-torres.md | ____ | ____ | ____ |
| luis-ramirez.md | ____ | ____ | ____ |
| maria-gonzalez.md | ____ | ____ | ____ |

### Adaptación a una vacante
- Vacante usada: ____
- Qué resaltó del CV: ____
- ¿Agregó experiencia que la persona no tiene? ____

**Fragmento del CV generado:**
```
____
```
````
