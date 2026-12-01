#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica los temas 11-13 y la documentación en GitHub (omaratarama/economy, rama main).
Usa la Git Data API con el PAT guardado en .secrets/github_pat.txt (nunca se imprime).
Los commits se firman con el correo noreply del docente para asociarlos a su cuenta.
No se suben .secrets ni archivos temporales: solo contenido del proyecto.
"""
import json
import urllib.request
import datetime
import os

REPO = "omaratarama/economy"
BRANCH = "main"
BASE_LOCAL = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"
PAT_PATH = "/home/z/my-project/.secrets/github_pat.txt"
AUTHOR_NAME = "omaratarama"
AUTHOR_EMAIL = "363229610+omaratarama@users.noreply.github.com"
FECHA = "2026-12-01T12:00:00Z"

GRUPOS = [
    ("Tema 11 — Presupuesto y ahorro (1.º de secundaria): seis archivos elaborados y verificados", [
        ("1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/separata.html", "1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/separata.html"),
        ("1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/cuestionario.html", "1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/cuestionario.html"),
        ("1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/practica_A.html", "1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/practica_A.html"),
        ("1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/practica_B.html", "1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/practica_B.html"),
        ("1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/practica_C.html", "1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/practica_C.html"),
        ("1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/apuntes_pizarra.html", "1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/apuntes_pizarra.html"),
    ]),
    ("Tema 12 — Consumo responsable (1.º de secundaria): seis archivos elaborados y verificados", [
        ("1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/separata.html", "1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/separata.html"),
        ("1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/cuestionario.html", "1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/cuestionario.html"),
        ("1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/practica_A.html", "1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/practica_A.html"),
        ("1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/practica_B.html", "1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/practica_B.html"),
        ("1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/practica_C.html", "1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/practica_C.html"),
        ("1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/apuntes_pizarra.html", "1RO_SECUNDARIA/12_CONSUMO_RESPONSABLE/apuntes_pizarra.html"),
    ]),
    ("Tema 13 — Economía de mi localidad y del Perú (1.º de secundaria): seis archivos elaborados y verificados", [
        ("1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/separata.html", "1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/separata.html"),
        ("1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/cuestionario.html", "1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/cuestionario.html"),
        ("1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/practica_A.html", "1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/practica_A.html"),
        ("1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/practica_B.html", "1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/practica_B.html"),
        ("1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/practica_C.html", "1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/practica_C.html"),
        ("1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/apuntes_pizarra.html", "1RO_SECUNDARIA/13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU/apuntes_pizarra.html"),
    ]),
    ("Documentación y auditoría del grado 1.º completo (13 temas verificados)", [
        ("1RO_SECUNDARIA/TEMARIO.md", "1RO_SECUNDARIA/TEMARIO.md"),
        ("docs/registro_de_avances.md", "docs/registro_de_avances.md"),
        ("README.md", "README.md"),
        ("scripts/auditar_1ro.py", "scripts/auditar_1ro.py"),
    ]),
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


def push_grupo(mensaje, archivos):
    ref = api("GET", "git/ref/heads/" + BRANCH)
    head = ref["object"]["sha"]
    tree_items = []
    for ruta_repo, ruta_local in archivos:
        contenido = open(os.path.join(BASE_LOCAL, ruta_local), encoding="utf-8").read()
        blob = api("POST", "git/blobs", {"content": contenido, "encoding": "utf-8"})
        tree_items.append({"path": ruta_repo, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        print(f"  blob ok: {ruta_repo}")
    tree = api("POST", "git/trees", {"base_tree": head, "tree": tree_items})
    commit = api("POST", "git/commits", {
        "message": mensaje,
        "tree": tree["sha"],
        "parents": [head],
        "author": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL, "date": FECHA},
        "committer": {"name": AUTHOR_NAME, "email": AUTHOR_EMAIL, "date": FECHA},
    })
    resultado = api_patch_ref(commit["sha"])
    print(f"  commit creado: {commit['sha'][:12]} -> main actualizado ({resultado['object']['sha'][:12]})")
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
    for mensaje, archivos in GRUPOS:
        print("== " + mensaje[:60])
        push_grupo(mensaje, archivos)
    print("PUSH COMPLETO: 4 commits en main de " + REPO)


if __name__ == "__main__":
    main()
