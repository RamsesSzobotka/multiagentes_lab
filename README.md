# Gestor de tareas con prioridad

Funciones mínimas en memoria para administrar tareas con prioridad `alta`, `media` o `baja`.

## API

- `agregar(tareas, titulo, prioridad="media")` → agrega y devuelve la tarea `{"id", "titulo", "prioridad"}`. Lanza `ValueError` si el título está vacío o la prioridad no es válida.
- `filtrar_por_prioridad(tareas, prioridad)` → nueva lista con las tareas de esa prioridad. Lanza `ValueError` si la prioridad no es válida.
- `pendientes(tareas)` → copia de la lista (no la lista original).

Las tareas creadas sin la clave `prioridad` (API anterior) cuentan como `"media"` al filtrar.

## Uso

```python
from tareas import agregar, filtrar_por_prioridad, pendientes

tareas = []
agregar(tareas, "Finalizar proyecto", "alta")
agregar(tareas, "Reunión semanal")          # prioridad "media"
print(filtrar_por_prioridad(tareas, "alta"))
```

## Pruebas

```bash
python -m unittest discover -s tests -v
```

12 pruebas: valores válidos, valor por defecto, prioridades inválidas (`"urgente"`, `1`, `None`, `True`), lista intacta tras error, filtro con y sin coincidencias, copia de `pendientes` e IDs incrementales.

## Flujo multiagente

```bash
python -m pip install ollama "mcp[cli]"
python multiagentes.py    # proponer | revisar | documentar
```

- `mcp_requisitos.py`: servidor MCP `RequisitosLab` con la herramienta de solo lectura `requisito_prioridad` (transporte en memoria).
- `multiagentes.py`: Planificador → Implementador → Revisor (+ Documentador) sobre `qwen3:4b` local. Escribe trazas en `evidencias/`; nunca modifica el repositorio.
- `verificar_mcp.py`: imprime la respuesta de la herramienta MCP en `evidencias/00_mcp_requisito.txt`.

## CI

`.github/workflows/ci.yml` ejecuta las pruebas en cada PR y push a `main`. Tras un push a `main` con pruebas verdes, el job `delivery` empaqueta `tareas.py` como artefacto `paquete-lab`. **Empaquetar no es desplegar**: no hay staging ni producción.

## Límites

Modelo local pequeño: sus textos no sustituyen pruebas ni revisión humana. Las decisiones de alcance se toman contra el requisito MCP.
