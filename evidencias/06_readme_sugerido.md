```markdown
# Gestor de Tareas con Prioridades

Este módulo proporciona un conjunto de funciones para administrar una lista de tareas, gestionando el título, la prioridad y el estado de cada una. Incluye validaciones estrictas en la creación de tareas y capacidades para filtrar o listar tareas específicas.

## Instalación

Asegúrese de tener Python 3 instalado. No se requieren librerías externas; solo utilice el estándar de la biblioteca.

```bash
python -m pip install --upgrade pip
```

## Uso

### Funciones Disponibles

- **`agregar(tareas, titulo, prioridad="media")`**
  Añade una nueva tarea a la lista.
  - `tareas`: Lista mutable de tareas actuales.
  - `titulo`: El nombre de la tarea (requerido, sin espacios extra).
  - `prioridad`: Nivle de urgencia ("alta", "media", "baja"). Por defecto es "media". Si no es válida, lanza `ValueError`.

- **`filtrar_por_prioridad(tareas, prioridad)`**
  Devuelve una nueva lista con solo las tareas que coincidan con la prioridad especificada. La prioridad debe ser válida.

- **`pendientes(tareas)`**
  Devuelve una copia de la lista actual de tareas para modificarla sin afectar al original.

### Ejemplo de Código

```python
from tareas import agregar, filtrar_por_prioridad, pendientes

# Inicializar lista vacía
tareas = []

# Agregar tarea con prioridad alta
nueva_tarea = agregar(tareas, "Finalizar proyecto", "alta")
print(f"Tarea agregada: {nueva_tarea['titulo']} ({nueva_tarea['prioridad']})")

# Agregar tarea sin especificar prioridad (por defecto 'media')
agregar(tareas, "Reunión semanal")

# Filtrar solo las de alta prioridad
tareas_alta = filtrar_por_prioridad(tareas, "alta")
print(f"Tareas altas: {len(tareas_alta)}")

# Obtener copia de pendientes
pendientes_actuales = pendientes(tareas)
```

## Requisitos y Comportamiento

- **Validación de Prioridades:** Solo se aceptan `"alta"`, `"media"` y `"baja"`. Cualquier otro valor (incluyendo `None`, `True` o cadenas mal escritas) provocará una excepción `ValueError`.
- **Por Defecto:** Si no se proporciona prioridad en `agregar`, se asignará `"media"`.
- **Integridad de Datos:** Las funciones respetan la estructura de diccionario `{id, titulo, prioridad}` y aseguran que los IDs sean incrementales.
- **Regresión:** Se mantiene la funcionalidad original de generación de IDs y devoluciones de copias de listas.

## Pruebas

El proyecto incluye una suite completa de pruebas unitarias utilizando `unittest`. Ejecutarlas confirma el correcto manejo de errores, validaciones de entrada, lógica de filtrado y casos de regresión.

```bash
python -m unittest
```

**Cobertura de Casos Clave:**
1. Agregar tarea con prioridad explícita vs por defecto.
2. Manejo de prioridades inválidas (excepciones).
3. Filtrado correcto sin modificar la lista original.
4. Devolución de copias de listas (regresión).
5. Incremento secuencial de IDs.

## Contribución

Para agregar nuevas funcionalidades, asegúrese de actualizar las pruebas correspondientes y validar que no se rompa la integridad de las funciones existentes (`agregar`, `pendientes`).
```