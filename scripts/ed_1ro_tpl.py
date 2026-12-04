#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Esqueletos del FORMATO REDUCIDO para 1.º de secundaria (acuerdo del
propietario, 2026-12-04): separata de nueve apartados con contenido condensado,
cuestionario de estudio de 22 preguntas en tres bloques (marcar, V o F,
completar) y prácticas calificadas de 20 preguntas de 1 punto, únicamente con
formatos de marcar, V o F y completar (sin juicio crítico ni casos). Los
apuntes de pizarra no se regeneran: se conservan los existentes.

Este módulo NO importa ed_2do_tpl ni otros módulos de grado, para no alterar
los valores de ed_share. Cada tema aporta solo contenido: los cuerpos se
ensamblan aquí con comprobaciones internas; si alguna falla, se aborta."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
from ed_share import (doc_html, OM, LINEA, comprobar_prohibidos, dist_letras,
                      DOC_SEP, DOC_CUE, DOC_PRA, DOC_APU, SUB_SEP, SUB_CUE,
                      SUB_PRA, SUB_APU)

ID_SECCION = {"A": 3, "B": 4, "C": 5}


# ------------------------------------------------------------------
# Fragmentos de tablas y ejercicios
# ------------------------------------------------------------------
def tabla_datos(caption, headers, rows, widths=None):
    ths = ""
    for i, h in enumerate(headers):
        w = f' style="width:{widths[i]}%;"' if widths else ""
        ths += f'<th{w}>{h}</th>'
    trs = ""
    for fila in rows:
        trs += "<tr>" + "".join(f"<td>{c}</td>" for c in fila) + "</tr>\n"
    return ('    <table class="datos">\n'
            f'      <caption>{caption}</caption>\n'
            f'<tr>{ths}</tr>\n'
            f'      {trs}'
            '    </table>\n')


def ejercicio_res(n, titulo, enunciado, pasos, respuesta):
    lis = "".join(f'        <li>{p}</li>\n' for p in pasos)
    return ('    <div class="ejercicio">\n'
            f'      <div class="rotulo">Ejercicio resuelto {n} — {titulo}</div>\n'
            f'      <p>{enunciado}</p>\n'
            f'      <ol class="procedimiento">\n{lis}      </ol>\n'
            f'      <p>Respuesta: {respuesta}</p>\n'
            '    </div>\n')


