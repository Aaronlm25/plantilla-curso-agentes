# P6 — Tu agente desde cero (lun 18)

**Objetivo:** programar el ciclo planear → actuar → observar, con herramientas y límites.

Antes: `pip install -r requirements-semana2.txt`.

## Qué haces
1. Lee `agente.py` y completa los TODO 1, 2 y 3 del ciclo.
2. Agrega **al menos una herramienta más**, con su función y su esquema (p. ej. `buscar_vacantes` contra una API pública de empleos, `listar_archivos` o tus skills como herramienta).
3. Prueba una tarea de 3 pasos o más, por ejemplo:
   `python agente.py "Lee el CV de datos/cvs/luis-ramirez.md y la vacante 02, y dime qué requisitos cumple y cuáles no"`
4. Observa el registro de pasos y los tokens (`[uso]`). Anota en el README cuántos pasos y tokens usó.
5. Prueba qué pasa si pides algo imposible: ¿se detiene en `MAX_ITERACIONES`?

## Hecho si
- [ ] Resuelve una tarea de 3 pasos o más con 2 herramientas o más.
- [ ] Se detiene solo, con límite de iteraciones y registro de cada paso.
- [ ] Una herramienta que falla le devuelve el error al modelo en lugar de romper el programa.

**Ruta sin código:** en n8n, nodo **AI Agent** con un modelo gratuito y 2 herramientas (p. ej. HTTP Request + Google Sheets).


---

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`agente.py`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P6.md`, `entregas/P6.txt` o `entregas/P6.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P6.pdf`).
- En `#entregas` di dónde están: `P6 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P6.pdf`).

### Plantilla para llenar

````markdown
## P6 — Mi agente desde cero

**Herramientas de mi agente:**
| Herramienta | Qué hace | ¿La agregué yo? |
|---|---|---|
| leer_archivo | Lee un archivo del proyecto | No (venía de ejemplo) |
| ____ | ____ | Sí |

### Tarea de 3 pasos o más
Tarea: "____"

**Registro de pasos (salida de la terminal):**
```
____
```

- Pasos que usó: ____ · Tokens totales: ____ · Segundos: ____
- ¿El resultado fue correcto? ____

### Tarea imposible
- Qué le pedí: ____
- ¿Se detuvo en `MAX_ITERACIONES` o respondió que no podía? ____

### Error en una herramienta
- Qué provoqué (p. ej. un archivo que no existe): ____
- ¿Qué hizo el agente con el error? ____
````
