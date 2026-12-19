"""Valida descripciones simuladas. No accede al hardware ni instala controladores."""
import json
from pathlib import Path
import sys


def validar(doc):
    if not isinstance(doc, dict) or type(doc.get("schema")) is not int or doc["schema"] != 1 or doc.get("simulacion") is not True:
        raise ValueError("Se requiere una simulación con el esquema 1.")
    if not isinstance(doc.get("modulos"), list) or not doc["modulos"]:
        raise ValueError("Falta la lista de módulos.")
    ids = set()
    for modulo in doc["modulos"]:
        if not isinstance(modulo, dict) or modulo.get("tipo") not in ("pantalla", "camara", "imu"):
            raise ValueError("Tipo de módulo inválido.")
        nombre = modulo.get("id")
        if not isinstance(nombre, str) or not nombre.strip() or nombre in ids:
            raise ValueError("Cada módulo necesita un identificador de texto único.")
        ids.add(nombre)
        campos = ["hz"] if modulo["tipo"] == "imu" else ["hz", "ancho_px", "alto_px"]
        for campo in campos:
            if type(modulo.get(campo)) is not int or modulo[campo] <= 0:
                raise ValueError(f"{nombre} requiere {campo} entero positivo.")
    return len(ids)


if __name__ == "__main__":
    try:
        ruta = Path(sys.argv[1] if len(sys.argv) > 1 else "ejemplos/visor.json")
        print(f"Descripción válida con {validar(json.loads(ruta.read_text(encoding='utf-8')))} módulos simulados.")
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
