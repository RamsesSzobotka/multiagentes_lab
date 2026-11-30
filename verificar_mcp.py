import asyncio
from pathlib import Path
from multiagentes import leer_requisito

async def main():
    texto = await leer_requisito()
    salida = ("Herramienta MCP: requisito_prioridad\n"
              "Transporte: en memoria (Client(MCPServer))\n"
              f"Respuesta: {texto}\n")
    Path("evidencias/00_mcp_requisito.txt").write_text(salida, encoding="utf-8")
    print(salida)

asyncio.run(main())
