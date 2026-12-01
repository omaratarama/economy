#!/usr/bin/env python3
"""Verificación integral de un tema en la estructura de seis archivos (v2).
Uso: python3 verificar_tema_v2.py ruta_de_la_carpeta_del_tema
Comprueba, para separata.html, cuestionario.html, practica_A/B/C.html y
apuntes_pizarra.html: estructura, bloques del cuestionario, listas OM de 4
alternativas A-D, balance de claves contra el registro, suma exacta de la
ponderación (20 puntos), solucionarios completos, ausencia de recursos externos
y de marcadores de plantilla, y balance básico de etiquetas HTML.
"""
import os
import re
import sys
from html.parser import HTMLParser

def fail(msgs, m): msgs.append(m)

SKIP = ("meta", "br", "img", "hr", "input", "polygon", "line", "path", "rect",
        "circle", "text", "use", "marker", "tspan")

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.errors = []
    def handle_starttag(self, t, a):
        if t in SKIP: return
        self.stack.append(t)
    def handle_startendtag(self, t, a):
        pass
    def handle_endtag(self, t):
        if t in SKIP: return
        if self.stack and self.stack[-1] == t:
            self.stack.pop()
        elif t in self.stack:
            while self.stack and self.stack[-1] != t:
                self.errors.append("sin cerrar: " + self.stack.pop())
            if self.stack: self.stack.pop()
        else:
            self.errors.append("cierre sin apertura: " + t)

PROHIBIDOS = ["TODO", "XXX", "【", "undefined", "NaN", "por crear", "aviso de plantilla",
              "«NN»", "«Nombre del tema»", "«Título»", "«Enunciado"]

def checks_tecnicos(path, html, msgs):
    nombre = os.path.basename(path)
    if 'lang="es"' not in html: fail(msgs, f"{nombre}: falta lang=es")
    if 'charset="UTF-8"' not in html: fail(msgs, f"{nombre}: falta charset UTF-8")
    if re.search(r"<script", html, re.I): fail(msgs, f"{nombre}: contiene <script>")
    if re.search(r"<link", html, re.I): fail(msgs, f"{nombre}: contiene <link>")
    for tag in re.findall(r'(?:src|href)\s*=\s*"[^"]*"', html, re.I):
        if "http" in tag.lower() or tag.lower().startswith(('src="/', 'href="/')):
            fail(msgs, f"{nombre}: recurso externo o ruta: {tag}")
    for bad in PROHIBIDOS:
        if bad in html: fail(msgs, f"{nombre}: marcador prohibido presente: {bad!r}")
    p = P(); p.feed(html)
    for t in p.stack: p.errors.append("sin cerrar al final: " + t)
    for e in p.errors: fail(msgs, f"{nombre}: HTML: " + e)

def keys_of(fragment, first_re):
    rows = re.findall(r"<tr><td>([^<]*)</td><td>([^<]*)</td>", fragment)
    return [(a, b) for a, b in rows if re.match(first_re, a) and re.match(r"^[A-D]$", b)]

def check_docente(html, nombre, msgs):
    m = re.search(r'<section class="parte zona-docente" id="docente">(.*?)</section>', html, re.S)
    if not m:
        fail(msgs, f"{nombre}: falta zona docente")
        return ""
    frag = m.group(1)
    if "MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE" not in frag:
        fail(msgs, f"{nombre}: falta banner docente")
    return frag

