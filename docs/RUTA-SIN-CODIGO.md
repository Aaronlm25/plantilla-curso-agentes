# Ruta sin código (n8n)

Si no programas, haces las mismas prácticas como flujos en **n8n**, una plataforma visual gratuita si la instalas tú.

## Instalar
```bash
npx n8n            # requiere Node.js 18 o más nuevo
# o con Docker:
docker run -it --rm -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
```
Abre http://localhost:5678. La versión en la nube de n8n es solo de prueba: usa la local.

## Conectar un modelo gratuito
- n8n tiene nodos para **Google Gemini**, **Groq** y **Ollama**. Crea la credencial con tu clave gratuita.
- El nodo de **OpenAI** también acepta una *Base URL* distinta, así que sirve para cualquier proveedor compatible (las URL están en `llm.py`).

## Equivalencias
| Práctica | En n8n |
|---|---|
| P1 | Manual Trigger → nodo de LLM; experimento de temperatura |
| P2 | LLM con salida estructurada → Switch por categoría |
| P3–P5 | La skill es el texto de las instrucciones del nodo de LLM; las pruebas, en una hoja de cálculo |
| P6 | Nodo **AI Agent** con 2 herramientas (HTTP Request, Google Sheets, etc.) |
| P7 | Nodo **MCP Client Tool** conectado a un servidor MCP |
| P8 | Vector Store en memoria + nodo de **confirmación por correo o Telegram** antes de enviar |
| P9 | Exporta el flujo (JSON) al repo y documenta 10 pruebas en una tabla |
| P10 | README, capturas del flujo y video |

Entregas igual que todos: el flujo exportado en JSON va en tu repo, en la carpeta `n8n/`.
