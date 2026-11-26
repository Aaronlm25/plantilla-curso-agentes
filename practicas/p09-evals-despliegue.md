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

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`evals/casos.jsonl`, `evals/correr_evals.py`, `app.py` y `FICHA-USO-RESPONSABLE.md`).
2. **Reporte de resultados** → `entregas/P9.pdf` (o `entregas/P9.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P9: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p9
     git add .
     git commit -m "P9: <qué hiciste>"
     git push -u origin p9
     git checkout main
     git merge p9
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p9`
4. **En Classroom**, en la tarea de la P9: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P9.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P9.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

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
