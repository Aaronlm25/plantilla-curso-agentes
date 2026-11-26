"""verificar_entorno.py — revisa que tu entorno esté listo para el curso.

    python verificar_entorno.py

Córrelo en la sesión 0 y cada vez que algo «no funcione». Si algo sale en ❌,
pega la salida completa en el canal #errores.
"""
import importlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

# En Windows la consola puede no usar UTF-8: sin esto, los emojis y acentos pueden fallar.
for _flujo in (sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

RAIZ = Path(__file__).parent
problemas = 0


def ok(msg):
    print(f"  ✅ {msg}")


def aviso(msg):
    print(f"  ⚠️  {msg}")


def mal(msg):
    global problemas
    problemas += 1
    print(f"  ❌ {msg}")


def git(*args):
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


print("\n1. Python")
v = sys.version_info
if v >= (3, 10):
    ok(f"Python {v.major}.{v.minor}")
else:
    mal(f"Python {v.major}.{v.minor}: necesitas 3.10 o más nuevo")
if sys.platform == "win32":
    aviso("Estás en Windows sin WSL. El curso usa la terminal de Linux: instala WSL2 "
          "(PowerShell como administrador: wsl --install) o usa Codespaces. "
          "Si no puedes, sigue la sección «Windows sin WSL» del README.")
if sys.prefix != sys.base_prefix or os.getenv("CODESPACES") or os.getenv("REMOTE_CONTAINERS"):
    ok("Entorno virtual o contenedor activo")
else:
    aviso("No estás en un entorno virtual. Actívalo con: source .venv/bin/activate "
          "(Windows PowerShell: .venv\\Scripts\\Activate.ps1)")

print("\n2. Librerías")
for modulo, paquete in [("openai", "openai"), ("dotenv", "python-dotenv"), ("pydantic", "pydantic"), ("yaml", "pyyaml")]:
    try:
        importlib.import_module(modulo)
        ok(paquete)
    except ImportError:
        mal(f"Falta {paquete}. Corre: pip install -r requirements.txt")

print("\n3. Git")
if not shutil.which("git"):
    mal("Git no está instalado o no está en el PATH. Linux/WSL: sudo apt install git · "
        "macOS: xcode-select --install · Windows: instala «Git for Windows» desde git-scm.com "
        "y abre una terminal NUEVA")
else:
    for campo in ("user.name", "user.email"):
        codigo, valor = git("config", campo)
        ok(f"{campo} = {valor}") if valor else mal(f"Falta: git config --global {campo} \"...\"")
    codigo, _ = git("rev-parse", "--is-inside-work-tree")
    if codigo == 0:
        codigo, remoto = git("remote", "get-url", "origin")
        ok(f"Repositorio con remoto: {remoto}") if remoto else aviso("El repo no tiene remoto 'origin' en GitHub")
    else:
        aviso("Esta carpeta no es un repositorio de Git")

print("\n4. Archivo .env")
env = RAIZ / ".env"
if not env.exists():
    mal("No existe .env. Corre: cp .env.example .env  y pega tus claves")
else:
    ok(".env existe")
    if shutil.which("git"):
        codigo, _ = git("check-ignore", "-q", ".env")
        ok(".env está en .gitignore (no se subirá)") if codigo == 0 else mal(".env NO está ignorado: tus claves se subirían a GitHub")

print("\n5. Proveedores de modelos (se necesita al menos 2 funcionando)")
try:
    import llm
except Exception as e:  # noqa: BLE001
    mal(f"No se pudo importar llm.py: {e}")
    llm = None

def ollama_corriendo() -> bool:
    """Revisa en 2 s si Ollama responde, para no esperar reintentos si no está instalado."""
    import urllib.request
    url = os.getenv("OLLAMA_URL", llm.PROVEEDORES["ollama"]["base_url"]).rstrip("/") + "/models"
    try:
        urllib.request.urlopen(url, timeout=2)
        return True
    except Exception:  # noqa: BLE001
        return False


funcionan = []
if llm:
    for nombre in llm.PROVEEDORES:
        if nombre == "ollama" and not ollama_corriendo():
            print("  ·  ollama: no está corriendo o no está instalado (se omite). Inícialo con: ollama serve")
            continue
        try:
            respuesta = llm.preguntar(
                "Responde únicamente con la palabra: OK", proveedor=nombre, temperatura=0, intentos=1
            )
        except RuntimeError as e:
            if "Falta" in str(e):
                print(f"  ·  {nombre}: sin clave en .env (se omite)")
                continue
            mal(f"{nombre}: {e}")
            continue
        except Exception as e:  # noqa: BLE001
            texto = str(e).splitlines()[0][:150]
            pista = " → revisa que la clave esté completa y vigente" if "401" in texto or "403" in texto else ""
            mal(f"{nombre}: {type(e).__name__}: {texto}{pista}")
            continue
        seg = llm.USO[-1]["segundos"] if llm.USO else "?"
        ok(f"{nombre} ({llm.config(nombre)[1]}) respondió «{respuesta[:30]}» en {seg} s")
        funcionan.append(nombre)
    if len(funcionan) >= 2:
        ok(f"Tienes {len(funcionan)} proveedores: {', '.join(funcionan)}")
    else:
        mal(f"Solo funciona(n) {len(funcionan)}: configura al menos 2 (uno de respaldo)")
    activo = os.getenv("LLM_PROVEEDOR", "ollama")
    if funcionan and activo not in funcionan:
        aviso(f"LLM_PROVEEDOR={activo} no funciona; cámbialo a uno de: {', '.join(funcionan)}")

print("\n" + ("✅ Todo listo para el curso." if problemas == 0 else f"❌ {problemas} problema(s) por resolver."))
sys.exit(1 if problemas else 0)
