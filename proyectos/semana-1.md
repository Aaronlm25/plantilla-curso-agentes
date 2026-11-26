# Proyecto Semana 1 — versión 1 de tu proyecto

**Entrega:** lunes 18 de enero, 9:00, en Classroom: el enlace al tag `proyecto-s1` (`https://github.com/<usuario>/<repo>/tree/proyecto-s1`). El reporte va en `entregas/PROYECTO-S1.pdf`: qué hace, cómo se corre y cómo usa cada práctica.
**Vale:** 20 % de la calificación.

Aplica tus 5 prácticas **al proyecto que elegiste del [menú](menu.md)**. Todavía no es un agente (eso es la semana 2): es un asistente de línea de comandos (o un flujo en n8n) con la skill de tu tema funcionando.

| Práctica | Cómo debe aparecer |
|---|---|
| P1 | Repo limpio, README con instalación y uso, funciona en la nube **y** en local |
| P2 | La entrada de tu proyecto se extrae a JSON y un enrutador decide qué hacer |
| P3 | Una **skill propia de tu proyecto** (nueva, no la de la práctica) |
| P4 | Las skills se eligen con tu `skills_runner.py`, y al menos una ejecuta un script |
| P5 | Incluye los casos de prueba de tu skill y anonimiza los datos personales |

Crea `asistente.py` (o el nombre que quieras) que junte todo.

## Cómo se ve la versión 1 en algunos proyectos
| Proyecto | Versión 1 |
|---|---|
| Buscachamba | Pegas una vacante → JSON → skill del CV → CV adaptado y carta en PDF |
| Detector de referencias | Pegas un texto → extrae las referencias a JSON → skill APA que las da formato (sin verificar todavía) |
| Analista de CSV | Le das un CSV → el enrutador detecta el tipo de experimento → skill con script que grafica y redacta |
| Guía de trámites | Pegas una duda → el enrutador detecta el tipo de trámite → skill que responde «requisito, dónde, plazo» |
| Journal club | Pegas un resumen de artículo → JSON (objetivo, método, resultado) → skill de material de estudio |

Ejemplo con Buscachamba:
```bash
python asistente.py datos/vacantes/01-analista-datos.txt --cv datos/cvs/ana-torres.md
```

## Rúbrica (10 pts)
| Criterio | Pts |
|---|---|
| Corre siguiendo el README | 3 |
| Usa las 5 prácticas | 4 |
| Skill propia con buena `description` | 2 |
| Commits con mensajes que se entienden | 1 |

**Lunes 18:** 2 o 3 demos al azar de 3 minutos.
