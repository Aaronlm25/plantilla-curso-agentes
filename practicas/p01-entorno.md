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

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en esta práctica no escribes código nuevo (`llm.py` ya está listo).
2. **Reporte de resultados** → `entregas/P1.pdf` (o `entregas/P1.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P1: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p1
     git add .
     git commit -m "P1: <qué hiciste>"
     git push -u origin p1
     git checkout main
     git merge p1
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p1`
4. **En Classroom**, en la tarea de la P1: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P1.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P1.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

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
