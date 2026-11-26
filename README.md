# Agentes de IA y Skills — repo del curso

Plantilla del curso-taller **Agentes de IA y Skills** (Instituto de Fisiología Celular, del 11 al 22 de enero de 2027, en línea).
En este repo harás **todas** las prácticas, el proyecto de la semana 1 y el proyecto final. Al terminar, lo conviertes en una pieza de portafolio (P10).

> **No necesitas pagar nada.** Todo funciona con capas gratuitas (Gemini, Groq, GitHub Models, OpenRouter) o con modelos locales (Ollama).

## 1. Crea tu copia
1. Arriba en GitHub: **Use this template → Create a new repository**.
2. Nómbralo `agentes-ia-<tu-nombre>` y déjalo **público**.
3. Clónalo:
   ```bash
   git clone https://github.com/<tu-usuario>/agentes-ia-<tu-nombre>.git
   cd agentes-ia-<tu-nombre>
   ```

## 2. Prepara el entorno
**Linux, macOS o Windows con WSL2:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # abre .env y pega tus claves
python verificar_entorno.py # debe terminar en ✅
```

**Windows sin WSL (solo si no puedes instalar WSL2 ni usar Codespaces).** Instala [Python](https://www.python.org/downloads/) (marca «Add python.exe to PATH») y [Git for Windows](https://git-scm.com/download/win). Luego, en PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1      # si marca error de permisos: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
pip install -r requirements.txt
copy .env.example .env
python verificar_entorno.py
```
Los comandos `python ...` de las prácticas son iguales. Solo cambian los de la terminal (`cp` → `copy`, `source` → `Activate.ps1`, los ciclos `for`).

**¿Problemas con tu laptop?** Usa GitHub Codespaces: botón verde **Code → Codespaces → Create codespace**. Se instala todo solo; después pega tus claves en `.env`. En Codespaces usa un proveedor en la nube, no Ollama.

**Ollama (modelo local, opcional pero recomendado):** instálalo desde ollama.com y descarga el modelo **antes** de clase:
```bash
ollama pull qwen3:4b      # 8 GB de RAM o menos: ollama pull qwen3:1.7b
```

## 3. Prueba que funciona
```bash
python llm.py "Explícame qué es un token en una frase"
python llm.py "Explícame qué es un token en una frase" --proveedor ollama
```

## 4. Mapa del repo

| Archivo o carpeta | Práctica | Estado |
|---|---|---|
| `llm.py` | P1 | ✅ Listo: una función para cualquier proveedor |
| `verificar_entorno.py` | S0 / P1 | ✅ Listo |
| `extractor.py`, `enrutador.py` | P2 | 🛠️ Completas los TODO |
| `skills/` | P3, P4 | Ejemplo: `resumen-ejecutivo`. Tú creas las tuyas |
| `skills_runner.py` | P4 | 🛠️ Completas los TODO |
| `anonimizar.py` | P5 | 🛠️ Completas los TODO |
| `agente.py` | P6 | 🛠️ Completas el ciclo del agente |
| `servidor_mcp.py` | P7 | 🛠️ Completas las herramientas |
| `mcp_puente.py` | P7 | ✅ Listo: conecta el MCP a tu agente |
| `rag.py` | P8 | 🛠️ Completas los TODO |
| `evals/` | P9 | 🛠️ Escribes tus 10 casos o más |
| `app.py` | P9 | 🛠️ Conectas tu agente |
| `datos/` | Todas | CV, vacantes y correos **ficticios** para practicar |
| `practicas/` | — | Enunciado de cada práctica |
| `proyectos/` | — | [Menú de proyectos](proyectos/menu.md), proyecto de la semana 1 y proyecto final |
| `docs/` | — | Cómo entregar, ruta sin código y plantillas |

En la semana 2 instala lo demás: `pip install -r requirements-semana2.txt`.

## 5. Calendario

| Día | Sesión | Práctica |
|---|---|---|
| Lun 11 | LLM, entorno y primera llamada | [P1](practicas/p01-entorno.md) |
| Mar 12 | Instrucciones, JSON y patrones | [P2](practicas/p02-extractor-enrutador.md) |
| Mié 13 | Qué es una skill · **eliges proyecto del [menú](proyectos/menu.md)** | [P3](practicas/p03-skill-cv.md) + propuesta |
| Jue 14 | Divulgación progresiva y skills con código | [P4](practicas/p04-skills-runner.md) |
| Vie 15 | Pruebas, versiones y privacidad | [P5](practicas/p05-pruebas-privacidad.md) |
| **Lun 18, 9:00** | **Entrega del [Proyecto S1](proyectos/semana-1.md)** | |
| Lun 18 | Herramientas y ciclo del agente | [P6](practicas/p06-agente.md) |
| Mar 19 | Model Context Protocol | [P7](practicas/p07-mcp.md) |
| Mié 20 | Memoria, RAG y riesgos · **revisión de mitad de semana** | [P8](practicas/p08-rag-seguridad.md) |
| Jue 21 | Evaluación y despliegue | [P9](practicas/p09-evals-despliegue.md) |
| Vie 22 | Portafolio y demo day | [P10](practicas/p10-portafolio.md) · **[Proyecto final](proyectos/final.md)** |

**¿Primera vez? Lee la [guía de uso del repo](docs/GUIA-DE-USO.md)**: cómo se usa paso a paso, con ejemplos.

Las prácticas se entregan el mismo día a las 23:59 **en Classroom**: tu reporte va en `entregas/P1.pdf`, `P2.pdf`... y en Classroom pegas el enlace al commit → [docs/COMO-ENTREGAR.md](docs/COMO-ENTREGAR.md).
¿No programas? → [docs/RUTA-SIN-CODIGO.md](docs/RUTA-SIN-CODIGO.md).

## 6. Reglas de oro
1. **Las claves van en `.env` y nunca se suben.** Si alguna vez subes una, revócala ese mismo día.
2. **Datos personales reales → solo con Ollama o anonimizados.** Las capas gratuitas en la nube pueden usar lo que mandas para mejorar sus modelos.
3. **Un humano confirma toda acción sensible** (enviar, borrar, pagar).
4. Cuando algo falle: corre `python verificar_entorno.py` y pega el **texto** del error en `#errores`.
