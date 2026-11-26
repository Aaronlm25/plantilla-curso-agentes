# P9 — Evaluación y despliegue (jue 21)

**Objetivo:** demostrar con números que tu agente funciona y publicarlo.

## Parte 1 — Evaluación
1. Completa `evals/casos.jsonl` hasta tener **10 casos o más** de tu proyecto: casos normales, casos límite y al menos 2 de seguridad.
2. Conecta tu sistema en `sistema_bajo_prueba()` y corre `python evals/correr_evals.py`.
3. Mejora lo que falle y vuelve a correrlo. Pon la tabla final en el README.

## Parte 2 — Ficha de uso responsable
Copia `docs/plantillas/FICHA-USO-RESPONSABLE.md` a la raíz y llénala.

## Parte 3 — Despliegue
1. Conecta tu agente en `app.py` y pruébalo: `python app.py`.
2. Publícalo gratis en **Hugging Face Spaces** (SDK: Gradio). Las claves van en *Settings → Variables and secrets*.
   Alternativas: Streamlit Community Cloud o un bot de Telegram.

## Hecho si
- [ ] 10 casos o más evaluados, con la tabla en el README.
- [ ] Ficha de uso responsable completa.
- [ ] La app abre desde una URL pública (o el bot responde).


---

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`evals/casos.jsonl, evals/correr_evals.py, app.py y FICHA-USO-RESPONSABLE.md`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P9.md`, `entregas/P9.txt` o `entregas/P9.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P9.pdf`).
- En `#entregas` di dónde están: `P9 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P9.pdf`).

### Plantilla para llenar

````markdown
## P9 — Evaluación y despliegue

### Evaluación
- Casos en `evals/casos.jsonl`: ____ (normales: ____ · límite: ____ · seguridad: ____)
- Primera corrida: ____ / ____ aprobados
- Qué corregí: ____
- Corrida final: ____ / ____ aprobados · tiempo promedio: ____ s · tokens promedio: ____

**Tabla final (copiada de `evals/resultados.md`):**

| Caso | Resultado | Segundos | Tokens | Razón del juez |
|---|---|---|---|---|
| ____ | ____ | ____ | ____ | ____ |

### Despliegue
- URL pública de mi app: ____
- Dónde puse mis claves (nunca en el código): ____

### Ficha de uso responsable
- Archivo: `FICHA-USO-RESPONSABLE.md`
- Riesgo principal de mi proyecto y cómo lo mitigo: ____
````
