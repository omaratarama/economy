#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Esqueletos compartidos de 3.º de secundaria (estructura de seis archivos,
formato clonado del tema 10 de 1.º y de los temas verificados de 2.º). Cada
tema solo aporta contenido: separata, cuestionario, prácticas y apuntes se
ensamblan aquí con las mismas comprobaciones internas de los temas publicados."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
import generar_tema11b as base
import ed_2do_tpl as tpl2          # fija primero los valores por defecto de 2.º
base.GRADO_CORTO = "3.º"
ed_share.GRADO = "3.º de secundaria"
ed_share.GRADO_CORTO = "3.º"
ed_share.BASE_SALIDA = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/3RO_SECUNDARIA"

from ed_2do_tpl import (tabla_datos, ejercicio_res, separata_body,
                        cue_bloque_b, cue_bloque_c, cue_bloque_d, cue_bloque_e,
                        cue_bloque_f, sol_cuest_rows, cuestionario_body,
                        pond_table, rel_tabla, apuntes_body, practica_body,
                        zona_docente_practica, VF)
from generar_tema11b import practica_body as _pb, zona_docente_practica as _zdp
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_SEP, DOC_CUE, DOC_PRA, DOC_APU,
                      SUB_SEP, SUB_CUE, SUB_PRA, SUB_APU)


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
    print(f"Tema {num} de 3.º generado.")
