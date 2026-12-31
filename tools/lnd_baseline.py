#!/usr/bin/env python3
"""Genera y consulta el .lnd-baseline: la deuda heredada congelada.

El corpus anterior a la v1.2 trae avisos en modo estricto (claves sin
registrar como «seccion», documentos sin «@fuente»...). Si el CI los trata como
errores, nadie puede mergear y la salida facil es inventar fuentes para pasar
el lint. El baseline congela esa deuda por archivo y por hash: el trinquete
solo muerde a lo que se toca o se crea.

Formato (JSON, una entrada por archivo):
    {"version": 1, "corte": "2026-12-31",
     "archivos": {"ruta/relativa.lnd": {"sha256": "…", "estricto": 52}}}

Uso:
    lnd_baseline.py --generar [--raiz .] [--corte 2026-12-31]
    lnd_baseline.py --verificar [--raiz .]      # sale 1 si algún archivo del
                                                # baseline cambió (nueva deuda)
"""

import argparse
import hashlib
import json
import pathlib
import subprocess
import sys

AQUI = pathlib.Path(__file__).resolve().parent
VALIDADOR = AQUI / "lnd_check_v12.py"
NOMBRE = ".lnd-baseline"


def sha256(ruta: pathlib.Path) -> str:
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def lnd_files(raiz: pathlib.Path):
    return sorted(
        p for p in raiz.rglob("*.lnd")
        if ".paquidermus" not in p.parts and ".git" not in p.parts
    )


def errores_estricto(ruta: pathlib.Path) -> int:
    """Errores del validador en modo estricto, contados con su propia salida JSON."""
    out = subprocess.run(
        [sys.executable, str(VALIDADOR), "--estricto", "--json", str(ruta)],
        capture_output=True, text=True,
    )
    try:
        datos = json.loads(out.stdout)
    except json.JSONDecodeError:
        return 0
    return sum(r.get("errores", 0) for r in datos)


def generar(raiz: pathlib.Path, corte: str) -> dict:
    archivos = {}
    for ruta in lnd_files(raiz):
        n = errores_estricto(ruta)
        if n:
            archivos[str(ruta.relative_to(raiz))] = {
                "sha256": sha256(ruta),
                "estricto": n,
            }
    datos = {"version": 1, "corte": corte, "archivos": archivos}
    (raiz / NOMBRE).write_text(
        json.dumps(datos, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return datos


def cargar(raiz: pathlib.Path) -> dict:
    ruta = raiz / NOMBRE
    if not ruta.exists():
        return {"version": 1, "corte": None, "archivos": {}}
    return json.loads(ruta.read_text(encoding="utf-8"))


def verificar(raiz: pathlib.Path) -> int:
    datos = cargar(raiz)
    archivos = datos.get("archivos", {})
    salida = 0
    for rel, meta in archivos.items():
        ruta = raiz / rel
        if not ruta.exists():
            continue  # borrado: la deuda baja, no es regresión
        if sha256(ruta) != meta.get("sha256"):
            print(f"deuda heredada tocada: {rel} (estaba en el baseline y cambió)")
            salida = 1
    return salida


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--raiz", default=".")
    p.add_argument("--corte", default=None)
    p.add_argument("--generar", action="store_true")
    p.add_argument("--verificar", action="store_true")
    a = p.parse_args(argv)
    raiz = pathlib.Path(a.raiz).resolve()
    if a.generar:
        corte = a.corte or ""
        if not corte:
            import datetime
            corte = datetime.date.today().isoformat()
        datos = generar(raiz, corte)
        print(f"{NOMBRE}: {len(datos['archivos'])} archivos con deuda, corte {corte}")
        print(f"  total de avisos congelados: {sum(v['estricto'] for v in datos['archivos'].values())}")
        return 0
    if a.verificar:
        return verificar(raiz)
    p.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
