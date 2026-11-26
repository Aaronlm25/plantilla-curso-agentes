# P2 — Extractor a JSON y enrutador (mar 12)

**Objetivo:** que el modelo devuelva datos estructurados confiables y que un flujo decida qué hacer según el tipo de entrada.

## Parte 1 — `extractor.py`
1. Escribe el prompt de sistema `SISTEMA`: rol, campos, «si no aparece, null» y un ejemplo (few-shot).
2. Completa `extraer()`: JSON → validación con Pydantic → reintento diciéndole al modelo el error.
3. Pruébalo con al menos 3 vacantes de `datos/vacantes/`. Una de ellas en inglés (`06-ingeniero-ml.txt`).

## Parte 2 — `enrutador.py`
1. Completa `clasificar()`.
2. Completa **al menos 2** manejadores, para que cada categoría haga algo distinto.
3. `python enrutador.py` te da tu porcentaje de acierto sobre `datos/correos.jsonl`.
4. Si fallas, mejora el prompt (descripciones y ejemplos por categoría) y vuelve a medir. Anota en el README qué cambiaste y cuánto mejoró.

## Hecho si
- [ ] El extractor da un JSON válido con 3 vacantes, sin inventar datos que no están.
- [ ] El clasificador acierta al menos 8 de 10.
- [ ] El README explica cómo correr los dos.

Con esto completas **el entregable del Módulo 1**.

**Ruta sin código:** en n8n, «Webhook o Manual → LLM (clasificar) → Switch → una rama por categoría».


---

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`extractor.py, enrutador.py`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P2.md`, `entregas/P2.txt` o `entregas/P2.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P2.pdf`).
- En `#entregas` di dónde están: `P2 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P2.pdf`).

### Plantilla para llenar

````markdown
## P2 — Extractor y enrutador

### Extractor (`extractor.py`)
**Cómo correrlo:** `python extractor.py ____`

**Resultado con 3 vacantes:**
| Vacante | ¿JSON válido? | ¿Inventó algún dato? | Observación |
|---|---|---|---|
| ____ | ____ | ____ | ____ |
| ____ | ____ | ____ | ____ |
| 06-ingeniero-ml.txt (en inglés) | ____ | ____ | ____ |

**JSON de una de ellas:**
```json
____
```

### Enrutador (`enrutador.py`)
- Aciertos en el primer intento: ____ / 10
- Qué cambié en el prompt para mejorar: ____
- Aciertos al final: ____ / 10
- Correo que siguió fallando y por qué creo que pasa: ____

**Manejadores que programé:** ____ (qué hace cada uno)
````
