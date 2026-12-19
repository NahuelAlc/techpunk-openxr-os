from validar import validar
import json
from pathlib import Path
import unittest


class Modulos(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(Path("ejemplos/visor.json").read_text())

    def test_visor(self):
        self.assertEqual(validar(self.doc), 4)

    def test_duplicado(self):
        self.doc["modulos"][0]["id"] = "cam-0"
        self.assertRaises(ValueError, validar, self.doc)

    def test_frecuencia(self):
        for valor in (0, -1, True, None):
            self.doc["modulos"][2]["hz"] = valor
            self.assertRaises(ValueError, validar, self.doc)

    def test_hardware(self):
        self.doc["simulacion"] = False
        self.assertRaises(ValueError, validar, self.doc)
