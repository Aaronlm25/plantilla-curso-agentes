"""servidor_mcp.py — Práctica 7: tu propio servidor MCP (registro de postulaciones en SQLite).

Requiere el SDK de MCP 2.x (requirements-semana2.txt). En la versión 1.x la clase se llamaba FastMCP.

Probarlo con el inspector (abre una página en el navegador):
    mcp dev servidor_mcp.py

Usarlo desde tu agente: ver mcp_puente.py.

Cámbialo por el registro que necesite tu proyecto (artículos, tickets, experimentos...).
"""
from __future__ import annotations

import sqlite3
from datetime import date
from pathlib import Path

from mcp.server.mcpserver import MCPServer  # en mcp 1.x se llamaba FastMCP

BD = Path(__file__).parent / "datos" / "registro.db"
ESTADOS = ["por postular", "postulado", "entrevista", "rechazo", "oferta"]

mcp = MCPServer("registro-postulaciones")


def conexion() -> sqlite3.Connection:
    con = sqlite3.connect(BD)
    con.execute(
        """CREATE TABLE IF NOT EXISTS postulaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            empresa TEXT NOT NULL,
            puesto TEXT NOT NULL,
            enlace TEXT,
            estado TEXT NOT NULL DEFAULT 'por postular',
            fecha TEXT NOT NULL
        )"""
    )
    return con


@mcp.tool()
def agregar(empresa: str, puesto: str, enlace: str = "") -> str:
    """Registra una nueva postulación con estado 'por postular'. Devuelve su id."""
    with conexion() as con:
        cur = con.execute(
            "INSERT INTO postulaciones (empresa, puesto, enlace, fecha) VALUES (?, ?, ?, ?)",
            (empresa, puesto, enlace, date.today().isoformat()),
        )
    return f"Registrada con id {cur.lastrowid}"


@mcp.tool()
def listar(estado: str = "") -> str:
    """TODO: devuelve las postulaciones (todas, o solo las del `estado` dado) como texto,
    una por línea: id | empresa | puesto | estado | fecha. Usa SIEMPRE parámetros (?),
    nunca f-strings en el SQL (pregunta en clase por qué)."""
    raise NotImplementedError("TODO: listar")


@mcp.tool()
def actualizar_estado(id: int, estado: str) -> str:
    """TODO: cambia el estado de una postulación. Rechaza estados que no estén en ESTADOS
    y avisa si el id no existe."""
    raise NotImplementedError("TODO: actualizar_estado")


if __name__ == "__main__":
    mcp.run()
