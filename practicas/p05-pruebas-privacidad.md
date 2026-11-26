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


---

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`skills/PRUEBAS.md, CHANGELOG.md y anonimizar.py`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P5.md`, `entregas/P5.txt` o `entregas/P5.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P5.pdf`).
- En `#entregas` di dónde están: `P5 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P5.pdf`).

### Plantilla para llenar

````markdown
## P5 — Pruebas, versiones y privacidad

### Pruebas de mis skills
- Tabla de pruebas: `skills/PRUEBAS.md` (5 casos por skill)
- Resumen: con la skill ____ de 10 casos salieron bien; sin la skill, ____ de 10.
- Lo que más mejora la skill frente a no usarla: ____
- Versión publicada: tag `____` → enlace: ____

### Anonimización (`anonimizar.py`)
**Antes (fragmento de un CV ficticio):**
```
____
```

**Después:**
```
____
```

| CV | ¿Quedó algún dato personal? | ¿Cuál? |
|---|---|---|
| ana-torres.md | ____ | ____ |
| luis-ramirez.md | ____ | ____ |
| maria-gonzalez.md | ____ | ____ |

**¿Cuándo uso `anonimizar()` y cuándo el modelo local?** ____
````
