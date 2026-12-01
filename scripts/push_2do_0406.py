#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica los temas 04-06 de 2.º de secundaria, la documentación actualizada
y los scripts de generación en GitHub (omaratarama/economy, rama main).
Usa la Git Data API con el PAT guardado en .secrets/github_pat.txt (nunca se
imprime). Los commits se firman con el correo noreply del docente. No se sube
ningún archivo con datos sensibles."""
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

T = "2DO_SECUNDARIA"
SEIS = ("separata.html", "cuestionario.html", "practica_A.html",
        "practica_B.html", "practica_C.html", "apuntes_pizarra.html")

GRUPOS = [
    (f"Tema 04 de 2.º de secundaria — Costos, ingresos y beneficios empresariales: seis archivos elaborados y verificados", [
        f"{T}/04_COSTOS_INGRESOS_Y_BENEFICIOS_EMPRESARIALES/{f}" for f in SEIS]),
    (f"Tema 05 de 2.º de secundaria — Mercado y sus elementos: seis archivos elaborados y verificados", [
        f"{T}/05_MERCADO_Y_SUS_ELEMENTOS/{f}" for f in SEIS]),
    (f"Tema 06 de 2.º de secundaria — Demanda: seis archivos elaborados y verificados", [
        f"{T}/06_DEMANDA/{f}" for f in SEIS]),
    ("Documentación actualizada: temario 2.º (temas 01-06 verificados), registro de avances (19 de 65 temas) y README", [
        f"{T}/TEMARIO.md",
        "docs/registro_de_avances.md",
        "README.md",
    ]),
    ("Scripts del proyecto: módulo compartido de 2.º (ed_2do_tpl), generadores de los temas 01-13 de 1.º y 01-06 de 2.º, verificadores y publicadores (sin datos sensibles)", [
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
