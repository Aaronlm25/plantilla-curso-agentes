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
