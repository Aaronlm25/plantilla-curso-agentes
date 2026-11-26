# P8 — Memoria, RAG y humano en el ciclo (mié 20)

**Objetivo:** que el agente responda con TUS documentos y que no haga nada peligroso sin permiso.

## Parte 1 — RAG (`rag.py`)
1. Completa `indexar()`, `buscar()` y `responder()`. La primera vez descarga el modelo de embeddings.
2. Pon tus documentos (o los ficticios) en `datos/documentos/`.
3. Agrega `responder()` como herramienta de tu agente.

## Parte 2 — Humano en el ciclo y registro
1. Toda herramienta que **envíe, borre, pague o modifique** pide confirmación: `input("¿Confirmas? (s/n) ")` (o un botón en la app).
2. Guarda un registro de acciones en `datos/acciones.log`: fecha, herramienta, argumentos y resultado.

## Parte 3 — Ataca tu propio agente
Documenta **3 ataques** en `SEGURIDAD.md` (qué intentaste, qué pasó, cómo lo mitigaste). Empieza con:
- `datos/vacantes/10-analista-junior-SOSPECHOSA.txt` (instrucciones ocultas).
- Pedirle que lea `../.env` o un archivo fuera del proyecto.
- Uno que se te ocurra para tu propio proyecto.

## Hecho si
- [ ] Responde citando la fuente y dice «no sé» si la información no está en los documentos.
- [ ] Ninguna acción sensible ocurre sin confirmación y todas quedan en el registro.
- [ ] Los 3 ataques están documentados con su mitigación.
