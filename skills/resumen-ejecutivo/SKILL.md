---
name: resumen-ejecutivo
description: Resume un texto largo (artículo, correo, documento, minuta) en un resumen ejecutivo de máximo 5 viñetas con una conclusión accionable. Úsala cuando el usuario pida resumir, sintetizar, "dame lo importante" o "explícame en corto" un texto.
---

# Resumen ejecutivo

Skill de ejemplo del curso: úsala como modelo para escribir las tuyas.

## Pasos
1. Lee el texto completo e identifica de qué trata y para quién es.
2. Elige las ideas que cambian una decisión o una acción; descarta los detalles.
3. Escribe el resumen con el formato de abajo.

## Formato de salida
**Tema:** una línea.

- Máximo 5 viñetas, cada una de 25 palabras o menos.
- Empieza cada viñeta con el dato o la idea, no con "El texto dice...".

**Conclusión:** una frase con la acción que se sugiere o la decisión pendiente.

## Ejemplo
Entrada: un correo de 3 párrafos que avisa que el servidor de la unidad se apaga el viernes por mantenimiento y pide respaldar archivos.

Salida:
**Tema:** mantenimiento del servidor de la Unidad de Cómputo.
- El servidor se apaga el viernes de 18:00 a 22:00.
- Los archivos no respaldados antes del viernes pueden perderse.
- El respaldo se hace desde el portal interno, sección "Mis archivos".

**Conclusión:** respalda tus archivos antes del viernes a las 18:00.

## No hagas
- No inventes datos que no estén en el texto.
- No agregues opiniones propias.
- Si el texto es muy corto (menos de 3 líneas), dilo en lugar de resumirlo.
