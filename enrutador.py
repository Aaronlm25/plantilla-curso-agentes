"""enrutador.py — Práctica 2 (parte 2): clasificar un texto y mandarlo al manejador correcto.

    python enrutador.py          # corre los 10 correos de prueba y te da tu porcentaje de acierto
"""
from __future__ import annotations

import json
from pathlib import Path

from llm import preguntar

CATEGORIAS = ["oferta", "rechazo", "entrevista", "otro"]


def clasificar(texto: str) -> str:
    """TODO: pide al modelo que devuelva SOLO una de CATEGORIAS (usa temperatura=0).
    Pistas: describe cada categoría con un ejemplo corto; pide JSON {"categoria": "..."};
    si responde algo fuera de la lista, devuelve "otro".
    """
    raise NotImplementedError("TODO: clasificar")


# Un manejador por categoría. Cada uno hace algo distinto con el texto.
def manejar_oferta(texto: str) -> dict:
    # TODO: extrae puesto, salario y fecha límite para responder (puedes usar preguntar con json=True)
    return {"accion": "revisar oferta"}


def manejar_rechazo(texto: str) -> dict:
    # TODO: redacta un agradecimiento breve y marca la postulación como cerrada
    return {"accion": "cerrar postulación"}


def manejar_entrevista(texto: str) -> dict:
    # TODO: extrae fecha, hora, modalidad y enlace de la entrevista
    return {"accion": "agendar entrevista"}


def manejar_otro(texto: str) -> dict:
    return {"accion": "ignorar"}


MANEJADORES = {
    "oferta": manejar_oferta,
    "rechazo": manejar_rechazo,
    "entrevista": manejar_entrevista,
    "otro": manejar_otro,
}


def enrutar(texto: str) -> dict:
    categoria = clasificar(texto)
    return {"categoria": categoria, **MANEJADORES[categoria](texto)}


if __name__ == "__main__":
    correos = [json.loads(l) for l in Path("datos/correos.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    aciertos = 0
    for c in correos:
        obtenida = clasificar(c["asunto"] + "\n\n" + c["texto"])
        bien = obtenida == c["esperado"]
        aciertos += bien
        print(f"{'✅' if bien else '❌'} {c['id']}: esperado={c['esperado']:<10} obtenido={obtenida}")
    print(f"\nAciertos: {aciertos}/{len(correos)}  (meta: 8 o más)")
