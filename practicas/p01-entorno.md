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
