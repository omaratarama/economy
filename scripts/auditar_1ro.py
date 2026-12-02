#!/usr/bin/env python3
"""Auditoría integral del grado 1.º de secundaria (estructura de seis archivos).
Comprueba, para cada tema 01-13: archivos presentes y sin residuos, verificación
v2 aprobada, portadas y pies consistentes (título, comentario, fila Tema, subtítulo),
separata con 11 apartados / cuadros / figuras / ejercicios resueltos / glosario /
bibliografía, cuestionario con bloques y solucionario completo (39 filas) y claves
equilibradas coherentes con la tabla de claves, prácticas de 20 preguntas con
ponderación 20 puntos y claves 2/2/2/2, apuntes de pizarra con checks (>=15),
tablas cortas y figuras, y coherencia con TEMARIO.md y registro_de_avances.md.
Sale con código 1 si halla problemas.
"""
import os
import re
import subprocess
import sys

BASE = os.path.join(os.path.dirname(__file__), "..", "download", "ECONOMIA_SECUNDARIA")
GRADO = os.path.join(BASE, "1RO_SECUNDARIA")
V2 = os.path.join(os.path.dirname(__file__), "verificar_tema_v2.py")

TEMAS = [
    ("01", "Introducción a la Economía", "01_INTRODUCCION_A_LA_ECONOMIA"),
    ("02", "Necesidades humanas y deseos", "02_NECESIDADES_HUMANAS_Y_DESEOS"),
    ("03", "Bienes y servicios", "03_BIENES_Y_SERVICIOS"),
    ("04", "Escasez y costo de oportunidad", "04_ESCASEZ_Y_COSTO_DE_OPORTUNIDAD"),
    ("05", "Factores de producción", "05_FACTORES_DE_PRODUCCION"),
    ("06", "Agentes económicos", "06_AGENTES_ECONOMICOS"),
    ("07", "Proceso económico", "07_PROCESO_ECONOMICO"),
    ("08", "Intercambio y comercio", "08_INTERCAMBIO_Y_COMERCIO"),
    ("09", "Dinero", "09_DINERO"),
    ("10", "Ingresos y gastos", "10_INGRESOS_Y_GASTOS"),
    ("11", "Presupuesto y ahorro", "11_PRESUPUESTO_Y_AHORRO"),
    ("12", "Consumo responsable", "12_CONSUMO_RESPONSABLE"),
    ("13", "Economía de mi localidad y del Perú", "13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU"),
]

DOCS = [
    ("separata.html", "separata teórica", "Separata teórica del tema"),
    ("cuestionario.html", "cuestionario de estudio, con solucionario del docente", "Cuestionario de estudio del tema"),
    ("practica_A.html", "práctica calificada A (20 puntos), con solucionario", "Práctica calificada A (20 puntos)"),
    ("practica_B.html", "práctica calificada B (20 puntos), con solucionario", "Práctica calificada B (20 puntos)"),
    ("practica_C.html", "práctica calificada C (20 puntos), con solucionario", "Práctica calificada C (20 puntos)"),
    ("apuntes_pizarra.html", "apuntes de pizarra", "Apuntes de pizarra — material de apoyo docente"),
]

REFS = ["Mankiw, N. G. (2020)", "Parkin, M. (2018)", "Samuelson, P. A., y Nordhaus, W. D. (2010)"]
ARCHIVOS_ESPERADOS = {d[0] for d in DOCS}

problemas = []
aviso = []


def add(t, m):
    problemas.append(f"{t}: {m}")


def leer(p):
    return open(p, encoding="utf-8").read()


