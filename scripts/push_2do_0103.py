#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica los temas 01-03 de 2.º de secundaria y la documentación en GitHub
(omaratarama/economy, rama main). Usa la Git Data API con el PAT guardado en
.secrets/github_pat.txt (nunca se imprime). Los commits se firman con el correo
noreply del docente. No se suben .secrets ni archivos temporales."""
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
FECHA = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

T = "2DO_SECUNDARIA"
GRUPOS = [
    (f"Tema 01 de 2.º de secundaria — Evolución histórica del intercambio y las actividades económicas: seis archivos elaborados y verificados", [
        f"{T}/01_EVOLUCION_HISTORICA_DEL_INTERCAMBIO_Y_LAS_ACTIVIDADES_ECONOMICAS/{f}"
        for f in ("separata.html", "cuestionario.html", "practica_A.html",
                  "practica_B.html", "practica_C.html", "apuntes_pizarra.html")
    ]),
    (f"Tema 02 de 2.º de secundaria — Producción y factores productivos: seis archivos elaborados y verificados", [
        f"{T}/02_PRODUCCION_Y_FACTORES_PRODUCTIVOS/{f}"
        for f in ("separata.html", "cuestionario.html", "practica_A.html",
                  "practica_B.html", "practica_C.html", "apuntes_pizarra.html")
    ]),
    (f"Tema 03 de 2.º de secundaria — Empresa y empresario: seis archivos elaborados y verificados", [
        f"{T}/03_EMPRESA_Y_EMPRESARIO/{f}"
        for f in ("separata.html", "cuestionario.html", "practica_A.html",
                  "practica_B.html", "practica_C.html", "apuntes_pizarra.html")
    ]),
    ("Corrección de errata en la separata del tema 11 de 1.º de secundaria («reserva»)", [
        "1RO_SECUNDARIA/11_PRESUPUESTO_Y_AHORRO/separata.html",
    ]),
    ("Documentación actualizada: temario 2.º, registro de avances (16 de 65 temas) y README", [
        f"{T}/TEMARIO.md",
        "docs/registro_de_avances.md",
        "README.md",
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
    for ruta in archivos:
        contenido = open(os.path.join(BASE_LOCAL, ruta), encoding="utf-8").read()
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
        print("== " + mensaje[:70])
        push_grupo(mensaje, archivos)
        total += 1
    print(f"PUSH COMPLETO: {total} commits en {BRANCH} de {REPO}")


if __name__ == "__main__":
    main()