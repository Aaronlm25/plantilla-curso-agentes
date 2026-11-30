# Agentes de IA y Skills — mi repo del curso

Este repo es **tuyo**: empieza casi vacío y en cada práctica le vas agregando lo que construyes.
Al terminar el curso será tu proyecto de portafolio.

## Cómo empezar
Sigue las instrucciones de la **Sesión 0** en Classroom. En resumen:
1. Crea tu copia: botón **Use this template → Create a new repository** (público).
2. Clónala, crea tu entorno virtual e instala `requirements.txt`.
3. Copia `.env.example` como `.env` y pega tus claves.

## Cómo se trabaja cada práctica
1. En Classroom descargas el **PDF de instrucciones** y el **ZIP** de la práctica.
2. Copias los archivos del ZIP a tu repo y sigues el PDF paso a paso.
3. Tu reporte va en `entregas/` (por ejemplo `entregas/P1.pdf`).
4. Haces commit y push, y en Classroom entregas el **enlace a tu repositorio**.

## Ayudante de Claude Code (opcional)
Si usas Claude Code, este repo trae un plugin con tres ayudantes. **No hacen la práctica por ti**: te dicen qué te falta y por qué.
```bash
claude plugin marketplace add ./
claude plugin install curso-agentes@curso-agentes --scope project
```
| Pídele… | Qué hace |
|---|---|
| «Revisa mi entrega» | Revisa llaves, `.gitignore`, `.env.example`, README, commits y `entregas/` antes de que entregues |
| «Revisa mi skill» | Revisa la estructura, la descripción, las instrucciones y los casos de prueba de tu skill |
| «Me sale este error» (y pegas el texto) | Te explica qué significa y qué probar primero |

## Reglas de oro
1. El archivo `.env` (tus claves) **nunca** se sube. Ya está en `.gitignore`.
2. Datos personales reales: solo con un modelo local (Ollama) o anonimizados.
3. Si algo falla, pega el **texto** del error en el canal de dudas.
