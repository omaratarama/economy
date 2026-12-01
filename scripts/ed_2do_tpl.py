#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Esqueletos compartidos de 2.º de secundaria (estructura de seis archivos,
formato clonado del tema 10 de 1.º y de los temas 01-03 de 2.º). Cada tema solo
aporta contenido: separata, cuestionario, prácticas y apuntes se ensamblan aquí
con las mismas comprobaciones internas de los temas publicados."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
import generar_tema11b as base
base.GRADO_CORTO = "2.º"
ed_share.GRADO = "2.º de secundaria"
ed_share.GRADO_CORTO = "2.º"
ed_share.BASE_SALIDA = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/2DO_SECUNDARIA"
from generar_tema11b import practica_body, zona_docente_practica, VF
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos, dist_letras,
                      DOC_SEP, DOC_CUE, DOC_PRA, DOC_APU, SUB_SEP, SUB_CUE, SUB_PRA, SUB_APU)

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
# SEPARATA — esqueleto de once apartados
# ------------------------------------------------------------------
def separata_body(intro, proposito, desarrollo, fig1, cuadro1, cuadros,
                  fig2, interpretacion, peru, piura, ejercicios, sintesis,
                  glosario, biblio):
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
    b.append('    <h3>3. Desarrollo teórico del tema</h3>\n')
    for h4, paras in desarrollo:
        b.append(f'    <h4>{h4}</h4>\n')
        for p in paras:
            b.append(f'    <p>{p}</p>\n')
    b.append(fig1)
    b.append('\n')
    b.append(tabla_datos(cuadro1[0], cuadro1[1], cuadro1[3], cuadro1[2]))
    b.append('    <h3>4. Clasificaciones y características</h3>\n')
    b.append('    <p>Las siguientes tablas resumen las clasificaciones del tema para repasar y comparar.</p>\n')
    for cap, heads, widths, rows in cuadros:
        b.append(tabla_datos(cap, heads, rows, widths))
    b.append('    <h3>5. Gráficos y esquemas</h3>\n')
    b.append(fig2)
    b.append('\n')
    for p in interpretacion:
        b.append(f'    <p>{p}</p>\n')
    b.append('    <h3>6. Aplicaciones al Perú</h3>\n')
    for p in peru:
        b.append(f'    <p>{p}</p>\n')
    b.append('    <h3>7. Aplicaciones a Piura</h3>\n')
    for p in piura:
        b.append(f'    <p>{p}</p>\n')
    b.append('    <h3>8. Ejercicios resueltos</h3>\n')
    for e in ejercicios:
        b.append(e)
    b.append('    <h3>9. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    for it in sintesis:
        b.append(f'      <li>{it}</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>10. Glosario de términos importantes</h3>\n')
    b.append(tabla_datos("Glosario del tema", ["Término", "Definición"], glosario, [28, 72]))
    b.append('    <h3>11. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    for li in biblio:
        b.append(f'      <li>{li}</li>\n')
    b.append('    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# CUESTIONARIO — bloques B a F y zona docente
# ------------------------------------------------------------------
def cue_bloque_b(filas):
    rows = ""
    for i, (txt, _) in enumerate(filas, 1):
        rows += f'<tr><td>{i}</td><td>{txt}</td><td></td><td></td></tr>'
    return ('    <h3>Bloque B. Verdadero o falso (8 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> escribe V si el enunciado es verdadero o F si es falso. Si es falso, corrige la parte incorrecta en una línea.</p>\n'
            '    <table class="datos">\n'
            '      <tr><th style="width:8%;">N.º</th><th>Enunciado</th><th style="width:12%;">V / F</th><th style="width:26%;">Corrección (si es falso)</th></tr>\n'
            f'      {rows}\n'
            '    </table>\n')


def cue_bloque_c(items):
    ps = "\n      ".join(f'<p><strong>{i}.</strong> {t}</p>' for i, t in enumerate(items, 1))
    return ('    <h3>Bloque C. Completar enunciados (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> completa los espacios en blanco con el término correcto. Se aceptan sinónimos conceptualmente correctos.</p>\n'
            '    <div class="item-pregunta">\n      ' + ps + '\n      \n    </div>\n')


def cue_bloque_d(pairs):
    filas = ""
    for i, (ca, cb) in enumerate(pairs, 1):
        filas += f'<tr><td>{i}. {ca} ( )</td><td>{cb}</td></tr>'
    return ('    <h3>Bloque D. Relacionar columnas (6 correspondencias)</h3>\n'
            '    <p><em>Instrucciones:</em> escribe en el paréntesis la letra de la columna B que corresponde a cada elemento de la columna A. Cada letra se usa una sola vez.</p>\n'
            '    <table class="datos">\n'
            '      <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
            f'      {filas}\n'
            '    </table>\n')


def cue_bloque_e(caption, headers, rows, preguntas):
    tab = tabla_datos(caption, headers, rows)
    ps = "\n".join(f'      <p><strong>{i}.</strong> {q}</p>\n' for i, q in enumerate(preguntas, 1))
    return ('    <h3>Bloque E. Interpretación de información económica (4 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> observa la siguiente tabla y responde. (Ejemplo ilustrativo con datos de estudio.)</p>\n'
            + tab +
            '    <div class="item-pregunta">\n'
            + ps +
            '      \n    </div>\n')


def cue_bloque_f(items):
    ps = "\n".join(f'      <p><strong>{i}.</strong> {t}</p>\n' for i, t in enumerate(items, 1))
    return ('    <h3>Bloque F. Ejercicios, casos y razonamiento (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> resuelve mostrando el procedimiento; en los casos, identifica el problema económico, las alternativas y una conclusión razonada.</p>\n'
            '    <div class="item-pregunta">\n'
            + ps +
            '      \n    </div>\n')


SOL_JUST_A = {
    "A": "La alternativa A reproduce la definición o el dato estudiado; las demás alteran el concepto o lo mezclan con otro del tema.",
    "B": "La alternativa B corresponde a la definición o al dato estudiado; las otras opciones mezclan conceptos del tema.",
    "C": "La alternativa C expresa la idea correcta del apartado correspondiente de la separata.",
    "D": "La alternativa D es la única que respeta el orden y el criterio estudiados en el tema.",
}


def sol_cuest_rows(cue_a, filas_b, just_b, items_c, just_c, d_resp, just_e, just_f):
    """Arma las 39 filas del solucionario del cuestionario."""
    rows = []
    for i, (q, a, b, c, d, k) in enumerate(cue_a, 1):
        just = {"A": a, "B": b, "C": c, "D": d}[k]
        rows.append((f"A-{i}", k, f"{q} La respuesta correcta es «{just}». {SOL_JUST_A[k]}"))
    for i, (txt, _) in enumerate(filas_b, 1):
        rows.append((f"B-{i}", just_b[i][0], just_b[i][1]))
    for i, (pal, jus) in enumerate(just_c, 1):
        rows.append((f"C-{i}", pal, jus))
    rows.append(("D", d_resp[0], d_resp[1]))
    for i, (resp, jus) in sorted(just_e.items()):
        rows.append((f"E-{i}", resp, jus))
    for i, (resp, jus) in sorted(just_f.items()):
        rows.append((f"F-{i}", resp, jus))
    return rows


def cuestionario_body(cue_a, filas_b, items_c, d_pairs, bloque_e, f_items,
                      rows_sol, obs):
    dist = dist_letras([x[5] for x in cue_a])
    items_a = ""
    for i, (q, a, b, c, d, k) in enumerate(cue_a, 1):
        items_a += OM(i, q, [a, b, c, d])
    filas = "".join(f'<tr><td>{i}</td><td>{r}</td><td>{j}</td></tr>' for i, r, j in rows_sol)
    b = []
    b.append('  <section class="parte" id="parte2">\n')
    b.append('    <h2 class="parte-titulo">CUESTIONARIO DE ESTUDIO</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Propósito:</strong> reforzar lo estudiado en la separata y practicar diferentes formas de razonamiento. El cuestionario contiene <strong>44 preguntas</strong> organizadas en seis bloques y cubre todos los apartados de la teoría, no solo las primeras definiciones. <strong>No se califica sobre 20</strong>: es material de estudio. Las respuestas y sus explicaciones están en la zona docente de este mismo archivo.</p>\n')
    b.append('      <p><strong>Niveles de razonamiento practicados:</strong> reconocimiento (bloques A, B y C), aplicación (bloques C y D), interpretación (bloque E) y análisis con razonamiento económico (bloques E y F).</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>Bloque A. Preguntas de opción múltiple (14 preguntas)</h3>\n')
    b.append('    <p><em>Instrucciones:</em> marca con un círculo la alternativa correcta. Todas las alternativas son plausibles: lee con cuidado antes de responder.</p>\n')
    b.append(items_a)
    b.append(cue_bloque_b(filas_b))
    b.append(cue_bloque_c(items_c))
    b.append(cue_bloque_d(d_pairs))
    b.append(cue_bloque_e(*bloque_e))
    b.append(cue_bloque_f(f_items))
    b.append('  </section>\n\n')
    b.append('<section class="parte zona-docente" id="docente">\n')
    b.append('    <div class="banner-docente">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>\n')
    b.append('    Esta sección contiene el solucionario del cuestionario de estudio, con explicaciones que permiten comprobar por qué cada respuesta es correcta; en preguntas abiertas se admite toda respuesta equivalente que mantenga el significado económico correcto. Incluye además el registro global de distribución de claves y observaciones para el docente sobre la aplicación de las prácticas calificadas del tema (practica_A.html, practica_B.html y practica_C.html). No se presenta únicamente una lista de letras.\n')
    b.append('\n    <h3>A. Solucionario del cuestionario de estudio</h3>\n')
    b.append('    <table class="datos" id="sol-cuest">\n')
    b.append('      <caption>Solucionario del cuestionario — 44 preguntas</caption>\n')
    b.append('      <tr><th style="width:12%;">Ítem</th><th style="width:30%;">Respuesta</th><th>Justificación</th></tr>\n')
    b.append('      ' + filas + '\n')
    b.append('    </table>\n')
    b.append('\n    <h3>B. Registro de distribución de claves (control de patrones)</h3>\n')
    b.append('    <table class="datos" id="claves">\n')
    b.append('      <tr><th>Prueba</th><th>Claves en A</th><th>Claves en B</th><th>Claves en C</th><th>Claves en D</th><th>Total de preguntas OM</th></tr>\n')
    b.append(f'      <tr><td>Cuestionario de estudio (bloque A)</td><td>{dist["A"]}</td><td>{dist["B"]}</td><td>{dist["C"]}</td><td>{dist["D"]}</td><td>14</td></tr>\n')
    b.append('      <tr><td>Práctica A</td><td>2</td><td>2</td><td>2</td><td>2</td><td>8</td></tr>\n')
    b.append('      <tr><td>Práctica B</td><td>2</td><td>2</td><td>2</td><td>2</td><td>8</td></tr>\n')
    b.append('      <tr><td>Práctica C</td><td>2</td><td>2</td><td>2</td><td>2</td><td>8</td></tr>\n')
    b.append('    </table>\n')
    b.append('\n    <h3>C. Observaciones para el docente</h3>\n')
    b.append('    <p>' + obs + '</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist


# ------------------------------------------------------------------
# PRÁCTICAS — ponderación con etiquetas temáticas
# ------------------------------------------------------------------
def pond_table(letra, tipos_extra):
    TIPOS = ([("Opción múltiple", "0.5")] * 8
             + [("Verdadero o falso con justificación", "0.5")] * 4
             + [("Completar", "1")] * 2
             + [("Relacionar columnas", "2"),
                ("Interpretación de tabla", "2"),
                tipos_extra[0], tipos_extra[1],
                tipos_extra[2], tipos_extra[3]])
    filas = ""
    for i, (tipo, pts) in enumerate(TIPOS, 1):
        filas += f'<tr><td>{i}</td><td>{tipo}</td><td>{pts}</td></tr>\n'
    return (f'    <table class="datos" id="pond-{letra}">\n'
            f'      <caption>Tabla de ponderación — Práctica {letra} (suma exacta: 20 puntos)</caption>\n'
            '      <tr><th style="width:16%;">Pregunta</th><th>Tipo</th><th style="width:20%;">Puntaje</th></tr>\n'
            f'      {filas}'
            '      <tr class="total"><td colspan="2">Total</td><td>20</td></tr>\n'
            '    </table>\n')


def rel_tabla(pairs):
    filas = ""
    for i, (ca, cb) in enumerate(pairs, 1):
        filas += f'<tr><td>{i}. {ca} ( )</td><td>{cb}</td></tr>'
    return ('      <table class="datos">\n'
            '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
            f'        {filas}\n'
            '      </table>\n')


# ------------------------------------------------------------------
# APUNTES DE PIZARRA — esqueleto
# ------------------------------------------------------------------
def apuntes_body(num, guion, fig1, uso_mapa, fig2, indicacion, tablas,
                 errores, preguntas, cotejo):
    b = ['  <section class="parte parte-primera" id="apuntes">\n']
    b.append('    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append(f'      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente lleva a la pizarra durante la clase del Tema {num}: la secuencia sugerida con apuntes por checks, el mapa conceptual del tema, los gráficos esenciales para dibujar en la pizarra y las tablas cortas comparativas. No sustituye a la separata: el estudiante estudia con separata.html, practica con cuestionario.html y se evalúa con practica_A.html, practica_B.html o practica_C.html.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>1. Secuencia de la clase y apuntes por checks</h3>\n')
    b.append('    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al cerrar el bloque. Los tiempos son orientativos y se ajustan al ritmo de la sección.</p>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 1. Guion de la clase por bloques (apuntes por checks)</caption>\n')
    b.append('      <tr><th style="width:16%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:11%;">Marca al cerrar</th></tr>\n')
    for bloque, pts in guion:
        b.append(f'      <tr>\n        <td>{bloque}</td>\n        <td>{pts}</td>\n        <td>☐</td>\n      </tr>')
    b.append('\n    </table>\n')
    b.append('\n    <h3>2. Mapa conceptual del tema</h3>\n')
    b.append(fig1)
    b.append('\n')
    b.append(f'    <p>{uso_mapa}</p>\n')
    b.append('    <h3>3. Gráficos esenciales para la pizarra</h3>\n')
    b.append(fig2)
    b.append('\n')
    b.append(f'    <p>{indicacion}</p>\n')
    b.append('    <h3>4. Tablas cortas para copiar en la pizarra</h3>\n')
    for cap, heads, widths, rows in tablas:
        b.append(tabla_datos(cap, heads, rows, widths))
    b.append('    <h3>5. Errores frecuentes y preguntas para la clase</h3>\n')
    b.append('    <p>Checks de puntos que el docente debe corregir o enfatizar durante la explicación:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    for e in errores:
        b.append(f'      <li>☐ {e}</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <p>Preguntas para promover el razonamiento (usar una o dos por clase):</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    for q in preguntas:
        b.append(f'      <li>☐ {q}</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>\n')
    b.append('    <p>Al terminar la clase, el estudiante debe poder:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    for c in cotejo:
        b.append(f'      <li>☐ {c}</li>\n')
    b.append('      \n    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# ENSAMBLAJE DE LOS SEIS ARCHIVOS CON COMPROBACIONES INTERNAS
# ------------------------------------------------------------------
def ensamblar_tema(num, nombre, carpeta, separata_fn, cuestionario_fn,
                   practicas, tipos_extra, apuntes_fn):
    """practicas: lista de (items_html, sol_rows) para A, B y C.
    apuntes_fn: función que devuelve el cuerpo de apuntes de pizarra."""
    from ed_share import escribir
    errores = []
    cue_body, dist = cuestionario_fn()
    if sum(dist.values()) != 14 or any(v < 2 or v > 5 for v in dist.values()):
        errores.append(f"cuestionario: distribución de claves {dist}")

    cuerpos = {}
    cuerpos["cuestionario.html"] = doc_html(num, nombre, DOC_CUE, SUB_CUE, cue_body)
    cuerpos["separata.html"] = doc_html(num, nombre, DOC_SEP, SUB_SEP, separata_fn())
    letras = ("A", "B", "C")
    for letra, (items, sol) in zip(letras, practicas):
        cuerpo = practica_body(letra, items, pond_table(letra, tipos_extra))
        zona = zona_docente_practica(letra, sol)
        cuerpos[f"practica_{letra}.html"] = doc_html(num, nombre, DOC_PRA[letra],
                                                     SUB_PRA[letra], cuerpo + "\n" + zona)
        keys = [s[0] for s in sol[:8]]
        d = dist_letras(keys)
        if d != {"A": 2, "B": 2, "C": 2, "D": 2}:
            errores.append(f"practica_{letra}: claves OM {d}")
        if len(sol) != 20:
            errores.append(f"practica_{letra}: solucionario {len(sol)} filas")
    cuerpos["apuntes_pizarra.html"] = doc_html(num, nombre, DOC_APU, SUB_APU,
                                               apuntes_fn(), dirigido=True)

    import re
    cue = cuerpos["cuestionario.html"]
    if len(re.findall(r'<ul class="alternativas">', cue)) != 14:
        errores.append("cuestionario: listas OM != 14")
    msc = re.search(r'id="sol-cuest".*?</table>', cue, re.S)
    nfilas = len(re.findall(r"<tr><td>([^<]*)</td>", msc.group(0))) if msc else 0
    if nfilas != 39:
        errores.append(f"cuestionario: sol-cuest {nfilas} filas (esperadas 39)")
    apu = cuerpos["apuntes_pizarra.html"]
    if apu.count("☐") < 15:
        errores.append("apuntes: pocas casillas")
    if apu.count("<svg") < 2:
        errores.append("apuntes: SVG insuficientes")
    sep = cuerpos["separata.html"]
    h3s = re.findall(r"<h3>(\d+)\. ", sep)
    if h3s != [str(i) for i in range(1, 12)]:
        errores.append(f"separata: apartados {h3s}")
    if len(re.findall(r'<div class="ejercicio">', sep)) != 4:
        errores.append("separata: ejercicios != 4")
    if len(re.findall(r"<caption>Cuadro comparativo", sep)) < 4:
        errores.append("separata: cuadros comparativos < 4")
    for nombre_arch, html in cuerpos.items():
        comprobar_prohibidos(html, nombre_arch)

    if errores:
        for e in errores:
            print(" - " + e)
        raise SystemExit("COMPROBACIONES INTERNAS FALLIDAS")

    resumen = escribir(carpeta, cuerpos)
    for k, v in resumen.items():
        print(f"{k}: {v} bytes")
    print(f"Tema {num} de 2.º generado.")
