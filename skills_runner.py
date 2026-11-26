"""skills_runner.py — Práctica 4: tu propio cargador de skills (estándar Agent Skills).

Así trabajan los agentes con skills (divulgación progresiva):
  1. Descubrimiento: al iniciar solo se leen `name` y `description` de cada skills/*/SKILL.md.
     El cuerpo NO se carga todavía: así caben muchas skills sin llenar el contexto.
  2. Activación: el modelo ve esa lista corta y decide qué skill necesita la petición (o ninguna).
  3. Ejecución: ahora sí se carga el cuerpo completo de la skill elegida y se responde con él.

Cuando esté terminado:
    python skills_runner.py "Resume este texto: ..."
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

from llm import preguntar

CARPETA_SKILLS = Path(__file__).parent / "skills"


def leer_skill(ruta_skill_md: Path) -> tuple[dict, str]:
    """Separa el encabezado YAML del cuerpo en Markdown. (Ya está resuelta.)"""
    texto = ruta_skill_md.read_text(encoding="utf-8")
    if not texto.startswith("---"):
        raise ValueError(f"{ruta_skill_md} debe empezar con un encabezado YAML entre ---")
    _, encabezado, cuerpo = texto.split("---", 2)
    return yaml.safe_load(encabezado), cuerpo.strip()


def descubrir_skills() -> list[dict]:
    """TODO 1 — Descubrimiento.

    Recorre CARPETA_SKILLS.glob("*/SKILL.md") y devuelve una lista como:
        [{"name": "resumen-ejecutivo", "description": "...", "ruta": Path(...)}, ...]
    Usa leer_skill(), pero guarda solo name, description y ruta (NO el cuerpo).
    Extra: avisa si el `name` no coincide con el nombre de la carpeta (lo exige el estándar).
    """
    raise NotImplementedError("TODO 1: descubrir_skills")


def elegir_skill(peticion: str, skills: list[dict]) -> dict | None:
    """TODO 2 — Activación.

    Pídele al modelo que elija la skill adecuada para `peticion`.
    Pistas:
      - Arma una lista "- name: description" con todas las skills.
      - Pide la respuesta en JSON: {"skill": "<name>"} o {"skill": null} si ninguna aplica.
      - Llama a preguntar(..., json=True, temperatura=0) y usa json.loads().
      - Si el modelo inventa un nombre que no existe, devuelve None.
    """
    raise NotImplementedError("TODO 2: elegir_skill")


def ejecutar(peticion: str) -> str:
    """TODO 3 — Ejecución.

    1. skills = descubrir_skills()
    2. elegida = elegir_skill(peticion, skills)
    3. Si hay skill: carga su cuerpo con leer_skill() y úsalo como `sistema` en preguntar().
       Si no hay: responde normal con preguntar(peticion).
    4. Imprime en pantalla qué skill se activó (te servirá para las pruebas de activación).

    TODO 4 (opcional, para la skill con scripts/): si la skill elegida trae una carpeta
    scripts/, haz que el modelo devuelva los datos en JSON y córrelos con subprocess.run()
    sobre el script que indique el SKILL.md.
    """
    raise NotImplementedError("TODO 3: ejecutar")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python skills_runner.py "tu petición"')
    print(ejecutar(" ".join(sys.argv[1:])))
