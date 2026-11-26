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

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`extractor.py`, `enrutador.py`).
2. **Reporte de resultados** → `entregas/P2.pdf` (o `entregas/P2.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P2: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p2
     git add .
     git commit -m "P2: <qué hiciste>"
     git push -u origin p2
     git checkout main
     git merge p2
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p2`
4. **En Classroom**, en la tarea de la P2: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P2.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P2.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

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
