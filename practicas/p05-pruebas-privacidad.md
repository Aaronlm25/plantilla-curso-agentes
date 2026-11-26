# P5 — Pruebas, versiones y privacidad (vie 15)

**Objetivo:** demostrar que tus skills sirven y proteger los datos personales.

## Parte 1 — Pruebas de tus 2 skills
1. Copia `docs/plantillas/PRUEBAS-SKILLS.md` a `skills/PRUEBAS.md`.
2. Documenta **5 casos por skill**: entrada, resultado esperado, resultado **con** la skill, resultado **sin** la skill y veredicto.
3. Crea `CHANGELOG.md` y publica la versión: `git tag v1.0.0 && git push --tags`.

## Parte 2 — `anonimizar.py`
1. Completa los patrones (teléfono, CURP, RFC, URLs de perfiles) y el reemplazo de nombres.
2. Úsala antes de mandar un CV a un proveedor en la nube. Con Ollama no hace falta.
3. Prueba con los 3 CV ficticios: no debe quedar ningún dato personal.

## Hecho si
- [ ] 10 casos documentados (5 por skill) y el tag `v1.0.0` en GitHub.
- [ ] Los 3 CV salen sin correo, teléfono, nombre ni URL personal.

Con esto completas **el entregable del Módulo 2**. → Sigue el [Proyecto S1](../proyectos/semana-1.md).
