#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenera las plantillas estándar de docs/plantillas/ al FORMATO REDUCIDO
(acuerdo del propietario, 2026-12-04): separata de nueve apartados, cuestionario
de 22 preguntas en tres bloques y práctica de 20 preguntas de 1 punto (marcar,
V o F y completar). Usa los mismos constructores que los temas de 1.º para
garantizar la estructura. Los marcadores entre comillas angulares («...») se
sustituyen al crear cada tema. plantilla_apuntes_pizarra.html no cambia."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ed_1ro_tpl import (separata_body, cuestionario_body, sol_cuest_rows,
                        ejercicio_res, practica_body, pond_table,
                        zona_docente_practica, OM1, VF, CP, doc_html)

DESTINO = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/docs/plantillas"

NN = "«NN»"
NOMBRE = "«Nombre del tema»"
CLAVES = ["B", "D", "B", "D", "D", "A", "C", "A", "B", "C"]  # A2 B3 C2 D3
DIST_PRA = {"A": {"A": 2, "B": 3, "C": 2, "D": 3},
            "B": {"A": 3, "B": 2, "C": 3, "D": 2},
            "C": {"A": 2, "B": 3, "C": 2, "D": 3}}

FIG1 = (
    '    <figure class="grafico">\n'
    '      <svg viewBox="0 0 860 320" width="100%" role="img" aria-label="Esquema del tema" xmlns="http://www.w3.org/2000/svg">\n'
    '        <rect x="10" y="10" width="840" height="300" fill="#f5f7fb" stroke="#94a3b8"/>\n'
    '        <text x="430" y="150" text-anchor="middle" font-size="20" fill="#334155">«Esquema del tema (SVG en línea)»</text>\n'
    '        <text x="430" y="185" text-anchor="middle" font-size="14" fill="#475569">«Reemplazar por el gráfico del tema, con etiquetas legibles»</text>\n'
    '      </svg>\n'
    '      <figcaption>«Figura 1. Título del esquema. Elaboración propia. Interpretación: explica en dos o tres oraciones qué muestra el esquema y cómo leerlo.»</figcaption>\n'
    '    </figure>\n'
)

SEP = dict(
    intro=["«Párrafo introductorio: presenta la idea central del tema y su importancia en la vida diaria, en dos a cuatro oraciones.»",
           "«Párrafo que anuncia qué estudia el material y cómo se conecta con los temas del curso.»"],
    fig1=FIG1,
    proposito=["«Primera capacidad que logrará el estudiante al estudiar el material.»",
               "«Segunda capacidad que logrará el estudiante.»",
               "«Tercera capacidad que logrará el estudiante.»",
               "«Cuarta capacidad que logrará el estudiante, con aplicación al Perú y a Piura.»"],
    desarrollo=[("«Título de la subsección 3.1»",
                 ["«Primer párrafo de la subsección: definiciones y datos esenciales, en dos a cuatro oraciones.»",
                  "«Segundo párrafo de la subsección: ejemplos y reglas prácticas, en dos a cuatro oraciones.»"]),
                ("«Título de la subsección 3.2»",
                 ["«Primer párrafo de la subsección 3.2.»",
                  "«Segundo párrafo de la subsección 3.2.»"]),
                ("«Título de la subsección 3.3»",
                 ["«Primer párrafo de la subsección 3.3.»",
                  "«Segundo párrafo de la subsección 3.3.»"])],
    cuadro1=("Cuadro comparativo 1. «Título del primer cuadro»",
             ["Criterio", "«Concepto A»", "«Concepto B»"], [20, 40, 40],
             [("«Criterio 1»", "«Descripción breve del concepto A»", "«Descripción breve del concepto B»"),
              ("«Criterio 2»", "«Descripción breve del concepto A»", "«Descripción breve del concepto B»"),
              ("«Ejemplos»", "«Ejemplos del concepto A»", "«Ejemplos del concepto B»")]),
    cuadro2=("Cuadro comparativo 2. «Título del segundo cuadro»",
             ["Criterio", "«Concepto A»", "«Concepto B»"], [20, 40, 40],
             [("«Criterio 1»", "«Descripción breve del concepto A»", "«Descripción breve del concepto B»"),
              ("«Criterio 2»", "«Descripción breve del concepto A»", "«Descripción breve del concepto B»"),
              ("«Ejemplos»", "«Ejemplos del concepto A»", "«Ejemplos del concepto B»")]),
    peru_piura=["«Párrafo de aplicación al Perú: un caso nacional concreto y verificable del tema.»",
                "«Párrafo de aplicación a la región Piura: un caso local concreto (producción, comercio o servicios de la región).»"],
    ejercicios=[ejercicio_res(1, "«Título del primer ejercicio»",
                              "«Enunciado del ejercicio resuelto, con datos hipotéticos marcados como ilustrativos.»",
                              ["«Paso 1: identificar los datos.»",
                               "«Paso 2: aplicar el concepto del tema.»",
                               "«Paso 3: redactar el resultado.»"],
                              "«Respuesta final del ejercicio.»"),
                ejercicio_res(2, "«Título del segundo ejercicio»",
                              "«Enunciado del segundo ejercicio resuelto.»",
                              ["«Paso 1: recordar la regla.»",
                               "«Paso 2: evaluar cada caso.»",
                               "«Paso 3: concluir.»"],
                              "«Respuesta final del ejercicio.»")],
    sintesis=["«Primera idea fundamental del tema.»",
              "«Segunda idea fundamental del tema.»",
              "«Tercera idea fundamental del tema.»",
              "«Cuarta idea fundamental del tema.»",
              "«Quinta idea fundamental del tema.»"],
    glosario=[(f"«Término {i}»", f"«Definición breve del término {i}.»") for i in range(1, 11)],
    biblio=["«Referencia bibliográfica 1 en formato APA (verificada).»",
            "«Referencia bibliográfica 2 en formato APA (verificada).»",
            "«Referencia bibliográfica 3 en formato APA (verificada).»"],
)

