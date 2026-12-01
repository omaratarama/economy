#!/usr/bin/env python3
"""Divide el index.html integral de un tema en cinco archivos:
separata.html, cuestionario.html, practica_A.html, practica_B.html, practica_C.html.
El apuntes_pizarra.html se redacta aparte (contenido nuevo).
La zona docente se reparte: solucionario del cuestionario, registro de claves y
observaciones -> cuestionario.html; solucionario de cada practica -> su practica.
Uso: python3 dividir_tema.py ruta_de_la_carpeta_del_tema
"""
import os
import re
import sys

INTRO_DOCENTE_CUEST = (
    "    <div class=\"banner-docente\">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>\n"
    "    <p>Esta sección contiene el solucionario del cuestionario de estudio, con explicaciones "
    "que permiten comprobar por qué cada respuesta es correcta; en preguntas abiertas se admite "
    "toda respuesta equivalente que mantenga el significado económico correcto. Incluye además el "
    "registro global de distribución de claves y observaciones para el docente sobre la aplicación "
    "de las prácticas calificadas del tema (practica_A.html, practica_B.html y practica_C.html). "
    "No se presenta únicamente una lista de letras.</p>"
)

INTRO_DOCENTE_PRACT = (
    "    <div class=\"banner-docente\">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>\n"
    "    <p>Esta sección contiene el solucionario de esta práctica calificada, con explicaciones "
    "que permiten comprobar por qué cada respuesta es correcta; en preguntas abiertas se admite "
    "toda respuesta equivalente que mantenga el significado económico correcto. No se presenta "
    "únicamente una lista de letras.</p>"
)

NOTA_CLAVES = (
    "    <p>Registro global de distribución de claves de todas las pruebas del tema "
    "(cuestionario de estudio y prácticas A, B y C): ver cuestionario.html, zona docente.</p>"
)

COMENTARIO = """<!--
  ================================================================================
  TEMA {num} — {nombre} ({grado})
  Proyecto: ECONOMÍA — SECUNDARIA PREUNIVERSITARIA
  Documento: {documento}
  El material del tema se divide en seis archivos: separata.html, cuestionario.html,
  practica_A.html, practica_B.html, practica_C.html y apuntes_pizarra.html
  (modificación de estructura autorizada por el propietario el 2026-12-01).
  Elaborado conforme al README maestro, docs/estandares_html.md y
  docs/estandares_de_evaluacion.md.
  ================================================================================
-->
"""

FOOTER = """  <footer class="pie">
    <p>Proyecto: Economía — Secundaria preuniversitaria. Tema {num} de {grado}: {nombre}. Documento: {documento}.</p>
    <p>Elaborado conforme al README maestro, a docs/estandares_html.md y a docs/estandares_de_evaluacion.md. Documento educativo de uso interno de la institución.</p>
  </footer>
"""


def grab(texto, patron):
    m = re.search(patron, texto, re.S)
    if not m:
        raise SystemExit("NO ENCONTRADO: " + patron[:80])
    return m.group(0)


def primera_h3(chunk, nuevo_titulo):
    return re.sub(r"<h3>.*?</h3>", "<h3>" + nuevo_titulo + "</h3>", chunk, count=1, flags=re.S)


def portada(header, subtitulo, extra_row=""):
    nuevo = re.sub(
        r'(<p style="margin:2px 0 0;font-size:\.9em;">)[^<]*(</p>)',
        lambda m: m.group(1) + "Educación secundaria con orientación preuniversitaria — " + subtitulo + m.group(2),
        header, count=1)
    if extra_row:
        nuevo = nuevo.replace("    <tr><td class=\"etiqueta\">Fecha</td><td>______________________________</td></tr>",
                              "    <tr><td class=\"etiqueta\">Fecha</td><td>______________________________</td></tr>\n" + extra_row)
    return nuevo


def armar_docente(intro, trozos):
    return ('  <section class="parte zona-docente" id="docente">\n'
            + intro + "\n"
            + "\n".join(trozos) + "\n  </section>\n")


