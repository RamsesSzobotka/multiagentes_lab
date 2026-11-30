import unittest
from tareas import agregar, filtrar_por_prioridad, pendientes

class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)
    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")
    def test_titulo_vacio_explicito(self):
        with self.assertRaises(ValueError):
            agregar([], "")

    def test_prioridad_por_defecto_media(self):
        tarea = agregar([], "Leer")
        self.assertEqual(tarea["prioridad"], "media")

    def test_prioridad_explicita(self):
        tarea = agregar([], "Leer", "alta")
        self.assertEqual(tarea["prioridad"], "alta")

    def test_prioridad_invalida(self):
        for valor in ("urgente", 1, None, True):
            with self.assertRaises(ValueError):
                agregar([], "Leer", valor)

    def test_prioridad_invalida_no_modifica_lista(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Leer", "urgente")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B", "media")
        agregar(tareas, "C", "alta")
        resultado = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([t["titulo"] for t in resultado], ["A", "C"])
        self.assertEqual(len(tareas), 3)

    def test_filtrar_sin_coincidencias(self):
        tareas = []
        agregar(tareas, "A", "alta")
        self.assertEqual(filtrar_por_prioridad(tareas, "baja"), [])

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")

    def test_pendientes_devuelve_copia(self):
        tareas = [{"id": 1}]
        copia = pendientes(tareas)
        copia.append({"id": 2})
        self.assertEqual(len(tareas), 1)

    def test_ids_incrementales(self):
        tareas = []
        agregar(tareas, "A")
        self.assertEqual(agregar(tareas, "B")["id"], 2)

if __name__ == "__main__":
    unittest.main()
