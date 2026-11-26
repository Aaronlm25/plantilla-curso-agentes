# Proyecto Semana 1 — «Asistente con skills»

**Entrega:** lunes 18 de enero, 9:00 (enlace al tag `proyecto-s1` en `#entregas`).
**Vale:** 20 % de la calificación.

Une tus 5 prácticas en un **asistente de línea de comandos** (o un flujo en n8n si vas por la ruta sin código):

| Práctica | Cómo debe aparecer |
|---|---|
| P1 | Repo limpio, README con instalación y uso, funciona en la nube **y** en local |
| P2 | La entrada se extrae a JSON y un enrutador decide qué hacer |
| P3 | Usa la skill `cv-profesional` o una skill propia equivalente para tu tema |
| P4 | Las skills se eligen con tu `skills_runner.py`, y al menos una ejecuta un script |
| P5 | Incluye sus casos de prueba y anonimiza los datos personales |

Crea `asistente.py` (o el nombre que quieras) que junte todo.

## Ejemplo: «Kit de postulación v1»
```bash
python asistente.py datos/vacantes/01-analista-datos.txt --cv datos/cvs/ana-torres.md
```
1. Extrae la vacante a JSON (P2).
2. El enrutador detecta que es una vacante (P2).
3. Anonimiza el CV si el proveedor es de la nube (P5).
4. El runner activa `cv-profesional` (P3, P4) y genera el CV adaptado y la carta de presentación.
5. El script de la skill los guarda en PDF o DOCX (P4).

Otros temas válidos: asistente de reportes de laboratorio, asistente de trámites, asistente de estudio.

## Rúbrica (10 pts)
| Criterio | Pts |
|---|---|
| Corre siguiendo el README | 3 |
| Usa las 5 prácticas | 4 |
| Skill propia con buena `description` | 2 |
| Commits con mensajes que se entienden | 1 |

**Lunes 18:** 2 o 3 demos al azar de 3 minutos. **Ese mismo día** entrega la propuesta del proyecto final (`docs/plantillas/PROPUESTA-PROYECTO.md`).
