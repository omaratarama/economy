#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica el Tema 10 de 2.º de secundaria (Competencia y estructuras de mercado)
en GitHub (omaratarama/economy, rama main) en UN SOLO commit, replicando la
semántica de la herramienta MCP push_files: obtiene el head de la rama, crea los
blobs, construye un árbol sobre base_tree=head, crea el commit con parent=head y
actualiza la ref solo si es fast-forward (force=false).
Si la ref avanzó por publicación paralela de otros agentes (conflicto de
fast-forward o error transitorio), reintenta la MISMA operación hasta 3 veces,
recuperando en cada reintento el head actualizado.
Usa el PAT guardado en .secrets/github_pat.txt (nunca se imprime). Los commits
se firman con el correo noreply del docente para asociarlos a su cuenta.
No se imprime nunca el contenido de los archivos."""
import json
import urllib.request
import urllib.error
import datetime
import os
import sys
import time

OWNER = "omaratarama"
REPO = "omaratarama/economy"
BRANCH = "main"
MENSAJE = ("Tema 10 de 2.º de secundaria — Competencia y estructuras de mercado: "
           "seis archivos elaborados y verificados")
BASE_LOCAL = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"
DIR_LOCAL = os.path.join(BASE_LOCAL, "2DO_SECUNDARIA",
                         "10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO")
PAT_PATH = "/home/z/my-project/.secrets/github_pat.txt"
AUTHOR_NAME = "omaratarama"
AUTHOR_EMAIL = "363229610+omaratarama@users.noreply.github.com"
INTENTOS_MAX = 4  # intento inicial + hasta 3 reintentos

ARCHIVOS = [
    ("2DO_SECUNDARIA/10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO/separata.html",
     "separata.html"),
    ("2DO_SECUNDARIA/10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO/cuestionario.html",
     "cuestionario.html"),
    ("2DO_SECUNDARIA/10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO/practica_A.html",
     "practica_A.html"),
    ("2DO_SECUNDARIA/10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO/practica_B.html",
     "practica_B.html"),
    ("2DO_SECUNDARIA/10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO/practica_C.html",
     "practica_C.html"),
    ("2DO_SECUNDARIA/10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO/apuntes_pizarra.html",
     "apuntes_pizarra.html"),
]


def api(metodo, ruta, datos=None):
    pat = open(PAT_PATH).read().strip()
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{ruta}",
        data=json.dumps(datos).encode() if datos is not None else None,
        headers={"Authorization": "Bearer " + pat,
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "proyecto-economia",
                 "Content-Type": "application/json"},
        method=metodo)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def intento():
    """Una pasada completa de push_files. Devuelve el SHA del commit creado."""
    ref = api("GET", "git/ref/heads/" + BRANCH)
    head = ref["object"]["sha"]
    tree_items = []
    for ruta_repo, nombre in ARCHIVOS:
        contenido = open(os.path.join(DIR_LOCAL, nombre), encoding="utf-8").read()
        blob = api("POST", "git/blobs", {"content": contenido, "encoding": "utf-8"})
        tree_items.append({"path": ruta_repo, "mode": "100644", "type": "blob",
                           "sha": blob["sha"]})
        print(f"  blob ok: {ruta_repo}")
    tree = api("POST", "git/trees", {"base_tree": head, "tree": tree_items})
    fecha = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    commit = api("POST", "git/commits", {
        "message": MENSAJE,
        "tree": tree["sha"],
        "parents": [head],
        "author": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL, "date": fecha},
        "committer": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL, "date": fecha},
    })
    api_patch_ref(commit["sha"])
    print(f"  commit creado: {commit['sha']} -> {BRANCH} actualizado (fast-forward)")
    return commit["sha"]


def api_patch_ref(sha):
    pat = open(PAT_PATH).read().strip()
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/git/refs/heads/{BRANCH}",
        data=json.dumps({"sha": sha, "force": False}).encode(),
        headers={"Authorization": "Bearer " + pat,
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "proyecto-economia",
                 "Content-Type": "application/json"},
        method="PATCH")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    if not os.path.exists(PAT_PATH):
        print("FALLO: falta el PAT en " + PAT_PATH +
              " (crealo o expon la herramienta MCP push_files antes de reintentar)")
        sys.exit(2)
    ultimo_error = None
    for i in range(1, INTENTOS_MAX + 1):
        try:
            sha = intento()
            print(f"PUSH COMPLETO en el intento {i}: 1 commit en {BRANCH} de {REPO}")
            print("COMMIT_SHA=" + sha)
            return
        except urllib.error.HTTPError as e:
            cuerpo = e.read().decode(errors="replace")[:300]
            ultimo_error = f"HTTP {e.code}: {cuerpo}"
            transitorio = e.code in (409, 422, 500, 502, 503, 504)
            print(f"  intento {i} fallo: HTTP {e.code}"
                  + (" (conflicto de fast-forward o transitorio)" if transitorio else ""))
            if not transitorio or i == INTENTOS_MAX:
                break
            time.sleep(2 * i)
        except Exception as e:  # errores de red u otros transitorios
            ultimo_error = f"{type(e).__name__}: {e}"
            print(f"  intento {i} fallo: {ultimo_error}")
            if i == INTENTOS_MAX:
                break
            time.sleep(2 * i)
    print("PUSH FALLIDO tras " + str(INTENTOS_MAX) + " intentos. Último error: "
          + str(ultimo_error))
    sys.exit(1)


if __name__ == "__main__":
    main()
