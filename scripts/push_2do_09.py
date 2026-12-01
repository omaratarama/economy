#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replica exactamente la operación de la herramienta MCP push_files para el
Tema 09 de 2.º de secundaria en GitHub (omaratarama/economy, rama main).

Es decir, crea UN SOLO commit con los 6 archivos indicados usando la Git Data
API de GitHub (blobs -> tree con base_tree -> commit -> PATCH de la ref), con
el contenido EXACTO de los archivos locales leído desde disco (UTF-8). Si la
llamada falla por conflicto de fast-forward u otro error transitorio, reintenta
la MISMA operación hasta 3 veces, recuperando en cada reintento el head
actualizado por otros agentes que publican en paralelo.

Requiere el PAT en /home/z/my-project/.secrets/github_pat.txt (igual que los
scripts push_github.py y push_2do_*.py del proyecto). El PAT nunca se imprime.
"""
import json
import sys
import time
import urllib.error
import urllib.request

OWNER = "omaratarama"
REPO = "economy"
BRANCH = "main"
PAT_PATH = "/home/z/my-project/.secrets/github_pat.txt"
AUTHOR_NAME = "omaratarama"
AUTHOR_EMAIL = "363229610+omaratarama@users.noreply.github.com"

MENSAJE = ("Tema 09 de 2.º de secundaria — Elasticidad de oferta y demanda: "
           "seis archivos elaborados y verificados")

DIR_LOCAL = ("/home/z/my-project/download/ECONOMIA_SECUNDARIA/"
             "2DO_SECUNDARIA/09_ELASTICIDAD_DE_OFERTA_Y_DEMANDA")
DIR_REPO = "2DO_SECUNDARIA/09_ELASTICIDAD_DE_OFERTA_Y_DEMANDA"

NOMBRES = ["separata.html", "cuestionario.html", "practica_A.html",
           "practica_B.html", "practica_C.html", "apuntes_pizarra.html"]

MAX_REINTENTOS = 3          # reintentos adicionales tras el primer intento
ESPERA_SEG = 5              # pausa entre reintentos


def api(metodo, ruta, datos=None):
    pat = open(PAT_PATH).read().strip()
    req = urllib.request.Request(
        f"https://api.github.com/repos/{OWNER}/{REPO}/{ruta}",
        data=json.dumps(datos).encode() if datos is not None else None,
        headers={"Authorization": "Bearer " + pat,
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "proyecto-economia",
                 "Content-Type": "application/json"},
        method=metodo)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def push_files_equivalente():
    """Un intento completo: 6 blobs + tree + commit + ref. Devuelve el SHA."""
    ref = api("GET", "git/ref/heads/" + BRANCH)
    head = ref["object"]["sha"]
    files = []
    for nombre in NOMBRES:
        ruta_repo = f"{DIR_REPO}/{nombre}"
        with open(f"{DIR_LOCAL}/{nombre}", encoding="utf-8") as f:
            contenido = f.read()
        blob = api("POST", "git/blobs", {"content": contenido, "encoding": "utf-8"})
        files.append({"path": ruta_repo, "mode": "100644",
                      "type": "blob", "sha": blob["sha"]})
        print(f"  blob ok: {ruta_repo}", flush=True)
    tree = api("POST", "git/trees", {"base_tree": head, "tree": files})
    commit = api("POST", "git/commits", {
        "message": MENSAJE,
        "tree": tree["sha"],
        "parents": [head],
        "author": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL},
        "committer": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL},
    })
    api("PATCH", f"git/refs/heads/{BRANCH}", {"sha": commit["sha"], "force": False})
    return commit["sha"]


def main():
    if sys.version_info < (3, 7):
        sys.exit("Se requiere Python 3.7+")
    ultimo_error = None
    for intento in range(1, MAX_REINTENTOS + 2):
        try:
            print(f"Intento {intento} de {MAX_REINTENTOS + 1}...", flush=True)
            sha = push_files_equivalente()
            print(f"PUSH_OK commit={sha} rama={BRANCH} repo={OWNER}/{REPO}")
            print("Rutas subidas:")
            for nombre in NOMBRES:
                print(f"  {DIR_REPO}/{nombre}")
            return 0
        except urllib.error.HTTPError as e:
            cuerpo = e.read().decode(errors="replace")[:400]
            print(f"  HTTP {e.code}: {cuerpo}", flush=True)
            ultimo_error = f"HTTP {e.code}: {cuerpo}"
        except Exception as e:  # errores transitorios de red, etc.
            print(f"  Error: {e}", flush=True)
            ultimo_error = str(e)
        if intento <= MAX_REINTENTOS:
            print(f"  Reintentando en {ESPERA_SEG}s (recupera head actualizado)...",
                  flush=True)
            time.sleep(ESPERA_SEG)
    print(f"PUSH_FALLO tras {MAX_REINTENTOS + 1} intentos: {ultimo_error}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
