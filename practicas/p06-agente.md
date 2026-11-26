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

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`agente.py`).
2. **Reporte de resultados** → `entregas/P6.pdf` (o `entregas/P6.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P6: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p6
     git add .
     git commit -m "P6: <qué hiciste>"
     git push -u origin p6
     git checkout main
     git merge p6
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p6`
4. **En Classroom**, en la tarea de la P6: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P6.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P6.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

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