# ------------------------------------------------------------------
# SEPARATA — esqueleto reducido de nueve apartados
# ------------------------------------------------------------------
def separata_body(intro, proposito, desarrollo, fig1, cuadro1, cuadro2,
                  peru_piura, ejercicios, sintesis, glosario, biblio):
    b = ['  <section class="parte parte-primera" id="parte1">\n']
    b.append('    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>\n')
    b.append('    <h3>1. Introducción</h3>\n')
    for p in intro:
        b.append(f'    <p>{p}</p>\n')
    b.append('    <h3>2. Propósito de aprendizaje</h3>\n')
    b.append('    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>\n')
    b.append('    <ul>\n')
    for it in proposito:
        b.append(f'      <li>{it}</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>3. Desarrollo del tema</h3>\n')
    for h4, paras in desarrollo:
        b.append(f'    <h4>{h4}</h4>\n')
        for p in paras:
            b.append(f'    <p>{p}</p>\n')
    b.append(fig1)
    b.append('\n')
    b.append(tabla_datos(cuadro1[0], cuadro1[1], cuadro1[3], cuadro1[2]))
    b.append('    <h3>4. Clasificaciones y características</h3>\n')
    b.append('    <p>El siguiente cuadro resume la distinción central del tema para repasar y comparar.</p>\n')
    b.append(tabla_datos(cuadro2[0], cuadro2[1], cuadro2[3], cuadro2[2]))
    b.append('    <h3>5. Aplicaciones al Perú y a Piura</h3>\n')
    for p in peru_piura:
        b.append(f'    <p>{p}</p>\n')
    b.append('    <h3>6. Ejercicios resueltos</h3>\n')
    for e in ejercicios:
        b.append(e)
    b.append('    <h3>7. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    for it in sintesis:
        b.append(f'      <li>{it}</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>8. Glosario de términos importantes</h3>\n')
    b.append(tabla_datos("Glosario del tema", ["Término", "Definición"], glosario, [28, 72]))
    b.append('    <h3>9. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    for li in biblio:
        b.append(f'      <li>{li}</li>\n')
    b.append('    </ul>\n')
    b.append('    <p>Los ejemplos numéricos de esta separata son ilustrativos (datos hipotéticos de estudio) y no corresponden a estadísticas oficiales.</p>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# CUESTIONARIO — tres bloques y zona docente
# ------------------------------------------------------------------
SOL_JUST_A = {
    "A": "La alternativa A reproduce la definición o el dato estudiado; las demás alteran el concepto o lo mezclan con otro del tema.",
    "B": "La alternativa B corresponde a la definición o al dato estudiado; las otras opciones mezclan conceptos del tema.",
    "C": "La alternativa C expresa la idea correcta del apartado correspondiente de la separata.",
    "D": "La alternativa D es la única que respeta el orden y el criterio estudiados en el tema.",
}


def cue_bloque_b(filas):
    rows = ""
    for i, (txt, _) in enumerate(filas, 1):
        rows += f'<tr><td>{i}</td><td>{txt}</td><td></td></tr>'
    return ('    <h3>Bloque B. Verdadero o falso (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> escribe V si el enunciado es verdadero o F si es falso.</p>\n'
            '    <table class="datos">\n'
            '      <tr><th style="width:8%;">N.º</th><th>Enunciado</th><th style="width:14%;">V / F</th></tr>\n'
            f'      {rows}\n'
            '    </table>\n')


def cue_bloque_c(items):
    ps = "\n      ".join(f'<p><strong>{i}.</strong> {t.replace("[L]", LINEA())}</p>'
                         for i, t in enumerate(items, 1))
    return ('    <h3>Bloque C. Completa los enunciados (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> completa los espacios en blanco con el término correcto. Se aceptan sinónimos conceptualmente correctos.</p>\n'
            '    <div class="item-pregunta">\n      ' + ps + '\n      \n    </div>\n')


def sol_cuest_rows(cue_a, filas_b, just_b, items_c, just_c):
    """Arma las 22 filas del solucionario del cuestionario (A-1..A-10, B-1..B-6, C-1..C-6)."""
    rows = []
    for i, (q, a, b, c, d, k) in enumerate(cue_a, 1):
        just = {"A": a, "B": b, "C": c, "D": d}[k]
        rows.append((f"A-{i}", k, f"La correcta es «{just}». {SOL_JUST_A[k]}"))
    for i, (txt, _) in enumerate(filas_b, 1):
        rows.append((f"B-{i}", just_b[i][0], just_b[i][1]))
    for i in range(1, len(items_c) + 1):
        rows.append((f"C-{i}", just_c[i][0], just_c[i][1]))
    return rows


def cuestionario_body(cue_a, filas_b, items_c, rows_sol, obs,
                      dist_practicas):
    dist = dist_letras([x[5] for x in cue_a])
    items_a = ""
    for i, (q, a, b, c, d, k) in enumerate(cue_a, 1):
        items_a += OM(i, q, [a, b, c, d])
    filas = "".join(f'<tr><td>{i}</td><td>{r}</td><td>{j}</td></tr>' for i, r, j in rows_sol)
    filas_claves = ""
    for nombre, dd, total in (("Cuestionario de estudio (bloque A)", dist, "10"),
                              ("Práctica A", dist_practicas["A"], "10"),
                              ("Práctica B", dist_practicas["B"], "10"),
                              ("Práctica C", dist_practicas["C"], "10")):
        filas_claves += (f'      <tr><td>{nombre}</td><td>{dd["A"]}</td><td>{dd["B"]}</td>'
                         f'<td>{dd["C"]}</td><td>{dd["D"]}</td><td>{total}</td></tr>\n')
    b = []
    b.append('  <section class="parte" id="parte2">\n')
    b.append('    <h2 class="parte-titulo">CUESTIONARIO DE ESTUDIO</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Material de estudio.</strong> El cuestionario contiene <strong>22 preguntas</strong> organizadas en tres bloques: marcar la alternativa correcta (bloque A), verdadero o falso (bloque B) y completar enunciados (bloque C). <strong>No se califica sobre 20</strong>: sirve para repasar la separata antes de las prácticas calificadas. Las respuestas y sus explicaciones están en la zona docente de este mismo archivo.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>Bloque A. Marca la alternativa correcta (10 preguntas)</h3>\n')
    b.append('    <p><em>Instrucciones:</em> marca con un círculo la alternativa correcta. Todas las alternativas son plausibles: lee con cuidado antes de responder.</p>\n')
    b.append(items_a)
    b.append(cue_bloque_b(filas_b))
    b.append(cue_bloque_c(items_c))
    b.append('  </section>\n\n')
    b.append('<section class="parte zona-docente" id="docente">\n')
    b.append('    <div class="banner-docente">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>\n')
    b.append('    Esta sección contiene el solucionario del cuestionario de estudio, con explicaciones que permiten comprobar por qué cada respuesta es correcta; se admite toda respuesta equivalente que mantenga el significado económico correcto. Incluye además el registro global de distribución de claves y observaciones para el docente sobre la aplicación de las prácticas calificadas del tema (practica_A.html, practica_B.html y practica_C.html).\n')
    b.append('\n    <h3>A. Solucionario del cuestionario de estudio</h3>\n')
    b.append('    <table class="datos" id="sol-cuest">\n')
    b.append('      <caption>Solucionario del cuestionario — 22 preguntas</caption>\n')
    b.append('      <tr><th style="width:12%;">Ítem</th><th style="width:30%;">Respuesta</th><th>Justificación</th></tr>\n')
    b.append('      ' + filas + '\n')
    b.append('    </table>\n')
    b.append('\n    <h3>B. Registro de distribución de claves (control de patrones)</h3>\n')
    b.append('    <table class="datos" id="claves">\n')
    b.append('      <tr><th>Prueba</th><th>Claves en A</th><th>Claves en B</th><th>Claves en C</th><th>Claves en D</th><th>Total de preguntas OM</th></tr>\n')
    b.append(filas_claves)
    b.append('    </table>\n')
    b.append('\n    <h3>C. Observaciones para el docente</h3>\n')
    b.append('    <p>' + obs + '</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist


# ------------------------------------------------------------------
# PRÁCTICAS — solo marcar, V o F y completar (20 preguntas, 1 punto cada una)
# ------------------------------------------------------------------
TIPOS_POND = ([("Marca la alternativa correcta", "1")] * 10
              + [("V o F", "1")] * 6
              + [("Completar enunciado", "1")] * 4)


def pond_table(letra):
    filas = ""
    for i, (tipo, pts) in enumerate(TIPOS_POND, 1):
        filas += f'<tr><td>{i}</td><td>{tipo}</td><td>{pts}</td></tr>\n'
    return (f'    <table class="datos" id="pond-{letra}">\n'
            f'      <caption>Tabla de ponderación — Práctica {letra} (suma exacta: 20 puntos)</caption>\n'
            '      <tr><th style="width:16%;">Pregunta</th><th>Tipo</th><th style="width:20%;">Puntaje</th></tr>\n'
            f'      {filas}'
            '      <tr class="total"><td colspan="2">Total</td><td>20</td></tr>\n'
            '    </table>\n')


def practica_body(letra, items_html, pond_html):
    n = ID_SECCION[letra]
    b = [f'<section class="parte" id="parte{n}">\n']
    b.append(f'    <h2 class="parte-titulo">PRÁCTICA CALIFICADA {letra}</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Valor: 20 puntos.</strong> La prueba contiene 20 preguntas y cada una vale 1 punto. Formatos: marca la alternativa correcta (preguntas 1 a 10), escribe V o F en el paréntesis (preguntas 11 a 16) y completa los enunciados (preguntas 17 a 20). Lee con atención antes de responder.</p>\n')
    b.append('    </div>\n')
    b.append('    <table class="datos-practica">\n')
    b.append('      <tr><td class="etiqueta">Apellidos y nombres</td><td>______________________________________________</td></tr>\n')
    b.append(f'      <tr><td class="etiqueta">Grado y sección</td><td>{ed_share.GRADO_CORTO} ________ — Fecha: ______________</td></tr>\n')
    b.append('      <tr><td class="etiqueta">Nota</td><td><strong>__________ / 20</strong></td></tr>\n')
    b.append('    </table>\n')
    b.append(items_html)
    b.append(pond_html)
    b.append('  </section>\n')
    return "".join(b)


def OM1(num, enunciado, alts):
    """Pregunta de práctica: marcar la alternativa correcta (1 punto)."""
    enc = f'<p><strong>{num}.</strong> <span class="puntaje">(1 pt.)</span> {enunciado}</p>'
    lis = "\n".join(f'        <li>{letra}) {texto}</li>'
                    for letra, texto in zip("ABCD", alts))
    return (f'    <div class="item-pregunta">\n      {enc}\n'
            f'      <ul class="alternativas">\n{lis}\n      </ul>\n    </div>\n')


def VF(num, enunciado):
    """Pregunta de práctica: V o F en el paréntesis (1 punto)."""
    return ('    <div class="item-pregunta">\n'
            f'      <p><strong>{num}.</strong> <span class="puntaje">(1 pt.)</span> '
            f'«{enunciado}» (&nbsp;&nbsp;&nbsp;)</p>\n    </div>\n')


def CP(num, texto):
    """Pregunta de práctica: completar enunciado (1 punto). El texto usa [L] como marcador de cada espacio."""
    cuerpo = texto.replace("[L]", LINEA())
    return ('    <div class="item-pregunta">\n'
            f'      <p><strong>{num}.</strong> <span class="puntaje">(1 pt.)</span> {cuerpo}</p>\n'
            '    </div>\n')


def zona_docente_practica(letra, sol_rows):
    filas = "".join(f'<tr><td>{i}</td><td>{r}</td><td>{j}</td></tr>'
                    for i, (r, j) in enumerate(sol_rows, 1))
    b = ['<section class="parte zona-docente" id="docente">\n']
    b.append('    <div class="banner-docente">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>\n')
    b.append('    Esta sección contiene el solucionario de esta práctica calificada, con explicaciones que permiten comprobar por qué cada respuesta es correcta; se admite toda respuesta equivalente que mantenga el significado económico correcto. No se presenta únicamente una lista de letras.\n')
    b.append(f'\n    <h3>Solucionario de la Práctica {letra}</h3>\n')
    b.append(f'    <table class="datos" id="sol-{letra}">\n')
    b.append(f'      <caption>Solucionario — Práctica {letra} (20 preguntas)</caption>\n')
    b.append('      <tr><th style="width:12%;">Ítem</th><th style="width:30%;">Respuesta</th><th>Justificación</th></tr>\n')
    b.append('      ' + filas + '\n')
    b.append('    </table>\n')
    b.append('\n    <p>Registro global de distribución de claves de todas las pruebas del tema (cuestionario de estudio y prácticas A, B y C): ver cuestionario.html, zona docente.</p>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# ENSAMBLAJE DE LOS CINCO ARCHIVOS (apuntes se conservan) CON COMPROBACIONES
# ------------------------------------------------------------------
def ensamblar_tema(num, nombre, carpeta, separata_fn, cuestionario_fn, practicas):
    """practicas: lista de (items_html, sol_rows) para A, B y C.
    El formato reducido no regenera apuntes_pizarra.html."""
    from ed_share import escribir
    errores = []
    cue_body, dist = cuestionario_fn()
    if sum(dist.values()) != 10 or any(v < 2 or v > 3 for v in dist.values()):
        errores.append(f"cuestionario: distribución de claves {dist}")

    cuerpos = {}
    cuerpos["separata.html"] = doc_html(num, nombre, DOC_SEP, SUB_SEP, separata_fn())
    cuerpos["cuestionario.html"] = doc_html(num, nombre, DOC_CUE, SUB_CUE, cue_body)

    practica_dists = {}
    for letra, (items, sol) in zip(("A", "B", "C"), practicas):
        cuerpo = practica_body(letra, items, pond_table(letra))
        zona = zona_docente_practica(letra, sol)
        cuerpos[f"practica_{letra}.html"] = doc_html(num, nombre, DOC_PRA[letra],
                                                     SUB_PRA[letra], cuerpo + "\n" + zona)
        keys = [s[0] for s in sol[:10]]
        d = dist_letras(keys)
        practica_dists[letra] = d
        if sum(d.values()) != 10 or any(v < 2 or v > 3 for v in d.values()):
            errores.append(f"practica_{letra}: claves OM {d}")
        if len(sol) != 20:
            errores.append(f"practica_{letra}: solucionario {len(sol)} filas")
        vf = [s[0] for s in sol[10:16]]
        if sorted(vf) != ["F", "F", "F", "V", "V", "V"]:
            errores.append(f"practica_{letra}: V/F {vf} (deben ser 3V y 3F)")

    import re
    cue = cuerpos["cuestionario.html"]
    if len(re.findall(r'<ul class="alternativas">', cue)) != 10:
        errores.append("cuestionario: listas OM != 10")
    msc = re.search(r'id="sol-cuest".*?</table>', cue, re.S)
    nfilas = len(re.findall(r"<tr><td>([^<]*)</td>", msc.group(0))) if msc else 0
    if nfilas != 22:
        errores.append(f"cuestionario: sol-cuest {nfilas} filas (esperadas 22)")
    # coherencia de la tabla de claves con las prácticas realmente generadas
    mcl = re.search(r'id="claves".*?</table>', cue, re.S)
    if mcl:
        filas_tabla = re.findall(r"<tr><td>([^<]*)</td>((?:<td>[^<]*</td>)+)</tr>", mcl.group(0))
        for nombre, resto in filas_tabla:
            vals = re.findall(r"<td>([^<]*)</td>", resto)
            got = {L: int(vals[i]) for i, L in enumerate("ABCD")}
            if "Práctica" in nombre:
                letra = nombre.replace("Práctica", "").strip()
                if letra in practica_dists and got != practica_dists[letra]:
                    errores.append(f"cuestionario: tabla de claves declara {letra}: {got} (real {practica_dists[letra]})")
    else:
        errores.append("cuestionario: falta tabla de claves")

    sep = cuerpos["separata.html"]
    h3s = re.findall(r"<h3>(\d+)\. ", sep)
    if h3s != [str(i) for i in range(1, 10)]:
        errores.append(f"separata: apartados {h3s}")
    if len(re.findall(r'<div class="ejercicio">', sep)) != 2:
        errores.append("separata: ejercicios != 2")
    if len(re.findall(r"<caption>Cuadro comparativo", sep)) != 2:
        errores.append("separata: cuadros comparativos != 2")
    if sep.count("<svg") < 1:
        errores.append("separata: falta el esquema SVG")
    for letra, (items, sol) in zip(("A", "B", "C"), practicas):
        if len(re.findall(r'class="item-pregunta"', items)) != 20:
            errores.append(f"practica_{letra}: items != 20")
        if len(re.findall(r'<ul class="alternativas">', items)) != 10:
            errores.append(f"practica_{letra}: listas OM != 10")

    for nombre_arch, html in cuerpos.items():
        comprobar_prohibidos(html, nombre_arch)

    if errores:
        for e in errores:
            print(" - " + e)
        raise SystemExit("COMPROBACIONES INTERNAS FALLIDAS")

    resumen = escribir(carpeta, cuerpos)
    for k, v in resumen.items():
        print(f"{k}: {v} bytes")
    print(f"Tema {num} de 1.º revisado (formato reducido).")
