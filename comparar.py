"""Compara dos manifiestos de visor sin interactuar con dispositivos."""
import argparse
import json
from pathlib import Path
from validar import validar


def comparar(anterior, nuevo):
    """Compara por identificador estable, sin depender del orden del manifiesto."""
    validar(anterior)
    validar(nuevo)
    antes = {m["id"]: m for m in anterior["modulos"]}
    despues = {m["id"]: m for m in nuevo["modulos"]}
    cambios = []
    for identificador in sorted(antes.keys() | despues.keys()):
        a, b = antes.get(identificador), despues.get(identificador)
        if a is None:
            cambios.append({"id": identificador, "accion": "añadir", "modulo": b})
        elif b is None:
            cambios.append({"id": identificador, "accion": "retirar", "modulo": a})
        elif a["tipo"] != b["tipo"]:
            cambios.append({"id": identificador, "accion": "sustituir", "antes": a, "despues": b})
        elif a != b:
            campos = {k: [a.get(k), b.get(k)] for k in sorted(a.keys() | b.keys())
                      if k not in a or k not in b or a[k] != b[k]}
            cambios.append({"id": identificador, "accion": "modificar", "campos": campos})
    return cambios


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("anterior", type=Path)
    cli.add_argument("nuevo", type=Path)
    args = cli.parse_args()
    try:
        datos = [json.loads(p.read_text(encoding="utf-8")) for p in (args.anterior, args.nuevo)]
        print(json.dumps(comparar(*datos), indent=2, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