def main(ruta_tema):
    src = os.path.join(ruta_tema, "index.html")
    html = open(src, encoding="utf-8").read()

    mt = re.search(r"<title>([^<]+)</title>", html)
    mnum = re.search(r"Tema (\d+): ([^<]+)", mt.group(1))
    num, nombre = mnum.group(1), mnum.group(2)
    grado = "1.º de secundaria"

    # --- cabecera (head + CSS + apertura de body) y portada
    fin_head = html.index("</head>") + len("</head>")
    cabecera = html[:fin_head] + '\n<body>\n<div class="pagina">\n'
    header = grab(html, r'<header class="encabezado-curso">.*?</header>')

    # --- secciones
    secs = {i: grab(html, r'<section class="parte[^"]*" id="parte%d">.*?</section>' % i) for i in range(1, 6)}
    doc = grab(html, r'<section class="parte zona-docente" id="docente">.*?</section>')
    cuerpo_doc = doc[doc.index("<h3>"):]
    chunks = re.split(r"(?=<h3>)", cuerpo_doc)
    A, B, C, D, E, F = chunks[1], chunks[2], chunks[3], chunks[4], chunks[5], chunks[6]
    F = re.sub(r'</section>\s*$', '', F)  # el ultimo chunk arrastra el cierre de la seccion original

    h2_nuevo = {
        1: "SEPARATA TEÓRICA",
        2: "CUESTIONARIO DE ESTUDIO",
        3: "PRÁCTICA CALIFICADA A",
        4: "PRÁCTICA CALIFICADA B",
        5: "PRÁCTICA CALIFICADA C",
    }

    def reh2(sec, i):
        return re.sub(r'<h2 class="parte-titulo">.*?</h2>',
                      '<h2 class="parte-titulo">' + h2_nuevo[i] + "</h2>", sec, count=1, flags=re.S)

    titulo_base = "Economía — " + grado + " — Tema " + num + ": " + nombre
    extra_docente = ('      <tr><td class="etiqueta">Dirigido a</td>'
                     '<td>Docente del curso — material de apoyo para la clase</td></tr>\n')

    def cabecera_doc(documento, subtitulo, extra_row=""):
        t = re.sub(r"<title>[^<]+</title>",
                   "<title>" + titulo_base + " — " + documento + "</title>", cabecera, count=1)
        t = re.sub(r"(?s)<!--.*?-->", COMENTARIO.format(num=num, nombre=nombre, grado=grado,
                                                        documento=documento), t, count=1)
        return t + portada(header, subtitulo, extra_row)

    cierre = "</div>\n</body>\n</html>\n"

    # ---------- separata.html ----------
    doc_sal = (cabecera_doc("separata teórica", "Separata teórica del tema")
               + reh2(secs[1], 1) + "\n"
               + FOOTER.format(num=num, grado=grado, nombre=nombre, documento="separata teórica")
               + cierre)
    open(os.path.join(ruta_tema, "separata.html"), "w", encoding="utf-8").write(doc_sal)

    # ---------- cuestionario.html ----------
    A2 = primera_h3(A, "A. Solucionario del cuestionario de estudio")
    E2 = primera_h3(E, "B. Registro de distribución de claves (control de patrones)")
    F2 = primera_h3(F, "C. Observaciones para el docente")
    docente_cuest = armar_docente(INTRO_DOCENTE_CUEST, [A2, E2, F2])
    doc_sal = (cabecera_doc("cuestionario de estudio", "Cuestionario de estudio del tema")
               + reh2(secs[2], 2) + "\n" + docente_cuest + "\n"
               + FOOTER.format(num=num, grado=grado, nombre=nombre,
                               documento="cuestionario de estudio, con solucionario del docente")
               + cierre)
    open(os.path.join(ruta_tema, "cuestionario.html"), "w", encoding="utf-8").write(doc_sal)

    # ---------- practica_A / B / C ----------
    for sec_id, letra, chunk in ((3, "A", B), (4, "B", C), (5, "C", D)):
        docente = armar_docente(INTRO_DOCENTE_PRACT,
                                [primera_h3(chunk, "Solucionario de la Práctica " + letra), NOTA_CLAVES])
        doc_sal = (cabecera_doc("práctica calificada " + letra,
                                "Práctica calificada " + letra + " (20 puntos)")
                   + reh2(secs[sec_id], sec_id) + "\n" + docente + "\n"
                   + FOOTER.format(num=num, grado=grado, nombre=nombre,
                                   documento="práctica calificada " + letra + " (20 puntos), con solucionario")
                   + cierre)
        open(os.path.join(ruta_tema, "practica_%s.html" % letra), "w", encoding="utf-8").write(doc_sal)

    print("División completada en:", ruta_tema)
    for f in ("separata.html", "cuestionario.html", "practica_A.html", "practica_B.html", "practica_C.html"):
        p = os.path.join(ruta_tema, f)
        print("  %-18s %7d bytes" % (f, os.path.getsize(p)))


if __name__ == "__main__":
    main(sys.argv[1])