def audit_tema(num, nombre, carpeta):
    ruta = os.path.join(GRADO, carpeta)
    if not os.path.isdir(ruta):
        add(num, "carpeta ausente: " + carpeta)
        return {}
    archivos = set(os.listdir(ruta))
    faltan = ARCHIVOS_ESPERADOS - archivos
    sobran = archivos - ARCHIVOS_ESPERADOS
    if faltan:
        add(num, "faltan archivos: " + ", ".join(sorted(faltan)))
    if sobran:
        add(num, "archivos residuales: " + ", ".join(sorted(sobran)))
    if "index.html" in archivos:
        add(num, "existe index.html residual")

    r = subprocess.run([sys.executable, V2, ruta], capture_output=True, text=True)
    if r.returncode != 0:
        add(num, "verificar_tema_v2 NO aprobada:\n    " + r.stdout.strip().replace("\n", "\n    "))

    htmls = {}
    for fname, doc, sub in DOCS:
        p = os.path.join(ruta, fname)
        if not os.path.isfile(p):
            continue
        h = leer(p)
        htmls[fname] = h

        # --- portada, comentario y pie
        titulo = f"Economía — 1.º de secundaria — Tema {num}: {nombre} — {doc}"
        if f"<title>{titulo}</title>" not in h:
            add(num, f"{fname}: título incorrecto")
        if f"TEMA {num} — {nombre} (1.º de secundaria)" not in h:
            add(num, f"{fname}: comentario de cabecera incorrecto")
        if f"<strong>Tema {num}: {nombre}</strong>" not in h:
            add(num, f"{fname}: fila Tema de la portada incorrecta")
        if f"preuniversitaria — {sub}" not in h:
            add(num, f"{fname}: subtítulo de portada incorrecto")
        pie = (f"Proyecto: Economía — Secundaria preuniversitaria. Tema {num} de 1.º de secundaria: "
               f"{nombre}. Documento: {doc}.")
        if pie not in h:
            add(num, f"{fname}: pie de página incorrecto")
        if 'lang="es"' not in h or 'charset="UTF-8"' not in h:
            add(num, f"{fname}: falta lang o charset")
        for marcador in ("TODO", "XXX", "【", "undefined", "NaN", "por crear", "aviso de plantilla"):
            if marcador in h:
                add(num, f"{fname}: marcador prohibido {marcador!r}")

    # --- separata: contenidos
    s = htmls.get("separata.html")
    if s:
        ap = re.findall(r"<h3>(\d+)\. ", s)
        if ap != [str(i) for i in range(1, 12)]:
            add(num, f"separata: apartados h3 = {ap} (esperados 1..11)")
        ncuad = len(re.findall(r"<caption>Cuadro comparativo", s))
        if ncuad < 4:
            add(num, f"separata: {ncuad} cuadros comparativos (esperados >=4)")
        nfig = len(re.findall(r"<figure class=\"grafico\"", s))
        if nfig < 2:
            add(num, f"separata: {nfig} figuras (esperadas >=2)")
        nsvg = s.count("<svg")
        if nsvg < nfig:
            add(num, "separata: figuras sin SVG")
        nejer = len(re.findall(r"<div class=\"ejercicio\">", s))
        if nejer != 4:
            add(num, f"separata: {nejer} ejercicios resueltos (esperados 4)")
        if "Glosario del tema" not in s:
            add(num, "separata: sin glosario")
        if "Bibliografía y fuentes consultadas" not in s:
            add(num, "separata: sin bibliografía")
        for ref in REFS:
            if ref not in s:
                add(num, f"separata: referencia ausente: {ref}")
        if "9. Síntesis: ideas fundamentales" not in s:
            add(num, "separata: sin síntesis")
        if "Aplicaciones a Piura" not in s or "Aplicaciones al Perú" not in s:
            add(num, "separata: sin aplicaciones Perú/Piura")
        if 'class="item-pregunta"' in s:
            add(num, "separata: contiene item-pregunta")

    # --- cuestionario: bloques y solucionario
    c = htmls.get("cuestionario.html")
    if c:
        for bloque, esperado in (("A", 14), ("B", 8), ("C", 6), ("D", 6), ("E", 4), ("F", 6)):
            if not re.search(rf"Bloque {bloque}\. .*\({esperado}", c):
                add(num, f"cuestionario: bloque {bloque} mal rotulado")
        msc = re.search(r'id="sol-cuest".*?</table>', c, re.S)
        if msc:
            filas = len(re.findall(r"<tr><td>[^<]*</td>", msc.group(0)))
            if filas != 39:
                add(num, f"cuestionario: sol-cuest {filas} filas (esperadas 39)")
            claves_om = re.findall(r"<tr><td>A-\d+</td><td>([A-D])</td>", msc.group(0))
            dist = {L: claves_om.count(L) for L in "ABCD"}
            if sum(dist.values()) != 14 or any(v < 2 or v > 5 for v in dist.values()):
                add(num, f"cuestionario: distribución OM desequilibrada: {dist}")
        if "MATERIAL EXCLUSIVO DEL DOCENTE" not in c:
            add(num, "cuestionario: sin banner docente")
        if "Observaciones para el docente" not in c:
            add(num, "cuestionario: sin observaciones para el docente")
        mc = re.search(r'id="claves".*?</table>', c, re.S)
        if mc and dist:
            fila = re.search(r"<tr><td>Cuestionario de estudio \(bloque A\)</td>((?:<td>[^<]*</td>){4})", mc.group(0))
            if fila:
                vals = [int(v) for v in re.findall(r"<td>(\d+)</td>", fila.group(1))]
                if vals != [dist[L] for L in "ABCD"]:
                    add(num, f"cuestionario: claves declaradas {vals} ≠ real {[dist[L] for L in 'ABCD']}")
            else:
                add(num, "cuestionario: fila de claves del bloque A ausente")

    # --- prácticas
    for letra in ("A", "B", "C"):
        p = htmls.get(f"practica_{letra}.html")
        if not p:
            continue
        m = re.search(r'<section class="parte" id="parte%d">(.*?)</section>' % ({"A": 3, "B": 4, "C": 5}[letra]), p, re.S)
        if not m:
            add(num, f"practica_{letra}: falta sección")
            continue
        sec = m.group(1)
        items = len(re.findall(r'class="item-pregunta"', sec))
        if items != 20:
            add(num, f"practica_{letra}: {items} item-pregunta (esperados 20)")
        nums = [int(n) for n in re.findall(r'<p><strong>(\d+)\.</strong> <span class="puntaje">', sec)]
        if nums != list(range(1, 21)):
            add(num, f"practica_{letra}: numeración incorrecta")
        mp = re.search(rf'id="pond-{letra}".*?</table>', p, re.S)
        if mp:
            vals = [float(v) for v in re.findall(r"<tr><td>\d+</td><td>[^<]*</td><td>([\d.]+)</td></tr>", mp.group(0))]
            if len(vals) != 20 or abs(sum(vals) - 20) > 1e-9:
                add(num, f"practica_{letra}: ponderación {len(vals)} filas suma {sum(vals)}")
        msol = re.search(rf'id="sol-{letra}".*?</table>', p, re.S)
        if msol:
            filas = len(re.findall(r"<tr><td>[^<]*</td>", msol.group(0)))
            if filas != 20:
                add(num, f"practica_{letra}: sol {filas} filas (esperadas 20)")
            om = re.findall(r"<tr><td>[1-8]</td><td>([A-D])</td>", msol.group(0))
            dist = {L: om.count(L) for L in "ABCD"}
            if dist != {"A": 2, "B": 2, "C": 2, "D": 2}:
                add(num, f"practica_{letra}: distribución OM {dist} (esperada 2/2/2/2)")
        if "Registro global de distribución de claves" not in p:
            add(num, f"practica_{letra}: sin nota de registro global")

    # --- apuntes de pizarra
    a = htmls.get("apuntes_pizarra.html")
    if a:
        secciones = re.findall(r"<h3>(\d+)\. ", a)
        if secciones != [str(i) for i in range(1, 7)]:
            add(num, f"apuntes: secciones {secciones} (esperadas 1..6)")
        nchk = a.count("☐")
        if nchk < 15:
            add(num, f"apuntes: {nchk} casillas de checks (esperadas >=15)")
        nsvg = a.count("<svg")
        if nsvg < 2:
            add(num, f"apuntes: {nsvg} SVG (esperados >=2: mapa conceptual y gráfico)")
        ntab = len(re.findall(r"<table class=\"datos\">", a))
        if ntab < 4:
            add(num, f"apuntes: {ntab} tablas (esperadas >=4: guion + 3 cortas)")
        if "lista de cotejo" not in a.lower():
            add(num, "apuntes: sin lista de cotejo")
        if "Errores frecuentes" not in a:
            add(num, "apuntes: sin errores frecuentes")
        if re.search(r'class="item-pregunta"', a):
            add(num, "apuntes: contiene item-pregunta")
    return htmls


