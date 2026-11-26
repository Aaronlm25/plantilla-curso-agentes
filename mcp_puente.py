"""mcp_puente.py — conecta cualquier servidor MCP a tu agente (ya resuelto, no hace falta modificarlo).
Escrito para el SDK de MCP versión 2.x (pip install "mcp[cli]>=2,<3").

Convierte las herramientas del servidor al formato que entiende conversar() y las ejecuta.

En agente.py:
    from mcp_puente import ServidorMCP
    registro = ServidorMCP([sys.executable, "servidor_mcp.py"])
    HERRAMIENTAS += registro.herramientas()
    for nombre in registro.nombres():
        FUNCIONES[nombre] = lambda _n=nombre, **args: registro.llamar(_n, args)

Probarlo solo:
    python mcp_puente.py
"""
from __future__ import annotations

import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class ServidorMCP:
    """Cliente MCP sencillo: abre el servidor, hace una operación y lo cierra."""

    def __init__(self, comando: list[str]):
        self.parametros = StdioServerParameters(command=comando[0], args=comando[1:])
        self._herramientas: list[dict] | None = None

    async def _con_sesion(self, operacion):
        async with stdio_client(self.parametros) as (lectura, escritura):
            async with ClientSession(lectura, escritura) as sesion:
                await sesion.initialize()
                return await operacion(sesion)

    def herramientas(self) -> list[dict]:
        """Las herramientas del servidor, en formato de function calling."""
        if self._herramientas is None:
            async def listar(sesion):
                res = await sesion.list_tools()
                return [
                    {
                        "type": "function",
                        "function": {
                            "name": t.name,
                            "description": t.description or "",
                            "parameters": t.input_schema,
                        },
                    }
                    for t in res.tools
                ]
            self._herramientas = asyncio.run(self._con_sesion(listar))
        return self._herramientas

    def nombres(self) -> list[str]:
        return [h["function"]["name"] for h in self.herramientas()]

    def llamar(self, nombre: str, argumentos: dict) -> str:
        async def llamar(sesion):
            res = await sesion.call_tool(nombre, argumentos)
            texto = "\n".join(c.text for c in res.content if getattr(c, "type", "") == "text")
            return f"Error: {texto}" if res.is_error else texto
        return asyncio.run(self._con_sesion(llamar))


if __name__ == "__main__":
    servidor = ServidorMCP([sys.executable, "servidor_mcp.py"])
    print("Herramientas:", servidor.nombres())
    print(servidor.llamar("agregar", {"empresa": "Empresa de prueba", "puesto": "Puesto de prueba"}))
