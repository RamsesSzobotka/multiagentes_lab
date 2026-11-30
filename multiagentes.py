import asyncio
import subprocess
import sys
from pathlib import Path

from mcp import Client
from mcp.types import TextContent
from mcp_requisitos import mcp
from ollama import chat

MODELO = "qwen3:4b"
EVID = Path("evidencias")
EVID.mkdir(exist_ok=True)


async def leer_requisito():
    async with Client(mcp) as cliente:
        resultado = await cliente.call_tool(
            "requisito_prioridad", {}
        )
        if resultado.is_error:
            raise RuntimeError("Falló la herramienta MCP")
        return "\n".join(
            x.text for x in resultado.content
            if isinstance(x, TextContent)
        )


def consultar(rol, instruccion, datos):
    respuesta = chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": instruccion},
            {"role": "user", "content": datos},
        ],
        think=False,
    )
    return respuesta.message.content or ""


async def proponer():
    req = await leer_requisito()
    base = Path("tareas.py").read_text(encoding="utf-8")
    plan = consultar(
        "planificador",
        "Eres planificador. Define pasos, criterios y pruebas. "
        "No escribas código ni inventes requisitos.",
        "REQUISITO MCP:\n" + req + "\nCÓDIGO:\n" + base,
    )
    (EVID / "01_plan.md").write_text(plan, encoding="utf-8")
    propuesta = consultar(
        "implementador",
        "Eres implementador. Propón tareas.py y tests completos. "
        "Conserva API antigua; no uses paquetes externos.",
        "REQUISITO:\n" + req + "\nPLAN:\n" + plan
        + "\nCÓDIGO ACTUAL:\n" + base,
    )
    (EVID / "02_propuesta.md").write_text(
        propuesta, encoding="utf-8"
    )
    print("Revise 01_plan.md y 02_propuesta.md.")


async def revisar():
    req = await leer_requisito()
    pruebas = subprocess.run(
        [sys.executable, "-m", "unittest", "discover",
         "-s", "tests", "-v"],
        capture_output=True, text=True, timeout=30,
    )
    evidencia = ("REQUISITO:\n" + req
        + "\nCÓDIGO:\n" + Path("tareas.py").read_text(encoding="utf-8")
        + "\nTESTS:\n" + Path("tests/test_tareas.py").read_text(encoding="utf-8")
        + "\nRESULTADO:\n" + pruebas.stdout + pruebas.stderr)
    informe = consultar(
        "revisor",
        "Evalúa requisito, seguridad y pruebas. Señala faltantes; "
        "no afirmes que todo pasa si no hay evidencia.",
        evidencia,
    )
    (EVID / "03_revision.md").write_text(
        informe, encoding="utf-8"
    )
    print("Exit code pruebas:", pruebas.returncode)
    print("Revise evidencias/03_revision.md")


async def documentar():
    plan = (EVID / "01_plan.md").read_text(encoding="utf-8")
    codigo = Path("tareas.py").read_text(encoding="utf-8")
    pruebas = Path("tests/test_tareas.py").read_text(encoding="utf-8")
    doc = consultar(
        "documentador",
        "Eres documentador. Propón un README.md claro para el proyecto. "
        "No escribas archivos ni inventes requisitos ni comandos.",
        "PLAN:\n" + plan + "\nCÓDIGO:\n" + codigo + "\nTESTS:\n" + pruebas,
    )
    (EVID / "06_readme_sugerido.md").write_text(doc, encoding="utf-8")
    print("Revise evidencias/06_readme_sugerido.md")


if __name__ == "__main__":
    modo = input("Modo (proponer/revisar/documentar): ").strip()
    acciones = {
        "proponer": proponer,
        "revisar": revisar,
        "documentar": documentar,
    }
    asyncio.run(acciones.get(modo, proponer)())
