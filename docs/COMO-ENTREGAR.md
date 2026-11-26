# Cómo entregar

## Dónde van tus respuestas
- **Código:** en sus archivos (`extractor.py`, `agente.py`, `skills/...`).
- **Resultados y explicaciones:** elige una opción, de preferencia la misma en todo el curso:
  - **A (recomendada):** al final de tu `README.md`, bajo `# Mis prácticas`, con una sección por práctica (`## P1 — ...`).
  - **B:** un archivo por práctica en `entregas/`: `P1.md`, `P1.txt` o `P1.pdf`.
- Cada enunciado de `practicas/` trae al final una **plantilla para llenar** con lo que debe contener.

## Cómo subirlo

1. Trabaja, prueba y haz commit con un mensaje claro:
   ```bash
   git add .
   git commit -m "P2: extractor de vacantes y enrutador de correos"
   git push
   ```
2. Copia el enlace a **ese commit** (en GitHub: pestaña *Commits* → el commit → copia la URL).
3. Pégalo en `#entregas` con el formato: `P2 — <tu nombre> — <enlace> — respuestas en README` (o `en entregas/P2.pdf`).

- **Prácticas:** el mismo día, 23:59.
- **Proyectos:** con tag: `git tag proyecto-s1 && git push --tags` (o `proyecto-final`), y pega el enlace al tag.
- No se reciben zips ni archivos por correo.
- El commit del día también cuenta para la **asistencia**.

**Antes de cada push:** `git status` y revisa que **no** aparezca `.env`.
