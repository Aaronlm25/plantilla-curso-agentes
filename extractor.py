"""extractor.py — Práctica 2 (parte 1): de texto libre a JSON validado.

    python extractor.py datos/vacantes/01-analista-datos.txt
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from pydantic import BaseModel, ValidationError

from llm import preguntar


class Vacante(BaseModel):
    puesto: str
    empresa: str
    requisitos: list[str]
    modalidad: str | None = None  # presencial, remoto, híbrido
    ubicacion: str | None = None
    salario: str | None = None
    correo_contacto: str | None = None


SISTEMA = """TODO: escribe las instrucciones del extractor.
Incluye: rol, qué campos extraer, qué hacer si un dato no aparece (null, nunca inventar),
y que la salida sea SOLO un objeto JSON con estas llaves:
puesto, empresa, requisitos (lista), modalidad, ubicacion, salario, correo_contacto.
Agrega un ejemplo (few-shot) de entrada y salida."""


def extraer(texto: str, intentos: int = 3) -> Vacante:
    """TODO: llama a preguntar(texto, sistema=SISTEMA, json=True, temperatura=0),
    convierte la respuesta con json.loads() y valídala con Vacante(**datos).
    Si falla json.loads o la validación (ValidationError), reintenta hasta `intentos` veces
    y, en el reintento, dile al modelo cuál fue el error.
    """
    raise NotImplementedError("TODO: extraer")


if __name__ == "__main__":
    ruta = Path(sys.argv[1] if len(sys.argv) > 1 else "datos/vacantes/01-analista-datos.txt")
    vacante = extraer(ruta.read_text(encoding="utf-8"))
    print(json.dumps(vacante.model_dump(), ensure_ascii=False, indent=2))
