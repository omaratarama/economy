#!/usr/bin/env python3
"""Verificación integral de un index.html de tema (QA evaluativo y técnico).
Uso: python3 verificar_tema.py ruta/index.html
Comprueba: estructura de 5 partes + zona docente, bloques del cuestionario,
listas OM de 4 alternativas A-D, balance de claves contra la tabla de claves,
suma exacta de la ponderación (20 puntos), ausencia de recursos externos y de
marcadores de plantilla, y balance básico de etiquetas HTML.
"""
import re, sys
from html.parser import HTMLParser

def fail(msgs, m): msgs.append(m)

SKIP = ("meta","br","img","hr","input","polygon","line","path","rect","circle","text","use")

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

def main(path):
    msgs = []
    html = open(path, encoding="utf-8").read()
    sec = {}
    for i in range(1, 6):
        m = re.search(r'<section class="parte[^"]*" id="parte%d">(.*?)</section>' % i, html, re.S)
        if not m: fail(msgs, f"FALTA sección id=parte{i}")
        else: sec[i] = m.group(1)
    m = re.search(r'<section class="parte zona-docente" id="docente">(.*?)</section>', html, re.S)
    if not m: fail(msgs, "FALTA zona docente id=docente"); sec[6] = ""
    else: sec[6] = m.group(1)

    # --- técnicos básicos
    if 'lang="es"' not in html: fail(msgs, "Falta lang=es")
    if 'charset="UTF-8"' not in html: fail(msgs, "Falta charset UTF-8")
    if re.search(r'<script', html, re.I): fail(msgs, "Contiene <script>")
    if re.search(r'<link', html, re.I): fail(msgs, "Contiene <link>")
    for tag in re.findall(r'(?:src|href)\s*=\s*"[^"]*"', html, re.I):
        if "http" in tag.lower() or tag.lower().startswith(('src="/', 'href="/')):
            fail(msgs, "Recurso externo o ruta: " + tag)
    for bad in ["«", "TODO", "XXX", "【", "undefined", "NaN", "por crear", "? no;", "aviso de plantilla"]:
        if bad in html: fail(msgs, f"Marcador prohibido presente: {bad!r}")
    if "MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE" not in html:
        fail(msgs, "Falta banner docente")

    # --- balance de etiquetas estructurales
    p = P(); p.feed(html)
    for t in p.stack: p.errors.append("sin cerrar al final: " + t)
    for e in p.errors: fail(msgs, "HTML: " + e)

    # --- alternativas OM: 4 opciones A-D
    om_lists = re.findall(r'<ul class="alternativas">(.*?)</ul>', html, re.S)
    for k, lst in enumerate(om_lists, 1):
        items_ = re.findall(r'<li>(.*?)</li>', lst, re.S)
        letters = [re.match(r'\s*([A-D])\)', it) for it in items_]
        if len(items_) != 4 or not all(letters) or [l.group(1) for l in letters] != list("ABCD"):
            fail(msgs, f"Lista OM #{k}: {len(items_)} opciones o letras incorrectas")

    # --- solucionarios y claves OM
    def keys_of(fragment, first_re):
        rows = re.findall(r'<tr><td>([^<]*)</td><td>([^<]*)</td>', fragment)
        return [(a, b) for a, b in rows if re.match(first_re, a) and re.match(r'^[A-D]$', b)]
    kc = keys_of(sec[6], r'^A-\d+$')
    if len(kc) != 14: fail(msgs, f"Solucionario cuestionario OM: {len(kc)} filas (esperado 14)")
    dist_c = {L: 0 for L in "ABCD"}
    for _, b in kc: dist_c[b] += 1
    sols = {}
    for name in ("A", "B", "C"):
        mtab = re.search(r'id="sol-%s".*?</table>' % name, sec[6], re.S)
        if not mtab: fail(msgs, f"Falta tabla sol-{name} en zona docente"); sols[name] = []; continue
        sols[name] = keys_of(mtab.group(0), r'^[1-8]$')
        if len(sols[name]) != 8: fail(msgs, f"Solucionario práctica {name}: {len(sols[name])} filas OM (esperado 8)")
    dist_p = {n: {L: 0 for L in "ABCD"} for n in sols}
    for n, rows in sols.items():
        for _, b in rows: dist_p[n][b] += 1

    mclaves = re.search(r'id="claves".*?</table>', html, re.S)
    if not mclaves: fail(msgs, "Falta tabla de claves")
    else:
        rows = re.findall(r'<tr><td>([^<]*)</td>((?:<td>[^<]*</td>)+)</tr>', mclaves.group(0))
        for name, rest in rows:
            vals = re.findall(r'<td>([^<]*)</td>', rest)
            expect = dist_c if "Cuestionario" in name else dist_p.get(name.replace("Práctica ", "").strip())
            if expect is None: fail(msgs, "Fila de claves no reconocida: " + name); continue
            got = {L: int(vals[i]) for i, L in enumerate("ABCD")}
            if got != expect:
                fail(msgs, f"Tabla de claves '{name}': declara {got} pero real es {expect}")
            if int(vals[4]) != sum(got.values()):
                fail(msgs, f"Tabla de claves '{name}': total declarado no coincide")

    # --- conteo de preguntas
    def items_of(s): return len(re.findall(r'class="item-pregunta"', s))
    if items_of(sec[1]) != 0: fail(msgs, "Parte I no debe contener item-pregunta")
    om_parte2 = len(re.findall(r'<ul class="alternativas">', sec[2]))
    if om_parte2 != 14: fail(msgs, f"Parte II: {om_parte2} listas OM (esperado 14)")
    for i in (3, 4, 5):
        if items_of(sec[i]) != 20: fail(msgs, f"Práctica {chr(64+i-2)}: {items_of(sec[i])} item-pregunta (esperado 20)")
    if items_of(sec[6]) != 0: fail(msgs, "Zona docente no debe contener item-pregunta")

    # --- bloques del cuestionario y solucionario completo (39 filas)
    for pat in ("Bloque A.*?\\(14 preguntas\\)", "Bloque B.*?\\(8 preguntas\\)",
                "Bloque C.*?\\(6 preguntas\\)", "Bloque D.*?\\(6 correspondencias\\)",
                "Bloque E.*?\\(4 preguntas\\)", "Bloque F.*?\\(6 preguntas\\)"):
        if not re.search(pat, sec[2], re.S): fail(msgs, "Bloque ausente o mal rotulado: " + pat.split(".*?")[0])
    msc = re.search(r'id="sol-cuest".*?</table>', sec[6], re.S)
    if not msc: fail(msgs, "Falta tabla sol-cuest")
    else:
        nfilas = len(re.findall(r'<tr><td>([^<]*)</td>', msc.group(0)))  # solo filas de datos (el encabezado usa <th>)
        if nfilas != 39: fail(msgs, f"sol-cuest: {nfilas} filas de solución (esperado 39 = 14 OM + 8 VF + 6 completar + 1 D + 4 E + 6 F)")

    # --- numeración secuencial en prácticas
    for pid, name in ((3, "A"), (4, "B"), (5, "C")):
        nums = [int(n) for n in re.findall(r'<p><strong>(\d+)\.</strong> <span class="puntaje">', sec[pid])]
        if nums != list(range(1, 21)):
            fail(msgs, f"Práctica {name}: numeración incorrecta {nums}")

    # --- ponderación: 20 filas, suma exacta 20
    for name in ("A", "B", "C"):
        mpond = re.search(r'id="pond-%s".*?</table>' % name, html, re.S)
        if not mpond: fail(msgs, f"Falta ponderación práctica {name}"); continue
        vals = re.findall(r'<tr><td>(\d+)</td><td>([^<]*)</td><td>([\d.]+)</td></tr>', mpond.group(0))
        if len(vals) != 20: fail(msgs, f"Práctica {name}: {len(vals)} filas de ponderación (esperado 20)")
        s = sum(float(v[2]) for v in vals)
        if abs(s - 20) > 1e-9: fail(msgs, f"Práctica {name}: suma de ponderación = {s} (esperado 20)")
        mtot = re.search(r'<tr class="total"><td colspan="2">Total</td><td>([^<]*)</td></tr>', mpond.group(0))
        if not mtot or abs(float(mtot.group(1)) - 20) > 1e-9:
            fail(msgs, f"Práctica {name}: fila Total incorrecta")

    # --- resumen OM
    print(f"Listas OM encontradas: {len(om_lists)}")
    print("Claves cuestionario:", dist_c, "| Prácticas:", dist_p)
    if msgs:
        print("\n== RESULTADO: " + str(len(msgs)) + " problema(s) ==")
        for m in msgs: print(" -", m)
        sys.exit(1)
    print("== RESULTADO: VERIFICACIÓN APROBADA ==")

if __name__ == "__main__":
    main(sys.argv[1])
