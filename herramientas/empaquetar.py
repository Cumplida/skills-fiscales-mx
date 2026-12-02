#!/usr/bin/env python3
"""Arma paquetes/<skill>.zip para subir cada skill a claude.ai: la carpeta de la skill en la raíz del ZIP.

    python3 herramientas/empaquetar.py            escribe los ZIP
    python3 herramientas/empaquetar.py --revisar  sale con 1 si un ZIP no corresponde a su carpeta (lo usa el CI)

Los ZIP son reproducibles: misma fecha y mismos permisos en cada archivo, en orden alfabético.
"""

import io
import pathlib
import sys
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FECHA = (2026, 12, 1, 0, 0, 0)


def zip_de(carpeta):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in carpeta.rglob("*") if p.is_file()):
            info = zipfile.ZipInfo(f"{carpeta.name}/{f.relative_to(carpeta).as_posix()}", FECHA)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, f.read_bytes())
    return buf.getvalue()


def main():
    revisar = "--revisar" in sys.argv[1:]
    destino = RAIZ / "paquetes"
    destino.mkdir(exist_ok=True)
    malos = []
    for carpeta in sorted(p for p in (RAIZ / "skills").iterdir() if p.is_dir()):
        datos = zip_de(carpeta)
        ruta = destino / f"{carpeta.name}.zip"
        if ruta.exists() and ruta.read_bytes() == datos:
            continue
        if revisar:
            malos.append(ruta.name)
        else:
            ruta.write_bytes(datos)
            print(f"escrito paquetes/{ruta.name}")
    if malos:
        print("ZIP que no corresponden a su carpeta: " + ", ".join(malos) + ". Corra: python3 herramientas/empaquetar.py")
        sys.exit(1)
    if revisar:
        print("Paquetes al día.")


if __name__ == "__main__":
    main()
