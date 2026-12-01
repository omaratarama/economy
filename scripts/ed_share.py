#!/usr/bin/env python3
"""Elementos comunes para generar los seis archivos de un tema de 1.º de secundaria.
El CSS se extrae literalmente del tema 10 (verificado) para garantizar identidad
de formato con todos los temas del grado. Uso:
    from ed_share import doc_html, escribir, OM, VF_FILA
Estructura y textos de portada/pie replican el modelo del tema 10.
"""
import os
import re

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/1RO_SECUNDARIA"
BASE_SALIDA = None        # si es None, se usa BASE; los grados 2.º-5.º lo fijan
GRADO = "1.º de secundaria"
GRADO_CORTO = "1.º"

DOC_SEP = "separata teórica"
DOC_CUE = "cuestionario de estudio, con solucionario del docente"
DOC_PRA = {"A": "práctica calificada A (20 puntos), con solucionario",
           "B": "práctica calificada B (20 puntos), con solucionario",
           "C": "práctica calificada C (20 puntos), con solucionario"}
DOC_APU = "apuntes de pizarra"

SUB_SEP = "Separata teórica del tema"
SUB_CUE = "Cuestionario de estudio del tema"
SUB_PRA = {"A": "Práctica calificada A (20 puntos)",
           "B": "Práctica calificada B (20 puntos)",
           "C": "Práctica calificada C (20 puntos)"}
SUB_APU = "Apuntes de pizarra — material de apoyo docente"


def _leer_css():
    p = os.path.join(BASE, "10_INGRESOS_Y_GASTOS", "separata.html")
    h = open(p, encoding="utf-8").read()
    i = h.index("<style>")
    j = h.index("</style>") + len("</style>")
    return h[i:j]


CSS = _leer_css()

FILA_PORTADA = ('      <tr><td class="etiqueta">Grado y sección</td>'
                '<td>{grado} — Sección: ______________</td></tr>\n'
                '      <tr><td class="etiqueta">Tema</td>'
                '<td><strong>Tema {num}: {nombre}</strong></td></tr>\n'
                '      <tr><td class="etiqueta">Docente</td>'
                '<td>______________________________</td></tr>\n'
                '      <tr><td class="etiqueta">Duración estimada</td>'
                '<td>______________________________ (a criterio del docente)</td></tr>\n'
                '      <tr><td class="etiqueta">Fecha</td>'
                '<td>______________________________</td></tr>\n')


def comentario(num, nombre, doc):
    return (
        "<!--\n"
        "  ================================================================================\n"
        f"  TEMA {num} — {nombre} ({GRADO})\n"
        "  Proyecto: ECONOMÍA — SECUNDARIA PREUNIVERSITARIA\n"
        f"  Documento: {doc}\n"
        "  El material del tema se divide en seis archivos: separata.html, cuestionario.html,\n"
        "  practica_A.html, practica_B.html, practica_C.html y apuntes_pizarra.html\n"
        "  (modificación de estructura autorizada por el propietario el 2026-12-01).\n"
        "  Elaborado conforme al README maestro, docs/estandares_html.md y\n"
        "  docs/estandares_de_evaluacion.md.\n"
        "  ================================================================================\n"
        "-->"
    )


def _portada(num, nombre, sub, dirigido=False):
    filas = FILA_PORTADA.format(num=num, nombre=nombre, grado=GRADO)
    if dirigido:
        filas += ('      <tr><td class="etiqueta">Dirigido a</td>'
                  '<td>Docente del curso — material de apoyo para la clase</td></tr>\n')
    return (
        '<header class="encabezado-curso">\n'
        '    <div class="titulo-curso">\n'
        '      <h1>CURSO DE ECONOMÍA</h1>\n'
        f'      <p style="margin:2px 0 0;font-size:.9em;">Educación secundaria con orientación preuniversitaria — {sub}</p>\n'
        '    </div>\n'
        '    <table>\n'
        f'{filas}'
        '    </table>\n'
        '  </header>\n'
    )


def _pie(num, nombre, doc):
    return (
        '<footer class="pie">\n'
        f'    <p>Proyecto: Economía — Secundaria preuniversitaria. Tema {num} de {GRADO}: {nombre}. Documento: {doc}.</p>\n'
        '    <p>Elaborado conforme al README maestro, a docs/estandares_html.md y a docs/estandares_de_evaluacion.md. Documento educativo de uso interno de la institución.</p>\n'
        '  </footer>\n'
    )


def doc_html(num, nombre, doc, sub, body, dirigido=False):
    return (
        '<!DOCTYPE html>\n'
        '<html lang="es">\n'
        '<head>\n'
        '<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        f'<title>Economía — {GRADO} — Tema {num}: {nombre} — {doc}</title>\n'
        f'{comentario(num, nombre, doc)}\n'
        '\n\n'
        f'{CSS}\n'
        '</head>\n'
        '<body>\n'
        '<div class="pagina">\n'
        f'{_portada(num, nombre, sub, dirigido)}'
        f'{body}\n'
        f'{_pie(num, nombre, doc)}'
        '</div>\n'
        '</body>\n'
        '</html>\n'
    )


def escribir(carpeta, archivos):
    """archivos: dict nombre->contenido. Escribe y devuelve resumen."""
    ruta = os.path.join(BASE_SALIDA or BASE, carpeta)
    os.makedirs(ruta, exist_ok=True)
    resumen = {}
    for nombre, html in archivos.items():
        p = os.path.join(ruta, nombre)
        open(p, "w", encoding="utf-8").write(html)
        resumen[nombre] = len(html)
    return resumen


# ---------- fragmentos reutilizables ----------

def OM(num, enunciado, alts, puntaje=None):
    """Pregunta de opción múltiple con lista <ul class="alternativas"> (4 alternativas)."""
    enc = f'<p><strong>{num}.</strong> '
    if puntaje:
        enc += f'<span class="puntaje">({puntaje} pts.)</span> '
    enc += f'{enunciado}</p>'
    lis = "\n".join(f'        <li>{letra}) {texto}</li>'
                    for letra, texto in zip("ABCD", alts))
    return (f'    <div class="item-pregunta">\n      {enc}\n'
            f'      <ul class="alternativas">\n{lis}\n      </ul>\n    </div>\n')


def AP(num, enunciado, puntaje, extra=""):
    """Pregunta abierta (V/F con justificación, completar, razonamiento...)."""
    return (f'    <div class="item-pregunta">\n      <p><strong>{num}.</strong> '
            f'<span class="puntaje">({puntaje} pts.)</span> {enunciado}</p>'
            f'{extra}    </div>\n')


def LINEA():
    return '<span class="linea-respuesta">&nbsp;</span>'


def comprobar_prohibidos(html, etiqueta):
    for mal in ("TODO", "XXX", "【", "undefined", "NaN", "por crear",
                "aviso de plantilla", "«NN»", "«Nombre del tema»", "«Título»", "«Enunciado"):
        if mal in html:
            raise SystemExit(f"{etiqueta}: marcador prohibido {mal!r}")
    if "<script" in html.lower() or "<link" in html.lower():
        raise SystemExit(f"{etiqueta}: etiqueta prohibida")


def dist_letras(claves):
    d = {L: 0 for L in "ABCD"}
    for k in claves:
        d[k] += 1
    return d
