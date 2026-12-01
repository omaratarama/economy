#!/usr/bin/env python3
"""Arma un documento HTML del proyecto a partir de la cabecera base de la plantilla
separata (docs/plantillas/plantilla_separata.html) y de fragmentos de cuerpo.
Uso:
  python3 armar_documento.py --out DIR/archivo.html \
      --tema-num 03 --tema-nombre "Bienes y servicios" --grado "1.º de secundaria" \
      --documento "separata teórica" --subtitulo "Separata teórica del tema" \
      --cuerpo fragmento.html [--docente fragmento_docente.html] \
      [--extra-row-html '<tr>...</tr>']
"""
import argparse
import os
import re

BASE_HEAD = os.path.join(os.path.dirname(__file__), "..", "download", "ECONOMIA_SECUNDARIA",
                         "docs", "plantillas", "plantilla_separata.html")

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--tema-num", required=True)
    ap.add_argument("--tema-nombre", required=True)
    ap.add_argument("--grado", required=True)
    ap.add_argument("--documento", required=True)
    ap.add_argument("--subtitulo", required=True)
    ap.add_argument("--cuerpo", required=True)
    ap.add_argument("--docente", default=None)
    ap.add_argument("--extra-row-html", default="")
    ap.add_argument("--base", default=None)
    args = ap.parse_args()

    base = args.base or BASE_HEAD
    base_html = open(base, encoding="utf-8").read()

    fin_head = base_html.index("</head>") + len("</head>")
    cabecera = base_html[:fin_head] + '\n<body>\n<div class="pagina">\n'
    m = re.search(r'<header class="encabezado-curso">.*?</header>', base_html, re.S)
    if not m:
        raise SystemExit("La base no contiene la portada (header.encabezado-curso)")
    header = m.group(0)

    titulo = "Economía — %s — Tema %s: %s — %s" % (args.grado, args.tema_num, args.tema_nombre, args.documento)
    cabecera = re.sub(r"<title>[^<]+</title>", "<title>%s</title>" % titulo, cabecera, count=1)
    cabecera = re.sub(r"(?s)<!--.*?-->",
                      COMENTARIO.format(num=args.tema_num, nombre=args.tema_nombre,
                                        grado=args.grado, documento=args.documento), cabecera, count=1)

    header = re.sub(r'(<p style="margin:2px 0 0;font-size:\.9em;">)[^<]*(</p>)',
                    lambda mm: mm.group(1) + "Educación secundaria con orientación preuniversitaria — "
                               + args.subtitulo + mm.group(2), header, count=1)
    header = re.sub(r'<tr><td class="etiqueta">Tema</td><td>.*?</td></tr>',
                    '<tr><td class="etiqueta">Tema</td><td><strong>Tema %s: %s</strong></td></tr>'
                    % (args.tema_num, args.tema_nombre), header, count=1, flags=re.S)
    header = header.replace("1.º de secundaria", args.grado)
    if args.extra_row_html:
        ancla = '    <tr><td class="etiqueta">Fecha</td><td>______________________________</td></tr>'
        header = header.replace(ancla, ancla + "\n" + args.extra_row_html)

    cuerpo = open(args.cuerpo, encoding="utf-8").read().rstrip() + "\n"
    docente = ""
    if args.docente:
        docente = "\n" + open(args.docente, encoding="utf-8").read().rstrip() + "\n"

    doc = (cabecera + header + "\n" + cuerpo + docente + "\n"
           + FOOTER.format(num=args.tema_num, grado=args.grado, nombre=args.tema_nombre,
                           documento=args.documento)
           + "</div>\n</body>\n</html>\n")
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    open(args.out, "w", encoding="utf-8").write(doc)
    print("Generado:", args.out, "(%d bytes)" % os.path.getsize(args.out))


if __name__ == "__main__":
    main()
