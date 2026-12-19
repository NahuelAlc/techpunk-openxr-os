from copy import deepcopy
import json
from pathlib import Path
import unittest

from comparar import comparar


class Comparacion(unittest.TestCase):
    def setUp(self):
        self.base = json.loads(Path("ejemplos/visor.json").read_text(encoding="utf-8"))
        self.otra = deepcopy(self.base)

    def test_orden_indiferente(self):
        self.otra["modulos"].reverse()
        self.assertEqual(comparar(self.base, self.otra), [])

    def test_cambio_camara(self):
        otra = json.loads(Path("ejemplos/visor-1080p.json").read_text(encoding="utf-8"))
        self.assertEqual(comparar(self.base, otra), [{
            "id": "cam-0", "accion": "modificar",
            "campos": {"ancho_px": [1280, 1920], "alto_px": [720, 1080], "hz": [60, 30]}
        }])

    def test_retirar_y_anadir(self):
        retirado = self.otra["modulos"].pop()
        self.assertEqual(comparar(self.base, self.otra), [
            {"id": retirado["id"], "accion": "retirar", "modulo": retirado}
        ])
        self.assertEqual(comparar(self.otra, self.base)[0]["accion"], "añadir")

    def test_sustitucion(self):
        self.otra["modulos"][2] = {"id": "cam-0", "tipo": "imu", "hz": 200}
        self.assertEqual(comparar(self.base, self.otra)[0]["accion"], "sustituir")

    def test_rechaza_manifiesto_invalido(self):
        self.otra["modulos"][1]["hz"] = -1
        self.assertRaises(ValueError, comparar, self.base, self.otra)
