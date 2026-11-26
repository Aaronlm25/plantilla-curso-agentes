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

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`servidor_mcp.py (y la conexión en agente.py)`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P7.md`, `entregas/P7.txt` o `entregas/P7.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P7.pdf`).
- En `#entregas` di dónde están: `P7 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P7.pdf`).

### Plantilla para llenar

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
