# P7 — Tu servidor MCP (mar 19)

**Objetivo:** exponer herramientas con un estándar que cualquier agente compatible puede usar.

## Qué haces
1. Completa `listar()` y `actualizar_estado()` en `servidor_mcp.py`. Adáptalo a tu proyecto si no es de empleo (artículos, tickets, experimentos...).
2. Pruébalo con el inspector: `mcp dev servidor_mcp.py`. Llama a cada herramienta a mano.
3. Conéctalo a tu agente con `mcp_puente.py` (las instrucciones están arriba de ese archivo).
4. Pide al agente algo que use el MCP: «Registra la vacante 01 y después muéstrame mis postulaciones».

## Hecho si
- [ ] Las 3 herramientas funcionan en el inspector.
- [ ] El agente las usa y los cambios se ven en la base de datos.
- [ ] El SQL usa parámetros (`?`), nunca texto armado con f-strings.


---

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`servidor_mcp.py` y la conexión en `agente.py`).
2. **Reporte de resultados** → `entregas/P7.pdf` (o `entregas/P7.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P7: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p7
     git add .
     git commit -m "P7: <qué hiciste>"
     git push -u origin p7
     git checkout main
     git merge p7
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p7`
4. **En Classroom**, en la tarea de la P7: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P7.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P7.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

````markdown
## P7 — Mi servidor MCP

**Nombre de mi servidor y para qué sirve:** ____

### Pruebas en el inspector (`mcp dev servidor_mcp.py`)
| Herramienta | Qué le mandé | Qué respondió | ✅/❌ |
|---|---|---|---|
| agregar | ____ | ____ | ____ |
| listar | ____ | ____ | ____ |
| actualizar_estado | ____ | ____ | ____ |

### El agente usando el MCP
Petición: "____"
```
____ (registro de pasos del agente)
```

**Cómo quedó la base de datos después (salida de `listar`):**
```
____
```

**¿Por qué el SQL usa `?` y no f-strings?** ____
````