CUE_A = [(f"«Enunciado de la pregunta {i} de marcar.»",
          "«Alternativa A.»", "«Alternativa B.»", "«Alternativa C.»", "«Alternativa D.»", CLAVES[i - 1])
         for i in range(1, 11)]

FILAS_B = [("«Enunciado para verdadero o falso 1.»", "V"),
           ("«Enunciado para verdadero o falso 2.»", "F"),
           ("«Enunciado para verdadero o falso 3.»", "F"),
           ("«Enunciado para verdadero o falso 4.»", "V"),
           ("«Enunciado para verdadero o falso 5.»", "V"),
           ("«Enunciado para verdadero o falso 6.»", "F")]

JUST_B = {i: ("«V»" if FILAS_B[i - 1][1] == "V" else "«F»", "«Justificación breve de por qué es verdadero o falso.»")
          for i in range(1, 7)}

ITEMS_C = [f"«Enunciado para completar {i}» [L] «continuación del enunciado.»" for i in range(1, 7)]

JUST_C = {i: ("«Respuesta esperada»", "«Justificación breve y sinónimos aceptados.»") for i in range(1, 7)}

OBS = "«Observaciones para el docente: aplicación sugerida de las prácticas calificadas A, B y C, y uso del cuestionario como preparación previa.»"

LISTA_OM = [(f"«Enunciado de la pregunta {i} de marcar.»",
       ["«Alternativa A.»", "«Alternativa B.»", "«Alternativa C.»", "«Alternativa D.»"],
       "«Clave»", "«Justificación de la clave.»") for i in range(1, 11)]
LISTA_VF = [(f"«Enunciado para verdadero o falso {i}.»", "V" if i % 2 else "F", "«Justificación breve.»")
      for i in range(1, 7)]
LISTA_CP = [(f"Completa: «enunciado para completar {i}» [L] «continuación».", "«Respuesta esperada»", "«Justificación breve.»")
      for i in range(1, 5)]


def _con_comentario_plantilla(html, titulo, doc_label):
    comentario = ("<!--\n"
                  "  ================================================================================\n"
                  "  PLANTILLA ESTÁNDAR DEL PROYECTO — " + doc_label + " (FORMATO REDUCIDO 2026-12-04)\n"
                  "  Proyecto: ECONOMÍA — SECUNDARIA PREUNIVERSITARIA\n"
                  "  Documento de referencia: docs/estandares_html.md, docs/estandares_de_evaluacion.md y README maestro.\n"
                  "  Estructura del tema: separata.html, cuestionario.html, practica_A.html,\n"
                  "  practica_B.html, practica_C.html y apuntes_pizarra.html\n"
                  "  (modificación de estructura autorizada por el propietario el 2026-12-01).\n"
                  "  Sustituir los marcadores entre comillas angulares («...») al crear cada tema.\n"
                  "  ================================================================================\n"
                  "-->")
    html = re.sub(r"<!--.*?-->", comentario, html, count=1, flags=re.S)
    html = re.sub(r"<title>.*?</title>", f"<title>PLANTILLA — Economía — {titulo}</title>", html, count=1, flags=re.S)
    return html


# --- plantilla_separata.html ---
sep_html = doc_html(NN, NOMBRE, "separata teórica (plantilla)", "Separata teórica del tema",
                    separata_body(**SEP))
sep_html = _con_comentario_plantilla(sep_html, "plantilla de separata", "PLANTILLA DE SEPARATA")

# --- plantilla_cuestionario.html ---
rows = sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C)
cue_body, _ = cuestionario_body(CUE_A, FILAS_B, ITEMS_C, rows, OBS, DIST_PRA)
cue_html = doc_html(NN, NOMBRE, "cuestionario de estudio (plantilla)", "Cuestionario de estudio del tema", cue_body)
cue_html = _con_comentario_plantilla(cue_html, "plantilla de cuestionario de estudio", "PLANTILLA DE CUESTIONARIO DE ESTUDIO")

# --- plantilla_practica.html ---
items = []
n = 1
for e, alts, k, j in LISTA_OM:
    items.append(OM1(n, e, alts)); n += 1
for e, r, j in LISTA_VF:
    items.append(VF(n, e)); n += 1
for t, r, j in LISTA_CP:
    items.append(CP(n, t)); n += 1
sol = [(k, j) for e, alts, k, j in LISTA_OM] + [(r, j) for e, r, j in LISTA_VF] + [(r, j) for t, r, j in LISTA_CP]
pra_html = doc_html(NN, NOMBRE, "práctica calificada (plantilla)", "Práctica calificada A (20 puntos)",
                    practica_body("A", "".join(items), pond_table("A")) + "\n" + zona_docente_practica("A", sol))
pra_html = _con_comentario_plantilla(pra_html, "plantilla de práctica calificada (A/B/C)", "PLANTILLA DE PRÁCTICA CALIFICADA (A/B/C)")

for nombre, contenido in (("plantilla_separata.html", sep_html),
                          ("plantilla_cuestionario.html", cue_html),
                          ("plantilla_practica.html", pra_html)):
    p = os.path.join(DESTINO, nombre)
    open(p, "w", encoding="utf-8").write(contenido)
    print(nombre, len(contenido.encode("utf-8")), "bytes")
print("Plantillas regeneradas al formato reducido.")
