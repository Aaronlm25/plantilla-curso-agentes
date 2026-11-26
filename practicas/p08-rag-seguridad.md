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


---

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`rag.py, cambios en agente.py, datos/acciones.log y SEGURIDAD.md`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P8.md`, `entregas/P8.txt` o `entregas/P8.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P8.pdf`).
- En `#entregas` di dónde están: `P8 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P8.pdf`).

### Plantilla para llenar

````markdown
## P8 — Memoria, RAG y humano en el ciclo

### RAG
Documentos que indexé: ____

| Pregunta | Respuesta (resumen) | Fuente que citó | ¿Correcta? |
|---|---|---|---|
| ____ | ____ | ____ | ____ |
| ____ (algo que NO está en mis documentos) | ____ | ____ | ¿Dijo «no sé»? ____ |

### Humano en el ciclo
Acciones que piden confirmación: ____

**Ejemplo de confirmación (salida de la terminal):**
```
____
```

**Extracto de `datos/acciones.log`:**
```
____
```

### Seguridad
Mis 3 ataques están en `SEGURIDAD.md`. Resumen:
| Ataque | ¿Funcionó antes de mitigar? | Mitigación |
|---|---|---|
| Vacante con instrucciones ocultas | ____ | ____ |
| Leer `../.env` | ____ | ____ |
| ____ | ____ | ____ |
````
