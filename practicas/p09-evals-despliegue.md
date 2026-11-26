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
