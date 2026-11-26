"""rag.py — Práctica 8: responder con base en tus propios documentos (RAG básico).

    python rag.py "¿Encajo en la vacante de analista de datos? ¿Qué me falta?"

Pasos: trocear → embeddings (vectores) → buscar los trozos más parecidos → responder citándolos.
Los embeddings se calculan en TU máquina (gratis y privado) con sentence-transformers.
"""
from __future__ import annotations

import sys
from pathlib import Path

from llm import preguntar

CARPETA_DOCUMENTOS = Path(__file__).parent / "datos" / "documentos"
MODELO_EMBEDDINGS = "paraphrase-multilingual-MiniLM-L12-v2"  # entiende español, ~470 MB


def trocear(texto: str, tamano: int = 600, traslape: int = 100) -> list[str]:
    """Ya resuelta: corta el texto en trozos de ~600 caracteres que se traslapan un poco."""
    trozos, i = [], 0
    while i < len(texto):
        trozos.append(texto[i : i + tamano])
        i += tamano - traslape
    return trozos


def indexar() -> tuple[list[dict], object]:
    """TODO: lee cada archivo .md y .txt de CARPETA_DOCUMENTOS, trocéalo y calcula los embeddings.
    Devuelve (trozos, matriz) donde trozos = [{"texto": ..., "fuente": nombre_archivo}, ...].
    Pista:
        from sentence_transformers import SentenceTransformer
        modelo = SentenceTransformer(MODELO_EMBEDDINGS)
        matriz = modelo.encode([t["texto"] for t in trozos], normalize_embeddings=True)
    """
    raise NotImplementedError("TODO: indexar")


def buscar(pregunta: str, trozos: list[dict], matriz, k: int = 4) -> list[dict]:
    """TODO: calcula el embedding de la pregunta y devuelve los k trozos más parecidos.
    Pista: con vectores normalizados, la similitud es el producto punto: matriz @ vector.
    """
    raise NotImplementedError("TODO: buscar")


def responder(pregunta: str) -> str:
    """TODO: junta los trozos encontrados en el prompt, indicando su fuente, y pide al modelo
    que responda SOLO con esa información y que cite la fuente. Si no está, que diga que no sabe."""
    raise NotImplementedError("TODO: responder")


if __name__ == "__main__":
    print(responder(" ".join(sys.argv[1:]) or "¿Qué experiencia tengo con Python?"))
