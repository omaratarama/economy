#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica en GitHub (omaratarama/economy, rama main) la revisión al FORMATO
REDUCIDO de los temas 01-03 de 1.º de secundaria (2026-12-04): los 15 archivos
HTML del material del estudiante (apuntes de pizarra no cambian), temario del
grado, registro de avances, README, estándares de evaluación y HTML, plantillas
regeneradas y los scripts del nuevo formato, en UN SOLO commit vía Git Data API
(blobs -> tree -> commit -> PATCH ref).

Replica la operación de los scripts push_* anteriores. Nunca incluye datos
sensibles: .secrets/ y .env quedan fuera por diseño (verificación previa). El
PAT se lee de /home/z/my-project/.secrets/github_pat.txt y no se imprime.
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

MENSAJE = ("Revisión al formato reducido de los temas 01, 02 y 03 de 1.º de "
           "secundaria: separatas condensadas a nueve apartados, cuestionarios "
           "de 22 preguntas (marcar, V o F, completar) y prácticas de 20 "
           "preguntas de 1 punto sin juicio crítico, por instrucción del "
           "propietario (2026-12-04); verificar_tema_v2.py actualizado y "
           "aprobado para los tres temas; plantillas de separata, cuestionario "
           "y práctica regeneradas; README, estándares de evaluación y HTML, "
           "registro de avances y temario del grado actualizados; módulo "
           "ed_1ro_tpl.py y generadores revisar_1ro01-03")

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"
ROOT = "/home/z/my-project"
PREFIJO = "download/ECONOMIA_SECUNDARIA/"

CARPETAS = {
    "01_INTRODUCCION_A_LA_ECONOMIA",
    "02_NECESIDADES_HUMANAS_Y_DESEOS",
    "03_BIENES_Y_SERVICIOS",
}
CINCO = ["separata.html", "cuestionario.html", "practica_A.html",
         "practica_B.html", "practica_C.html"]  # apuntes_pizarra.html sin cambios

DOCS = [
    ("1RO_SECUNDARIA/TEMARIO.md", "1RO_SECUNDARIA/TEMARIO.md"),
    ("README.md", "README.md"),
    ("docs/estandares_de_evaluacion.md", "docs/estandares_de_evaluacion.md"),
    ("docs/estandares_html.md", "docs/estandares_html.md"),
    ("docs/registro_de_avances.md", "docs/registro_de_avances.md"),
    ("docs/plantillas/plantilla_separata.html", "docs/plantillas/plantilla_separata.html"),
    ("docs/plantillas/plantilla_cuestionario.html", "docs/plantillas/plantilla_cuestionario.html"),
    ("docs/plantillas/plantilla_practica.html", "docs/plantillas/plantilla_practica.html"),
]

SCRIPTS = [
    "verificar_tema_v2.py", "ed_1ro_tpl.py",
    "revisar_1ro01.py", "revisar_1ro02.py", "revisar_1ro03.py",
    "extraer_1ro_texto.py", "regenerar_plantillas_1ro.py",
    "actualizar_docs_1ro_123.py",
]

ARCHIVOS = []
for carpeta in sorted(CARPETAS):
    for nombre in CINCO:
        local = f"{BASE}/1RO_SECUNDARIA/{carpeta}/{nombre}"
        repo_ruta = f"1RO_SECUNDARIA/{carpeta}/{nombre}"
        ARCHIVOS.append((local, repo_ruta))
for local_rel, repo_rel in DOCS:
    ARCHIVOS.append((BASE + "/" + local_rel, repo_rel))
for n in SCRIPTS:
    ARCHIVOS.append((ROOT + "/scripts/" + n, "scripts/" + n))

MAX_REINTENTOS = 3
ESPERA_SEG = 5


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
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)


def verificar_sin_secretos():
    for local, repo_ruta in ARCHIVOS:
        bajo = repo_ruta.lower()
        assert "secret" not in bajo and ".env" not in bajo and "pat" not in bajo, \
            "ruta prohibida: " + repo_ruta
        assert local.startswith((BASE, ROOT + "/scripts/")), "ruta local inesperada: " + local
        assert "apuntes_pizarra" not in repo_ruta, "los apuntes no cambian en esta revisión"


def push_files_equivalente():
    ref = api("GET", "git/ref/heads/" + BRANCH)
    head = ref["object"]["sha"]
    files = []
    for local, repo_ruta in ARCHIVOS:
        with open(local, encoding="utf-8") as f:
            contenido = f.read()
        blob = api("POST", "git/blobs", {"content": contenido, "encoding": "utf-8"})
        files.append({"path": repo_ruta, "mode": "100644",
                      "type": "blob", "sha": blob["sha"]})
        print(f"  blob ok: {repo_ruta} ({len(contenido)} bytes)", flush=True)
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
    verificar_sin_secretos()
    print(f"Archivos a publicar: {len(ARCHIVOS)} (sin .secrets/ ni .env; apuntes sin cambios)", flush=True)
    ultimo_error = None
    for intento in range(1, MAX_REINTENTOS + 2):
        try:
            print(f"Intento {intento} de {MAX_REINTENTOS + 1}...", flush=True)
            sha = push_files_equivalente()
            print(f"PUSH_OK commit={sha} rama={BRANCH} repo={OWNER}/{REPO}")
            return 0
        except urllib.error.HTTPError as e:
            cuerpo = e.read().decode(errors="replace")[:400]
            print(f"  HTTP {e.code}: {cuerpo}", flush=True)
            ultimo_error = f"HTTP {e.code}: {cuerpo}"
        except Exception as e:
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
