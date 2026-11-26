"""app.py — Práctica 9: interfaz web de tu agente con Gradio.

    python app.py            # abre http://127.0.0.1:7860

Para publicarla gratis: crea un Space en huggingface.co (SDK: Gradio), sube este repo
y pon tus claves en Settings → Variables and secrets (NUNCA en el código).
"""
import gradio as gr

from llm import preguntar


def responder(mensaje: str, historial: list) -> str:
    # TODO: cambia esto por tu agente, por ejemplo:
    #   from agente import agente
    #   return agente(mensaje)
    return preguntar(mensaje)


demo = gr.ChatInterface(
    responder,
    title="Mi agente",  # TODO: el nombre de tu proyecto
    description="TODO: una frase de qué hace y qué NO hace tu agente.",
    examples=["TODO: un ejemplo de petición", "TODO: otro ejemplo"],
)

if __name__ == "__main__":
    demo.launch()
