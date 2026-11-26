"""agente.py — Práctica 6: un agente desde cero, sin frameworks.

    python agente.py "Lee datos/vacantes/02-desarrollador-python.txt y dime cuántos requisitos pide"

El ciclo del agente:
    1. El modelo recibe la tarea y la lista de herramientas.
    2. Si responde con tool_calls → ejecutas cada herramienta y le devuelves el resultado.
    3. Repite hasta que responda sin tool_calls (terminó) o llegues al límite de iteraciones.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from llm import conversar, limpiar, resumen_uso

MAX_ITERACIONES = 8
RAIZ = Path(__file__).parent.resolve()

SISTEMA = """Eres un agente que resuelve tareas paso a paso usando herramientas.
Usa una herramienta cuando necesites información que no tienes. Cuando termines, responde
al usuario en español, de forma breve, sin llamar más herramientas."""


# ---------- Herramientas: función de Python + su esquema ----------

def leer_archivo(ruta: str) -> str:
    """Ejemplo ya resuelto. Fíjate en el límite: solo deja leer dentro del proyecto."""
    destino = (RAIZ / ruta).resolve()
    if RAIZ not in destino.parents:
        return "Error: solo puedo leer archivos dentro del proyecto."
    if not destino.is_file():
        return f"Error: no existe {ruta}"
    return destino.read_text(encoding="utf-8")[:6000]


# TODO: agrega al menos una herramienta más, por ejemplo:
#   - listar_archivos(carpeta)
#   - buscar_vacantes(consulta): llama a una API pública de empleos con urllib o requests
#   - calcular(expresion): ¡sin usar eval() directo! (pregunta en clase por qué)

FUNCIONES = {
    "leer_archivo": leer_archivo,
}

HERRAMIENTAS = [
    {
        "type": "function",
        "function": {
            "name": "leer_archivo",
            "description": "Lee un archivo de texto del proyecto y devuelve su contenido.",
            "parameters": {
                "type": "object",
                "properties": {"ruta": {"type": "string", "description": "Ruta relativa, p. ej. datos/cvs/ana-torres.md"}},
                "required": ["ruta"],
            },
        },
    },
    # TODO: el esquema de tu(s) otra(s) herramienta(s)
]


# ---------- El ciclo del agente ----------

def ejecutar_herramienta(nombre: str, argumentos_json: str) -> str:
    """Ejecuta la herramienta pedida y SIEMPRE devuelve texto (también si hubo error)."""
    if nombre not in FUNCIONES:
        return f"Error: no existe la herramienta {nombre}"
    try:
        argumentos = json.loads(argumentos_json or "{}")
        return str(FUNCIONES[nombre](**argumentos))
    except Exception as e:  # noqa: BLE001 — el error se le regresa al modelo para que corrija
        return f"Error al ejecutar {nombre}: {e}"


def agente(tarea: str) -> str:
    mensajes = [{"role": "system", "content": SISTEMA}, {"role": "user", "content": tarea}]
    for paso in range(1, MAX_ITERACIONES + 1):
        msg = conversar(mensajes, herramientas=HERRAMIENTAS, temperatura=0)
        # TODO 1: si msg.tool_calls está vacío → terminó: devuelve limpiar(msg.content)
        # TODO 2: agrega a `mensajes` el mensaje del asistente con sus tool_calls:
        #         {"role": "assistant", "content": msg.content or "",
        #          "tool_calls": [tc.model_dump() for tc in msg.tool_calls]}
        # TODO 3: por cada tc en msg.tool_calls:
        #           resultado = ejecutar_herramienta(tc.function.name, tc.function.arguments)
        #           imprime el paso (registro): f"[paso {paso}] {tc.function.name}({tc.function.arguments})"
        #           agrega {"role": "tool", "tool_call_id": tc.id, "content": resultado}
        raise NotImplementedError("TODO: completa el ciclo del agente")
    return f"Me detuve: llegué al límite de {MAX_ITERACIONES} iteraciones."


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python agente.py "tu tarea"')
    print(agente(" ".join(sys.argv[1:])))
    print(f"\n[uso] {resumen_uso()}", file=sys.stderr)
