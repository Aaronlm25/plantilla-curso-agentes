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

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`rag.py`, los cambios en `agente.py`, `datos/acciones.log` y `SEGURIDAD.md`).
2. **Reporte de resultados** → `entregas/P8.pdf` (o `entregas/P8.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P8: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p8
     git add .
     git commit -m "P8: <qué hiciste>"
     git push -u origin p8
     git checkout main
     git merge p8
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p8`
4. **En Classroom**, en la tarea de la P8: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P8.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P8.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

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
