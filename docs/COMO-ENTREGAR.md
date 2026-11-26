# Cómo entregar (Classroom + GitHub)

Cada práctica se entrega igual:

| Qué | Dónde |
|---|---|
| **Código** | En sus archivos del repo (`extractor.py`, `agente.py`, `skills/`...) |
| **Reporte de resultados** | `entregas/P1.pdf`, `entregas/P2.pdf`... (o `.docx`). El final de cada enunciado dice qué debe contener |
| **Entrega** | En **Classroom**, en la tarea de la práctica: el **enlace al commit** (o a la rama) |

## Opción A: con un commit (recomendada)
```bash
git status                      # debe aparecer entregas/P2.pdf y NO .env
git add .
git commit -m "P2: extractor de vacantes y enrutador de correos (9/10)"
git push
git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
```
Pega ese enlace en Classroom y presiona **Entregar**.

## Opción B: con una rama por práctica
```bash
git checkout -b p2
git add .
git commit -m "P2: extractor de vacantes y enrutador de correos (9/10)"
git push -u origin p2
git checkout main
git merge p2
git push        # IMPORTANTE: así la siguiente práctica parte de lo que ya hiciste
```
Enlace para Classroom: `https://github.com/<usuario>/<repo>/tree/p2`

## Proyectos
Se marcan con una etiqueta (tag) y en Classroom se entrega el enlace a esa etiqueta:
```bash
git tag proyecto-s1 && git push --tags        # o proyecto-final
```
Enlace: `https://github.com/<usuario>/<repo>/tree/proyecto-s1`

## Reglas
- **Prácticas:** el mismo día, 23:59. **Proyectos:** según su enunciado.
- No se reciben zips ni archivos sueltos en Classroom: solo el enlace a GitHub.
- Tu repo debe ser **público** (o el instructor debe tener acceso) para que se pueda revisar.
- El commit del día también cuenta para la **asistencia**.
