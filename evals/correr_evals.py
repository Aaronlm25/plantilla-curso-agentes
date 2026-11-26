"""evals/correr_evals.py — Práctica 9: evaluar tu agente con 10 casos o más.

    python evals/correr_evals.py

Lee evals/casos.jsonl, corre cada caso, usa un modelo como juez y escribe evals/resultados.md.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from llm import USO, preguntar  # noqa: E402

CARPETA = Path(__file__).parent

JUEZ = """Eres un evaluador estricto. Te doy una ENTRADA, la RESPUESTA de un sistema y un CRITERIO.
Decide si la respuesta cumple el criterio. Responde SOLO en JSON:
{"aprobado": true o false, "razon": "una frase"}"""


def sistema_bajo_prueba(entrada: str) -> str:
    """TODO: conecta aquí lo que vas a evaluar (tu agente, tu skill, tu enrutador...).
    Ejemplo:  from agente import agente;  return agente(entrada)
    """
    return preguntar(entrada)  # provisional: evalúa el modelo solo, sin tu sistema


def juzgar(entrada: str, respuesta: str, criterio: str) -> dict:
    prompt = f"ENTRADA:\n{entrada}\n\nRESPUESTA:\n{respuesta}\n\nCRITERIO:\n{criterio}"
    try:
        return json.loads(preguntar(prompt, sistema=JUEZ, json=True, temperatura=0))
    except json.JSONDecodeError:
        return {"aprobado": False, "razon": "el juez no devolvió JSON válido"}


if __name__ == "__main__":
    casos = [json.loads(l) for l in (CARPETA / "casos.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    filas, aprobados = [], 0
    for caso in casos:
        antes, inicio = len(USO), time.time()
        respuesta = sistema_bajo_prueba(caso["entrada"])
        segundos = round(time.time() - inicio, 1)
        tokens = sum(u["tokens_entrada"] + u["tokens_salida"] for u in USO[antes:])
        veredicto = juzgar(caso["entrada"], respuesta, caso["criterio"])
        aprobados += bool(veredicto.get("aprobado"))
        marca = "✅" if veredicto.get("aprobado") else "❌"
        print(f"{marca} {caso['id']} ({segundos} s, {tokens} tokens): {veredicto.get('razon', '')}")
        filas.append(f"| {caso['id']} | {marca} | {segundos} | {tokens} | {veredicto.get('razon', '')} |")

    tabla = "\n".join([
        f"# Resultados: {aprobados}/{len(casos)} aprobados\n",
        "| Caso | Resultado | Segundos | Tokens | Razón del juez |",
        "|---|---|---|---|---|",
        *filas,
    ])
    (CARPETA / "resultados.md").write_text(tabla + "\n", encoding="utf-8")
    print(f"\n{aprobados}/{len(casos)} aprobados → evals/resultados.md")