def main():
    print("== AUDITORÍA DEL GRADO 1.º DE SECUNDARIA ==")
    total_om = 0
    for num, nombre, carpeta in TEMAS:
        htmls = audit_tema(num, nombre, carpeta)
        om = sum(len(re.findall(r'<ul class="alternativas">', h)) for h in htmls.values())
        total_om += om
        s = htmls.get("separata.html", "")
        kb = {k: len(v) // 1024 for k, v in htmls.items()}
        print(f"Tema {num} {nombre}: archivos {len(htmls)}/6 | OM {om} | separata {kb.get('separata.html', 0)} KB | OK parcial")
    print(f"Listas OM totales del grado: {total_om}")

    # --- coherencia con el temario y el registro
    temario = leer(os.path.join(GRADO, "TEMARIO.md"))
    for num, nombre, carpeta in TEMAS:
        if f"| {num} | {nombre} | `{carpeta}` | seis archivos creados y verificados (2026-12-01) |" not in temario:
            aviso.append(f"TEMARIO.md fila {num} no refleja el estado creado/verificado")
    resto = re.findall(r"seis archivos \(por crear\)", temario)
    print(f"TEMARIO.md: filas pendientes restantes: {len(resto)} (esperadas 0 para el grado completo de 13 temas)")

    registro = leer(os.path.join(BASE, "docs", "registro_de_avances.md"))
    m = re.search(r"\| Completado \| (\d+) \|", registro)
    mp = re.search(r"\| Pendiente \| (\d+) \|", registro)
    # El resumen del registro cubre TODO el proyecto (65 temas, cinco grados).
    # Este guion audita el grado 1.º; el estado por tema se comprueba abajo.
    # Consistencia esperada: completados + pendientes + otros = 65 y el grado
    # 1.º aporta 13 completados.
    if not m or not mp or int(m.group(1)) + int(mp.group(1)) + 0 != 65:
        aviso.append("registro_de_avances.md: resumen incoherente (Completado + Pendiente no suman 65)")
    elif int(m.group(1)) < 13:
        aviso.append("registro_de_avances.md: resumen con menos de 13 completados (grado 1.º incompleto)")
    for num, _, _ in TEMAS:
        if not re.search(rf"\| 1\.º de secundaria \| {num} \| .*\| Completado \|", registro):
            aviso.append(f"registro_de_avances.md: tema {num} no marcado Completado")

    # --- infraestructura del proyecto
    for d in ("docs", "docs/plantillas", "scripts", "recursos"):
        if not os.path.isdir(os.path.join(BASE, d)):
            aviso.append(f"infraestructura ausente: {d}")

    print("\n== AVISOS ==")
    for a in aviso:
        print(" -", a)
    print("\n== PROBLEMAS ==")
    if problemas:
        for p in problemas:
            print(" -", p)
        print(f"\n== RESULTADO: {len(problemas)} problema(s), {len(aviso)} aviso(s) ==")
        sys.exit(1)
    print(" (ninguno)")
    print(f"\n== RESULTADO: AUDITORÍA APROBADA — {len(TEMAS)} temas conformes, {len(aviso)} aviso(s) ==")


if __name__ == "__main__":
    main()
