PRIORIDADES = ("alta", "media", "baja")


def validar_prioridad(prioridad):
    if prioridad not in PRIORIDADES:
        raise ValueError(f"Prioridad inválida: {prioridad!r}")


def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    # validar_prioridad(prioridad)  <- control eliminado a propósito (paso 31)
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea


def filtrar_por_prioridad(tareas, prioridad):
    validar_prioridad(prioridad)
    return [t for t in tareas if t.get("prioridad", "media") == prioridad]


def pendientes(tareas):
    return list(tareas)
