Aquí tienes el planificador estructurado para la implementación del requisito MCP solicitado.

### 1. Pasos de Implementación

1.  **Definir la estructura de datos:** Asegurar que `tareas` sea una lista mutable (preferiblemente tipo `list` o `array`) capaz de contener diccionarios con claves `id`, `titulo` y `prioridad`.
2.  **Implementar lógica de prioridad en `agregar`:**
    *   Validar que el argumento `prioridad` sea uno de los valores permitidos: `"alta"`, `"media"` o `"baja"`.
    *   Si el valor no coincide, lanzar excepción `ValueError` con un mensaje específico.
    *   Asignar por defecto `"media"` si no se proporciona.
3.  **Actualizar lógica de `agregar`:** Incluir la prioridad en el diccionario de la tarea nueva (`{"id": ..., "titulo": ..., "prioridad": ...}`).
4.  **Implementar función `filtrar_por_prioridad`:**
    *   Recibir lista `tareas` y una variable `prioridad`.
    *   Iterar sobre la lista original.
    *   Seleccionar elementos donde el atributo `prioridad` coincida con el argumento.
    *   Devolver una nueva lista con los elementos filtrados.
5.  **Validar integridad de funciones existentes:** Confirmar que `agregar` y `pendientes` sigan operando correctamente sobre la lista modificada sin romper sus lógicas originales (excepto la actualización interna de `agregar`).

### 2. Criterios de Éxito

*   **Manejo de Errores:** La función `agregar` debe lanzar `ValueError` si se intenta agregar una prioridad no válida (ej. "urgente", 1, "Alta").
*   **Comportamiento por Defecto:** Al llamar a `agregar(tareas, titulo)` sin especificar prioridad, el elemento resultante debe tener `"prioridad": "media"`.
*   **Funcionalidad de Filtrado:** La función `filtrar_por_prioridad` debe retornar solo las tareas con la prioridad solicitada. Debe manejar casos donde la lista esté vacía o no contenga elementos con esa prioridad (devolviendo una lista vacía).
*   **Regresión:** Las funciones `agregar` y `pendientes` deben seguir generando IDs incrementales correctos y devolviendo copias de la lista respectivamente.

### 3. Pruebas de Caso (Test Cases)

#### Prueba A: Caso Válido - Añadir tarea con prioridad explícita
*   **Entrada:** `agregar([{"id":1, ...}], "Comer", "alta")`
*   **Esperado:** Devuelve la tarea creada con `"prioridad": "alta"`. La lista de tareas se actualiza.

#### Prueba B: Caso Válido - Añadir tarea por defecto (regresión)
*   **Entrada:** `agregar([{"id":1, ...}], "Dormir")`
*   **Esperado:** Devuelve la tarea creada con `"prioridad": "media"`.

#### Prueba C: Caso Inválido - Prioridad no existente
*   **Entrada:** `agregar([{"id":1, ...}], "Trabajar", "urgente")`
*   **Esperado:** Se lanza `ValueError` con mensaje indicando prioridad inválida. La lista original no se modifica.

#### Prueba D: Caso de Filtrado - Prioridad existe
*   **Entrada:** `filtrar_por_prioridad([{prio:"alta"}, {prio:"media"}, {prio:"alta"}], "alta")`
*   **Esperado:** Devuelve una nueva lista con las dos tareas de prioridad "alta".

#### Prueba E: Caso de Filtrado - Prioridad no existe (Empty Result)
*   **Entrada:** `filtrar_por_prioridad([{prio:"alta"}], "baja")`
*   **Esperado:** Devuelve una lista vacía `[]`.

#### Prueba F: Caso de Regresión - Función pendientes
*   **Entrada:** `pendientes([{"id":1}, {"id":2}])`
*   **Esperado:** Devuelve `[{"id":1}, {"id":2}]` (copia de la lista).

#### Prueba G: Caso de Regresión - ID incrementado
*   **Entrada:** Lista con 0 elementos -> `agregar(...)` -> `pendientes()`.
*   **Esperado:** El primer elemento debe tener `id: 1`.