def main(ruta):
    msgs = []
    archivos = ("separata.html", "cuestionario.html", "practica_A.html",
                "practica_B.html", "practica_C.html", "apuntes_pizarra.html")
    contenido = {}
    for a in archivos:
        p = os.path.join(ruta, a)
        if not os.path.isfile(p):
            fail(msgs, "FALTA archivo: " + a); contenido[a] = ""
            continue
        contenido[a] = open(p, encoding="utf-8").read()
        checks_tecnicos(p, contenido[a], msgs)
    if os.path.isfile(os.path.join(ruta, "index.html")):
        fail(msgs, "Existe index.html residual (la estructura nueva no lo usa)")

    # ---------- separata ----------
    s = contenido["separata.html"]
    if s:
        if 'class="item-pregunta"' in s: fail(msgs, "separata: contiene item-pregunta")
        if "zona-docente" in s.replace(".zona-docente", "").replace(".zona-docente ", ""):
            pass  # el CSS menciona zona-docente; se ignora
        if not re.search(r"<figure", s): fail(msgs, "separata: sin figuras/gráficos")
        if not re.search(r"Glosario del tema", s): fail(msgs, "separata: sin glosario")
        if not re.search(r"Bibliografía y fuentes consultadas", s): fail(msgs, "separata: sin bibliografía")
        for cuadro in re.findall(r"<caption>(Cuadro comparativo [^<]+)</caption>", s):
            pass

    # ---------- cuestionario ----------
    c = contenido["cuestionario.html"]
    dist_c = {}
    if c:
        om2 = len(re.findall(r'<ul class="alternativas">', c))
        if om2 != 14: fail(msgs, f"cuestionario: {om2} listas OM (esperado 14)")
        for pat in (r"Bloque A.*?\(14 preguntas\)", r"Bloque B.*?\(8 preguntas\)",
                    r"Bloque C.*?\(6 preguntas\)", r"Bloque D.*?\(6 correspondencias\)",
                    r"Bloque E.*?\(4 preguntas\)", r"Bloque F.*?\(6 preguntas\)"):
            if not re.search(pat, c, re.S): fail(msgs, "cuestionario: bloque ausente: " + pat[:10])
        if re.search(r'class="item-pregunta"', c.split('class="zona-docente"')[0].split('id="docente"')[0]) is None:
            fail(msgs, "cuestionario: sin item-pregunta en el bloque del estudiante")
        frag = check_docente(c, "cuestionario", msgs)
        msc = re.search(r'id="sol-cuest".*?</table>', frag, re.S) if frag else None
        if not msc: fail(msgs, "cuestionario: falta tabla sol-cuest")
        else:
            kc = keys_of(msc.group(0), r"^A-\d+$")
            if len(kc) != 14: fail(msgs, f"cuestionario: sol-cuest OM {len(kc)} filas (esperado 14)")
            dist_c = {L: 0 for L in "ABCD"}
            for _, b in kc: dist_c[b] += 1
            nfilas = len(re.findall(r"<tr><td>([^<]*)</td>", msc.group(0)))
            if nfilas != 39: fail(msgs, f"cuestionario: sol-cuest {nfilas} filas (esperado 39)")
        mclaves = re.search(r'id="claves".*?</table>', c, re.S)
        if not mclaves: fail(msgs, "cuestionario: falta tabla de claves")
        else:
            rows = re.findall(r"<tr><td>([^<]*)</td>((?:<td>[^<]*</td>)+)</tr>", mclaves.group(0))
            if len(rows) != 4: fail(msgs, f"cuestionario: tabla claves {len(rows)} filas (esperado 4)")
            for name, rest in rows:
                vals = re.findall(r"<td>([^<]*)</td>", rest)
                expect = dist_c if "Cuestionario" in name else {"A": 2, "B": 2, "C": 2, "D": 2}
                got = {L: int(vals[i]) for i, L in enumerate("ABCD")}
                if got != expect:
                    fail(msgs, f"cuestionario: claves '{name}' declara {got} (esperado {expect})")

    # ---------- prácticas ----------
    for letra in ("A", "B", "C"):
        p = contenido[f"practica_{letra}.html"]
        if not p: continue
        m = re.search(r'<section class="parte" id="parte%d">(.*?)</section>' % ({"A": 3, "B": 4, "C": 5}[letra]), p, re.S)
        if not m:
            fail(msgs, f"practica_{letra}: falta sección de la práctica"); continue
        sec = m.group(1)
        items = len(re.findall(r'class="item-pregunta"', sec))
        if items != 20: fail(msgs, f"practica_{letra}: {items} item-pregunta (esperado 20)")
        nums = [int(n) for n in re.findall(r"<p><strong>(\d+)\.</strong> <span class=\"puntaje\">", sec)]
        if nums != list(range(1, 21)): fail(msgs, f"practica_{letra}: numeración incorrecta")
        mpond = re.search(r'id="pond-%s".*?</table>' % letra, p, re.S)
        if not mpond: fail(msgs, f"practica_{letra}: falta ponderación")
        else:
            vals = re.findall(r"<tr><td>(\d+)</td><td>([^<]*)</td><td>([\d.]+)</td></tr>", mpond.group(0))
            if len(vals) != 20: fail(msgs, f"practica_{letra}: {len(vals)} filas de ponderación (esperado 20)")
            sm = sum(float(v[2]) for v in vals)
            if abs(sm - 20) > 1e-9: fail(msgs, f"practica_{letra}: suma ponderación = {sm}")
            mtot = re.search(r'<tr class="total"><td colspan="2">Total</td><td>([^<]*)</td></tr>', mpond.group(0))
            if not mtot or abs(float(mtot.group(1)) - 20) > 1e-9:
                fail(msgs, f"practica_{letra}: fila Total incorrecta")
        frag = check_docente(p, f"practica_{letra}", msgs)
        msol = re.search(r'id="sol-%s".*?</table>' % letra, frag, re.S) if frag else None
        if not msol: fail(msgs, f"practica_{letra}: falta tabla sol")
        else:
            kp = keys_of(msol.group(0), r"^[1-8]$")
            if len(kp) != 8: fail(msgs, f"practica_{letra}: sol OM {len(kp)} filas (esperado 8)")
            dist = {L: 0 for L in "ABCD"}
            for _, b in kp: dist[b] += 1
            if dist != {"A": 2, "B": 2, "C": 2, "D": 2}:
                fail(msgs, f"practica_{letra}: claves OM desbalanceadas: {dist}")

    # ---------- apuntes ----------
    a = contenido["apuntes_pizarra.html"]
    if a:
        if not re.search(r"<figure", a): fail(msgs, "apuntes: sin figuras/mapas")
        if not re.search(r"Apuntes por checks|apuntes por checks|checks", a, re.I):
            fail(msgs, "apuntes: sin sección de checks")
        if a.count("☐") < 15: fail(msgs, "apuntes: pocas casillas de checks")
        if not re.search(r'<table class="datos">', a): fail(msgs, "apuntes: sin tablas cortas")
        if re.search(r'class="item-pregunta"', a): fail(msgs, "apuntes: contiene item-pregunta")

    om_total = sum(len(re.findall(r'<ul class="alternativas">', h)) for h in contenido.values())
    print(f"Listas OM totales: {om_total}")
    if msgs:
        print("\n== RESULTADO: " + str(len(msgs)) + " problema(s) ==")
        for m in msgs: print(" -", m)
        sys.exit(1)
    print("== RESULTADO: VERIFICACIÓN APROBADA ==")

if __name__ == "__main__":
    main(sys.argv[1])
