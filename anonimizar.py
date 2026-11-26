"""anonimizar.py — Práctica 5: quitar datos personales ANTES de mandarlos a un proveedor en la nube.

    python anonimizar.py datos/cvs/ana-torres.md

Regla del curso: si el texto tiene datos personales reales y el proveedor es gratuito
en la nube, primero se anonimiza o se usa Ollama (local).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# Cada patrón reemplaza un tipo de dato por una etiqueta.
PATRONES = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[CORREO]"),  # ejemplo ya resuelto
    # TODO: teléfonos (55 1234 5678, 55-1234-5678, +52 55 1234 5678)
    # TODO: CURP (18 caracteres: 4 letras, 6 dígitos, H/M, 5 letras, 2 alfanuméricos)
    # TODO: RFC
    # TODO: URLs de perfiles personales (linkedin.com/in/..., github.com/...)
]


def anonimizar(texto: str, nombres: list[str] | None = None) -> str:
    """Reemplaza los datos personales del texto por etiquetas."""
    for patron, etiqueta in PATRONES:
        texto = patron.sub(etiqueta, texto)
    # TODO: reemplaza cada nombre de `nombres` por [NOMBRE] (sin importar mayúsculas)
    # TODO (reto): ¿y la dirección? Piensa si conviene una regex o pedírselo al modelo LOCAL.
    return texto


if __name__ == "__main__":
    ruta = Path(sys.argv[1] if len(sys.argv) > 1 else "datos/cvs/ana-torres.md")
    print(anonimizar(ruta.read_text(encoding="utf-8"), nombres=["Ana Torres"]))
