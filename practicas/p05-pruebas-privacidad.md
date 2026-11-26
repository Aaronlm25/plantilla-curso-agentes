# P5 — Pruebas, versiones y privacidad (vie 15)

**Objetivo:** demostrar que tus skills sirven y proteger los datos personales.

## Parte 1 — Pruebas de tus 2 skills
1. Copia `docs/plantillas/PRUEBAS-SKILLS.md` a `skills/PRUEBAS.md`.
2. Documenta **5 casos por skill**: entrada, resultado esperado, resultado **con** la skill, resultado **sin** la skill y veredicto.
3. Crea `CHANGELOG.md` y publica la versión: `git tag v1.0.0 && git push --tags`.

## Parte 2 — `anonimizar.py`
1. Completa los patrones (teléfono, CURP, RFC, URLs de perfiles) y el reemplazo de nombres.
2. Úsala antes de mandar un CV a un proveedor en la nube. Con Ollama no hace falta.
3. Prueba con los 3 CV ficticios: no debe quedar ningún dato personal.

## Hecho si
- [ ] 10 casos documentados (5 por skill) y el tag `v1.0.0` en GitHub.
- [ ] Los 3 CV salen sin correo, teléfono, nombre ni URL personal.

Con esto completas **el entregable del Módulo 2**. → Sigue el [Proyecto S1](../proyectos/semana-1.md).


---

## 📍 Cómo entregar esta práctica (Classroom)

1. **Código** → en sus archivos (`skills/PRUEBAS.md`, `CHANGELOG.md` y `anonimizar.py`).
2. **Reporte de resultados** → `entregas/P5.pdf` (o `entregas/P5.docx`). Escríbelo en Word o Google Docs con el contenido de abajo y descárgalo como PDF (*Archivo → Descargar → PDF*).
3. **Súbelo a GitHub** de una de estas dos formas:
   - **A. Con un commit (recomendada):**
     ```bash
     git add .
     git commit -m "P5: <qué hiciste>"
     git push
     git log -1 --format="https://github.com/<usuario>/<repo>/commit/%H"   # imprime tu enlace
     ```
   - **B. En una rama de la práctica:**
     ```bash
     git checkout -b p5
     git add .
     git commit -m "P5: <qué hiciste>"
     git push -u origin p5
     git checkout main
     git merge p5
     git push            # así la siguiente práctica parte de lo que ya hiciste
     ```
     Tu enlace: `https://github.com/<usuario>/<repo>/tree/p5`
4. **En Classroom**, en la tarea de la P5: pega el enlace (al commit o a la rama) y presiona **Entregar** antes de las 23:59.

Antes del push, revisa con `git status` que aparezca `entregas/P5.pdf` y que **no** aparezca `.env`.

### Contenido del reporte (`entregas/P5.pdf`)
Tu documento debe tener estos puntos, con los espacios `____` llenos:

````markdown
## P5 — Pruebas, versiones y privacidad

### Pruebas de mis skills
- Tabla de pruebas: `skills/PRUEBAS.md` (5 casos por skill)
- Resumen: con la skill ____ de 10 casos salieron bien; sin la skill, ____ de 10.
- Lo que más mejora la skill frente a no usarla: ____
- Versión publicada: tag `____` → enlace: ____

### Anonimización (`anonimizar.py`)
**Antes (fragmento de un CV ficticio):**
```
____
```

**Después:**
```
____
```

| CV | ¿Quedó algún dato personal? | ¿Cuál? |
|---|---|---|
| ana-torres.md | ____ | ____ |
| luis-ramirez.md | ____ | ____ |
| maria-gonzalez.md | ____ | ____ |

**¿Cuándo uso `anonimizar()` y cuándo el modelo local?** ____
````
