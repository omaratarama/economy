#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica la documentación actualizada y los scripts de generación de los
temas 08-10 de 2.º de secundaria en GitHub (omaratarama/economy, rama main).
Usa la Git Data API con el PAT guardado en .secrets/github_pat.txt (nunca se
imprime). Los commits se firman con el correo noreply del docente. No se sube
ningún archivo con datos sensibles (.secrets/ y .env quedan fuera por diseño)."""
import json
import urllib.request
import datetime
import os

REPO = "omaratarama/economy"
BRANCH = "main"
BASE_LOCAL = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"
PROJECT_ROOT = "/home/z/my-project"
PAT_PATH = "/home/z/my-project/.secrets/github_pat.txt"
AUTHOR_NAME = "omaratarama"
AUTHOR_EMAIL = "363229610+omaratarama@users.noreply.github.com"
FECHA = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

GRUPOS = [
    ("Documentación actualizada: temario 2.º (temas 08-10 verificados; 07 pendiente por indicación del propietario), registro de avances (22 de 65 temas) y README", [
        "2DO_SECUNDARIA/TEMARIO.md",
        "docs/registro_de_avances.md",
        "README.md",
    ]),
    ("Scripts del proyecto: generadores de los temas 08, 09 y 10 de 2.º, auditoría del grado (auditar_2do) y publicadores por tema (sin datos sensibles)", [
        f"scripts/{f}" for f in sorted(os.listdir(os.path.join(PROJECT_ROOT, "scripts")))
        if f.endswith(".py")],
    ),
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


def ruta_local(ruta):
    if ruta.startswith("scripts/"):
        return os.path.join(PROJECT_ROOT, ruta)
    return os.path.join(BASE_LOCAL, ruta)


def push_grupo(mensaje, archivos):
    ref = api("GET", "git/ref/heads/" + BRANCH)
    head = ref["object"]["sha"]
    tree_items = []
    for ruta in archivos:
        contenido = open(ruta_local(ruta), encoding="utf-8").read()
        blob = api("POST", "git/blobs", {"content": contenido, "encoding": "utf-8"})
        tree_items.append({"path": ruta, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        print(f"  blob ok: {ruta}")
    tree = api("POST", "git/trees", {"base_tree": head, "tree": tree_items})
    commit = api("POST", "git/commits", {
        "message": mensaje,
        "tree": tree["sha"],
        "parents": [head],
        "author": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL, "date": FECHA},
        "committer": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL, "date": FECHA},
    })
    resultado = api_patch_ref(commit["sha"])
    print(f"  commit creado: {commit['sha'][:12]} -> {BRANCH} actualizado ({resultado['object']['sha'][:12]})")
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
    total = 0
    for mensaje, archivos in GRUPOS:
        print("== " + mensaje[:80])
        push_grupo(mensaje, archivos)
        total += 1
    print(f"PUSH COMPLETO: {total} commits en {BRANCH} de {REPO}")


if __name__ == "__main__":
    main()
