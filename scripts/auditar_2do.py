#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditoría integral del grado 2.º de secundaria: ejecuta verificar_tema_v2.py
sobre cada carpeta de tema existente y resume el resultado. Uso:
    python3 auditar_2do.py
"""
import os
import subprocess
import sys

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/2DO_SECUNDARIA"
VERIF = "/home/z/my-project/scripts/verificar_tema_v2.py"

def main():
    carpetas = sorted(
        c for c in os.listdir(BASE)
        if os.path.isdir(os.path.join(BASE, c)) and c[:2].isdigit()
    )
    if not carpetas:
        print("No hay carpetas de temas en", BASE)
        sys.exit(1)
    fallidas = []
    for c in carpetas:
        ruta = os.path.join(BASE, c)
        print("== " + c)
        r = subprocess.run([sys.executable, VERIF, ruta],
                           capture_output=True, text=True)
        salida = (r.stdout or "").strip()
        lineas = salida.splitlines()
        resumen = lineas[-1] if lineas else ""
        print("   " + resumen)
        if r.returncode != 0:
            fallidas.append(c)
            for l in lineas:
                if l.startswith(" -") or "problema" in l:
                    print("   " + l)
    total = len(carpetas)
    ok = total - len(fallidas)
    print(f"\nRESUMEN: {ok}/{total} temas aprobados en 2.º de secundaria")
    if fallidas:
        print("CON PROBLEMAS: " + ", ".join(fallidas))
        sys.exit(1)
    print("AUDITORÍA COMPLETA: todos los temas cumplen la estructura y el estándar.")

if __name__ == "__main__":
    main()
