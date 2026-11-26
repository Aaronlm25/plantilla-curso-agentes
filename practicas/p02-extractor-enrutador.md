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
