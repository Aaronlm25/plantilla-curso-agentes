# P1 — Repo, entorno y primera llamada (lun 11)

**Objetivo:** tener tu entorno funcionando y entender qué cambia la temperatura.

## Qué haces
1. Crea tu repo desde la plantilla, prepara el entorno y configura **dos** proveedores (ver README).
2. `python verificar_entorno.py` debe terminar en ✅.
3. Lee `llm.py` completo y anota en tu README, en tus palabras, qué hacen `config()`, `conversar()` y `preguntar()`.
4. **Experimento de temperatura:**
   ```bash
   for i in 1 2 3 4 5; do python llm.py "Responde SOLO con un nombre para una cafetería, sin explicación" --temperatura 0; done
   for i in 1 2 3 4 5; do python llm.py "Responde SOLO con un nombre para una cafetería, sin explicación" --temperatura 1; done
   ```
   En Windows PowerShell:
   ```powershell
   1..5 | ForEach-Object { python llm.py "Responde SOLO con un nombre para una cafetería, sin explicación" --temperatura 0 }
   ```
   Pega los resultados en tu README (sección «Experimento de temperatura») **dentro de un bloque de código** (entre tres comillas invertidas ```), para que no rompan el formato. Explica la diferencia en 2 o 3 líneas.
   Pista: la temperatura no cambia la velocidad ni el costo. ¿Qué cambia entre las 5 respuestas de cada grupo?
5. Repite una pregunta con la nube y con Ollama (o con tu segundo proveedor) y compara la calidad y el tiempo.

## Hecho si
- [ ] Alguien más puede clonar tu repo y correrlo siguiendo tu README.
- [ ] Funciona con 2 proveedores.
- [ ] El experimento está en el README con tu explicación.
- [ ] `.env` **no** aparece en GitHub.

**Ruta sin código:** instala n8n (`npx n8n`), crea un flujo «Manual trigger → nodo de LLM» con tu clave gratuita y haz el mismo experimento.


---

## 📍 Dónde poner tus resultados

El **código** va en sus archivos (`llm.py ya está listo; en esta práctica no escribes código`). Tus **resultados y explicaciones** van en **una** de estas dos opciones (de preferencia, la misma en todo el curso):

- **A. En tu `README.md` (recomendada):** al final, bajo el título `# Mis prácticas`, copia la plantilla de abajo y llena los espacios `____`. Así todo queda visible en GitHub y después te sirve para tu portafolio.
- **B. En un archivo aparte dentro de la carpeta `entregas/`:** `entregas/P1.md`, `entregas/P1.txt` o `entregas/P1.pdf` (si lo escribes en Word o Google Docs, expórtalo a PDF). Debe tener **lo mismo** que la plantilla.

Antes de entregar:
- Revisa con `git status` que tu archivo de respuestas se vaya a subir (`git add README.md` o `git add entregas/P1.pdf`).
- En `#entregas` di dónde están: `P1 — <tu nombre> — <enlace al commit> — respuestas en README` (o `en entregas/P1.pdf`).

### Plantilla para llenar

````markdown
## P1 — Entorno y primera llamada

### Cómo funciona `llm.py` (con tus palabras, 1–2 líneas cada una)
- `config()`: ____
- `conversar()`: ____
- `preguntar()`: ____

### Experimento de temperatura
Prompt usado: "____"

**Temperatura 0 (5 respuestas):**
```
1. ____
2. ____
3. ____
4. ____
5. ____
```

**Temperatura 1 (5 respuestas):**
```
1. ____
2. ____
3. ____
4. ____
5. ____
```

**Qué observé (2–3 líneas):** ____

### Comparación de proveedores
Pregunta: "____" (temperatura 0)

| Proveedor | Modelo | Segundos | Tokens de salida | ¿Respetó lo pedido? | ¿Correcta? |
|---|---|---|---|---|---|
| ____ | ____ | ____ | ____ | ____ | ____ |
| ____ | ____ | ____ | ____ | ____ | ____ |

**Conclusión:** mi proveedor principal será ____ y el de respaldo ____, porque ____.
````
