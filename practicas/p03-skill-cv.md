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

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`skills/cv-profesional/SKILL.md y skills/cv-profesional/assets/plantilla.md`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P3.md`, `entregas/P3.txt` o `entregas/P3.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P3.pdf`).
- En `#entregas` di dónde están: `P3 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P3.pdf`).

### Plantilla para llenar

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
