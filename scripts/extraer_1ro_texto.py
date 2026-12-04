#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extrae contenido textual compacto de 1.º (temas 01-03): separata completa,
cuestionario completo y práctica A detallada; prácticas B/C solo enunciados OM."""
import os
import re

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/1RO_SECUNDARIA"
TEMAS = {
    "01": "01_INTRODUCCION_A_LA_ECONOMIA",
    "02": "02_NECESIDADES_HUMANAS_Y_DESEOS",
    "03": "03_BIENES_Y_SERVICIOS",
}
SALIDA = "/home/z/my-project/scripts/dumps"
os.makedirs(SALIDA, exist_ok=True)
TAG = re.compile(r"<[^>]+>")


def texto(x):
    return re.sub(r"\s+", " ", TAG.sub("", x).replace("&nbsp;", " ")
                  .replace("&amp;", "&").replace("&laquo;", "«").replace("&raquo;", "»")).strip()


def limpiar(x):
    x = re.sub(r"<!--.*?-->", "", x, flags=re.S)
    x = re.sub(r"<style.*?</style>", "", x, flags=re.S)
    x = re.sub(r"<svg[^>]*aria-label=\"([^\"]*)\".*?</svg>", r"[SVG \1]", x, flags=re.S)
    x = re.sub(r"<svg.*?</svg>", "[SVG]", x, flags=re.S)
    return x


def dump_separata(html, out):
    for f in re.findall(r"<figure.*?</figure>", html, re.S):
        cap = re.search(r"<figcaption>(.*?)</figcaption>", f, re.S)
        out.append(f"[FIGURA caption: {texto(cap.group(1)) if cap else '?'}]")
    html = re.sub(r"<figure.*?</figure>", "", html, flags=re.S)
    html = limpiar(html)
    cuerpo = html.split('<div class="pagina">')[-1]
    patron = re.compile(r"<h3>(.*?)</h3>|<h4>(.*?)</h4>|<p[^>]*>(.*?)</p>|<li[^>]*>(.*?)</li>|<tr>(.*?)</tr>", re.S)
    for m in patron.finditer(cuerpo):
        if m.group(1) is not None:
            out.append("\n## " + texto(m.group(1)))
        elif m.group(2) is not None:
            out.append("\n### " + texto(m.group(2)))
        elif m.group(5) is not None:
            celdas = [texto(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", m.group(5), re.S)]
            if celdas:
                out.append("   | " + " | ".join(celdas))
        else:
            t = texto(m.group(3) or m.group(4) or "")
            if t:
                out.append(t)


def dump_cuestionario(html, out):
    html = limpiar(html)
    doc = html.split('id="docente"')[0]
    for m in re.finditer(r"<h3>(.*?)</h3>", doc):
        out.append("\n## " + texto(m.group(1)))
    for q in re.finditer(r'<p><strong>(\d+)\.</strong>(.*?)</p>', doc, re.S):
        t = texto(q.group(2))
        if t:
            out.append(f"Q{q.group(1)}: {t}")
    for li in re.findall(r"<li>(.*?)</li>", doc, re.S):
        t = texto(li)
        if re.match(r"^[A-D]\)", t):
            out.append(f"   {t}")
    for tr in re.findall(r"<tr><td>(\d+)</td><td>(.*?)</td>", doc, re.S):
        out.append(f"F{tr[0]}: {texto(tr[1])}")
    frag = html.split('id="docente"')[-1]
    out.append("\n-- SOL-CUEST:")
    msc = re.search(r'id="sol-cuest".*?</table>', frag, re.S)
    if msc:
        for tr in re.findall(r"<tr><td>([^<]*)</td><td>([^<]*)</td><td>(.*?)</td></tr>", msc.group(0), re.S):
            out.append(f"{tr[0]}={tr[1]} :: {texto(tr[2])[:70]}")


def dump_practica(ruta, out, detallado=True):
    html = limpiar(open(ruta, encoding="utf-8").read())
    est = html.split('id="docente"')[0]
    sec = re.search(r'<section class="parte" id="parte\d">(.*?)</section>', est, re.S)
    if sec:
        frag = sec.group(1)
        for q in re.finditer(r'<div class="item-predicate"></div>|<div class="item-pregunta">\s*<p><strong>(\d+)\.</strong>(.*?)</div>', frag, re.S):
            num, cuerpo = q.group(1), q.group(2)
            partes = re.split(r'<ul class="alternativas">', cuerpo)
            out.append(f"Q{num}: {texto(partes[0])}")
            if detallado and len(partes) > 1:
                for li in re.findall(r"<li>(.*?)</li>", partes[1], re.S):
                    out.append(f"   {texto(li)}")
    doc = html.split('id="docente"')[-1]
    if detallado:
        msol = re.search(r'id="sol-[ABC]".*?</table>', doc, re.S)
        if msol:
            out.append("-- SOL:")
            for tr in re.findall(r"<tr><td>([^<]*)</td><td>([^<]*)</td><td>(.*?)</td></tr>", msol.group(0), re.S):
                out.append(f"{tr[0]}={tr[1]} :: {texto(tr[2])[:60]}")


for num, carpeta in TEMAS.items():
    d = os.path.join(BASE, carpeta)
    out = [f"===== TEMA {num} SEPARATA ====="]
    dump_separata(open(os.path.join(d, "separata.html"), encoding="utf-8").read(), out)
    out.append(f"\n===== TEMA {num} CUESTIONARIO =====")
    dump_cuestionario(open(os.path.join(d, "cuestionario.html"), encoding="utf-8").read(), out)
    out.append(f"\n===== TEMA {num} PRACTICA A =====")
    dump_practica(os.path.join(d, "practica_A.html"), out, detallado=True)
    out.append(f"\n===== TEMA {num} PRACTICA B/C (solo enunciados OM) =====")
    for letra in "BC":
        dump_practica(os.path.join(d, f"practica_{letra}.html"), out, detallado=False)
    destino = os.path.join(SALIDA, f"compacto_1ro_{num}.txt")
    contenido = "\n".join(line for line in out if line.strip()) + "\n"
    open(destino, "w", encoding="utf-8").write(contenido)
    print(destino, len(contenido), "caracteres,", contenido.count(chr(10)), "líneas")
