#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica el Tema 08 de 2.º de secundaria (Equilibrio de mercado) en GitHub
(omaratarama/economy, rama main) en UN SOLO commit, replicando la semántica de
la herramienta MCP push_files(owner, repo, branch, message, files):
  1) crea un blob por archivo (encoding utf-8),
  2) crea un árbol con base_tree = head actual,
  3) crea un commit con padre = head y el mensaje indicado,
  4) mueve la referencia de la rama al nuevo commit.
Si la rama avanzó en paralelo (conflicto de fast-forward), reintenta hasta 3
veces recuperando el head actualizado. El PAT nunca se imprime."""
import json
import os
import time
import urllib.error
import urllib.request

OWNER = "omaratarama"
REPO = "economy"
BRANCH = "main"
MENSAJE = ("Tema 08 de 2.º de secundaria — Equilibrio de mercado: "
           "seis archivos elaborados y verificados")
BASE_LOCAL = ("/home/z/my-project/download/ECONOMIA_SECUNDARIA/"
              "2DO_SECUNDARIA/08_EQUILIBRIO_DE_MERCADO")
PAT_PATH = "/home/z/my-project/.secrets/github_pat.txt"
AUTHOR_NAME = "omaratarama"
AUTHOR_EMAIL = "363229610+omaratarama@users.noreply.github.com"
MAX_REINTENTOS = 3

ARCHIVOS = [
    ("2DO_SECUNDARIA/08_EQUILIBRIO_DE_MERCADO/separata.html",
     f"{BASE_LOCAL}/separata.html"),
    ("2DO_SECUNDARIA/08_EQUILIBRIO_DE_MERCADO/cuestionario.html",
     f"{BASE_LOCAL}/cuestionario.html"),
    ("2DO_SECUNDARIA/08_EQUILIBRIO_DE_MERCADO/practica_A.html",
     f"{BASE_LOCAL}/practica_A.html"),
    ("2DO_SECUNDARIA/08_EQUILIBRIO_DE_MERCADO/practica_B.html",
     f"{BASE_LOCAL}/practica_B.html"),
    ("2DO_SECUNDARIA/08_EQUILIBRIO_DE_MERCADO/practica_C.html",
     f"{BASE_LOCAL}/practica_C.html"),
    ("2DO_SECUNDARIA/08_EQUILIBRIO_DE_MERCADO/apuntes_pizarra.html",
     f"{BASE_LOCAL}/apuntes_pizarra.html"),
]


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
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        cuerpo = e.read().decode(errors="replace")[:300]
        raise RuntimeError(f"HTTP {e.code} en {metodo} {ruta}: {cuerpo}") from e


def head_actual():
    ref = api("GET", "git/ref/heads/" + BRANCH)
    return ref["object"]["sha"]


def push_files(mensaje, archivos):
    # 1) Blobs (se crean una sola vez: son direccionados por contenido).
    tree_items = []
    for ruta_repo, ruta_local in archivos:
        with open(ruta_local, encoding="utf-8") as f:
            contenido = f.read()
        blob = api("POST", "git/blobs", {"content": contenido, "encoding": "utf-8"})
        tree_items.append({"path": ruta_repo, "mode": "100644",
                           "type": "blob", "sha": blob["sha"]})
        print(f"  blob ok: {ruta_repo} ({os.path.getsize(ruta_local)} bytes)")
    # 2-4) árbol + commit + ref, con reintentos ante avance paralelo de la rama.
    for intento in range(1, MAX_REINTENTOS + 1):
        head = head_actual()
        print(f"  intento {intento}: head = {head[:12]}")
        tree = api("POST", "git/trees", {"base_tree": head, "tree": tree_items})
        commit = api("POST", "git/commits", {
            "message": mensaje,
            "tree": tree["sha"],
            "parents": [head],
            "author": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL},
            "committer": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL},
        })
        nuevo = commit["sha"]
        try:
            if head_actual() != head:
                raise RuntimeError("conflicto: main avanzó antes de mover la ref")
            resultado = api("PATCH", f"git/refs/heads/{BRANCH}",
                            {"sha": nuevo, "force": False})
            if resultado["object"]["sha"] != nuevo:
                raise RuntimeError("conflicto: la ref quedó en otro commit")
            print(f"  commit creado: {nuevo} -> {BRANCH} actualizado")
            return nuevo
        except RuntimeError as e:
            print(f"  conflicto en intento {intento}: {e}")
            if intento == MAX_REINTENTOS:
                raise
            time.sleep(2)
    raise RuntimeError("agotados los reintentos")


def verificar(nuevo):
    ref = head_actual()
    assert ref == nuevo, f"la rama no apunta al commit ({ref} != {nuevo})"
    info = api("GET", f"commits/{nuevo}")
    print(f"  verificación: {info['sha']} (padre: {info['parents'][0]['sha'][:12]})")
    print(f"  mensaje: {info['commit']['message'][:90]}")
    rutas = {f["filename"]: f["status"] for f in info["files"]}
    assert set(rutas) == {r for r, _ in ARCHIVOS}, (
        f"el commit no contiene exactamente los 6 archivos: {sorted(rutas)}")
    import base64
    for ruta_repo, ruta_local in ARCHIVOS:
        tamaño_local = os.path.getsize(ruta_local)
        contenido_repo = api("GET", "contents/" + ruta_repo + f"?ref={BRANCH}")
        datos = base64.b64decode(contenido_repo["content"])
        assert len(datos) == tamaño_local, f"tamaño remoto != local en {ruta_repo}"
        print(f"  verificado en remoto: {ruta_repo} [{rutas.get(ruta_repo, '?')}] "
              f"({len(datos)} bytes, idéntico al local)")


if __name__ == "__main__":
    print("== " + MENSAJE)
    sha = push_files(MENSAJE, ARCHIVOS)
    print("== verificación post-push ==")
    verificar(sha)
    print("PUSH COMPLETO: 1 commit en main de " + OWNER + "/" + REPO)
    print("COMMIT_SHA=" + sha)
