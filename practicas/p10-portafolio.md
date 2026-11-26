# P10 — Paquete de portafolio (vie 22, antes del demo day)

**Objetivo:** que tu repo convenza a quien lo vea en 30 segundos.

## Qué haces
1. Reescribe el `README.md` con `docs/plantillas/README-PORTAFOLIO.md`: qué problema resuelve, GIF o captura, cómo se usa, arquitectura, evaluación y uso responsable.
2. Graba el **video de 3 min como máximo** (problema → demo → cómo funciona por dentro) y enlázalo en el README.
3. Escribe la línea para tu CV y la publicación para LinkedIn (vienen en la plantilla).
4. Agrega una licencia (p. ej. MIT) y revisa que no haya claves ni datos personales reales en el historial.

## Hecho si
- [ ] README con captura o GIF, enlace a la app y al video.
- [ ] Video de 3 min o menos.
- [ ] Línea de CV y texto de LinkedIn listos.


---

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → tu `README.md` reescrito con `docs/plantillas/README-PORTAFOLIO.md` (esa es la pieza principal de esta práctica).
2. **Reporte de resultados** → `entregas/P10.pdf` (o `entregas/P10.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P10: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p10
     git add .
     git commit -m "P10: <qué hiciste>"
     git push -u origin p10
     git checkout main
     git merge p10
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p10`
4. **En Classroom**, en la tarea de la P10: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P10.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P10.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

````markdown
## P10 — Paquete de portafolio

- README de portafolio: ✅ (reescrito con la plantilla)
- Enlace a la app: ____
- Enlace al video (3 min o menos): ____
- Licencia elegida: ____
- ¿Revisé que no haya claves ni datos personales reales en el historial? ____

**Línea para mi CV:**
> ____

**Texto para LinkedIn:**
> ____

````
