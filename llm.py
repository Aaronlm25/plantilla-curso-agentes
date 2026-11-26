"""llm.py — una sola forma de hablar con cualquier modelo, en la nube o local.

Todos los proveedores del curso aceptan el formato de la API de OpenAI, así que
cambiar de proveedor es solo cambiar LLM_PROVEEDOR en tu .env.

Uso desde Python:
    from llm import preguntar
    print(preguntar("¿Qué es un token?"))
    print(preguntar("Dame 3 colores en JSON", json=True, temperatura=0))

Uso desde la terminal:
    python llm.py "¿Qué es un token?"
    python llm.py "¿Qué es un token?" --proveedor ollama --temperatura 0
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import time

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, APITimeoutError, OpenAI, RateLimitError

load_dotenv()

# En Windows la consola puede no usar UTF-8: sin esto, los emojis y acentos pueden fallar.
for _flujo in (sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

# Modelos por defecto. Si un nombre deja de existir, cámbialo en tu .env
# con <PROVEEDOR>_MODELO (por ejemplo GROQ_MODELO=...), no aquí.
PROVEEDORES = {
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "clave": "GEMINI_API_KEY",
        "modelo": "gemini-3.5-flash",
    },
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "clave": "GROQ_API_KEY",
        "modelo": "openai/gpt-oss-20b",
    },
    "github": {
        "base_url": "https://models.github.ai/inference",
        "clave": "GITHUB_TOKEN",
        "modelo": "openai/gpt-4.1-mini",
    },
    "openrouter": {
        "base_url": "https://openrouter.ai/api/v1",
        "clave": "OPENROUTER_API_KEY",
        "modelo": "meta-llama/llama-3.3-70b-instruct:free",
    },
    "ollama": {
        "base_url": "http://localhost:11434/v1",
        "clave": None,  # Ollama corre en tu máquina y no necesita clave
        "modelo": "qwen3:4b",
    },
}

# Cada llamada queda registrada aquí: sirve para medir tokens, costo y latencia (P6, P9).
USO: list[dict] = []


def config(proveedor: str | None = None) -> tuple[OpenAI, str, str]:
    """Devuelve (cliente, modelo, nombre_del_proveedor) según el .env."""
    nombre = (proveedor or os.getenv("LLM_PROVEEDOR", "ollama")).strip().lower()
    if nombre not in PROVEEDORES:
        raise ValueError(f"Proveedor '{nombre}' desconocido. Opciones: {', '.join(PROVEEDORES)}")
    p = PROVEEDORES[nombre]
    if p["clave"] is None:
        clave = "ollama"
        base_url = os.getenv("OLLAMA_URL", p["base_url"])
    else:
        clave = os.getenv(p["clave"], "").strip()
        base_url = p["base_url"]
        if not clave:
            raise RuntimeError(
                f"Falta {p['clave']} en tu .env. Copia .env.example a .env y pega tu clave."
            )
    modelo = os.getenv(f"{nombre.upper()}_MODELO", p["modelo"])
    return OpenAI(base_url=base_url, api_key=clave, max_retries=0, timeout=120), modelo, nombre


def conversar(
    mensajes: list[dict],
    *,
    proveedor: str | None = None,
    temperatura: float = 0.7,
    herramientas: list[dict] | None = None,
    json: bool = False,
    intentos: int = 4,
):
    """Envía una lista de mensajes y devuelve el mensaje de respuesta completo.

    Es la función que usarás en el agente (P6), porque el mensaje puede traer
    `tool_calls` además de `content`. Reintenta con espera creciente si el
    proveedor está saturado o se cae la conexión.
    """
    cliente, modelo, nombre = config(proveedor)
    extra: dict = {}
    if herramientas:
        extra["tools"] = herramientas
    if json:
        # Pide JSON válido. Ojo: algunos modelos exigen que la palabra "JSON" aparezca en el prompt.
        extra["response_format"] = {"type": "json_object"}

    ultimo_error: Exception | None = None
    for intento in range(intentos):
        inicio = time.time()
        try:
            r = cliente.chat.completions.create(
                model=modelo, messages=mensajes, temperature=temperatura, **extra
            )
        except (RateLimitError, APIConnectionError, APITimeoutError) as e:
            ultimo_error = e
            _esperar(intento, intentos, e)
            continue
        except APIStatusError as e:
            if e.status_code == 404:
                raise RuntimeError(
                    f"El modelo '{modelo}' no existe en {nombre} (los proveedores retiran modelos seguido). "
                    f"Mira los disponibles con:  python llm.py --modelos --proveedor {nombre}  "
                    f"y pon uno en tu .env como {nombre.upper()}_MODELO=..."
                ) from e
            if e.status_code >= 500:
                ultimo_error = e
                _esperar(intento, intentos, e)
                continue
            raise
        uso = r.usage
        USO.append({
            "proveedor": nombre,
            "modelo": modelo,
            "tokens_entrada": getattr(uso, "prompt_tokens", 0) or 0,
            "tokens_salida": getattr(uso, "completion_tokens", 0) or 0,
            "segundos": round(time.time() - inicio, 2),
        })
        return r.choices[0].message
    raise RuntimeError(
        f"{nombre} no respondió después de {intentos} intento(s) "
        f"({type(ultimo_error).__name__}). Si se repite, puede que el modelo '{modelo}' ya no exista: "
        f"revisa con  python llm.py --modelos --proveedor {nombre}  o prueba otro proveedor."
    ) from ultimo_error


def preguntar(
    prompt: str,
    *,
    sistema: str | None = None,
    proveedor: str | None = None,
    temperatura: float = 0.7,
    json: bool = False,
    intentos: int = 4,
) -> str:
    """Pregunta algo y devuelve solo el texto de la respuesta."""
    mensajes = []
    if sistema:
        mensajes.append({"role": "system", "content": sistema})
    mensajes.append({"role": "user", "content": prompt})
    msg = conversar(mensajes, proveedor=proveedor, temperatura=temperatura, json=json, intentos=intentos)
    return limpiar(msg.content or "")


def listar_modelos(proveedor: str | None = None) -> list[str]:
    """Los modelos que ofrece el proveedor HOY (útil cuando uno deja de existir)."""
    cliente, _, _ = config(proveedor)
    # Gemini devuelve los nombres como "models/gemini-...": se quita el prefijo para usarlos directo.
    return sorted(m.id.removeprefix("models/") for m in cliente.models.list())


def limpiar(texto: str) -> str:
    """Quita el razonamiento <think>...</think> que algunos modelos locales (Qwen3) incluyen."""
    return re.sub(r"<think>.*?</think>", "", texto, flags=re.DOTALL).strip()


def resumen_uso() -> dict:
    """Totales de todas las llamadas hechas en esta ejecución."""
    return {
        "llamadas": len(USO),
        "tokens_entrada": sum(u["tokens_entrada"] for u in USO),
        "tokens_salida": sum(u["tokens_salida"] for u in USO),
        "segundos": round(sum(u["segundos"] for u in USO), 2),
    }


def _esperar(intento: int, intentos: int, error: Exception) -> None:
    if intento == intentos - 1:
        return
    espera = 2 ** (intento + 1)
    print(f"[llm] {type(error).__name__}: reintento en {espera} s...", file=sys.stderr)
    time.sleep(espera)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Pregúntale algo a un modelo.")
    ap.add_argument("prompt", nargs="?", help="Lo que le quieres preguntar")
    ap.add_argument("--proveedor", help=f"Uno de: {', '.join(PROVEEDORES)} (por defecto, el de tu .env)")
    ap.add_argument("--temperatura", type=float, default=0.7)
    ap.add_argument("--sistema", help="Instrucciones de sistema (rol, reglas, formato)")
    ap.add_argument("--modelos", action="store_true", help="Lista los modelos disponibles del proveedor")
    args = ap.parse_args()
    if args.modelos:
        print("\n".join(listar_modelos(args.proveedor)))
        sys.exit()
    if not args.prompt:
        ap.error("escribe una pregunta entre comillas, o usa --modelos")
    print(preguntar(args.prompt, sistema=args.sistema, proveedor=args.proveedor, temperatura=args.temperatura))
    print(f"\n[uso] {resumen_uso()}", file=sys.stderr)
