#!/usr/bin/env python3
"""Genera las plantillas oficiales del proyecto en docs/plantillas/ a partir de la
cabecera (head + CSS + portada) del separata.html del Tema 01, que ya superó el
control de calidad. Reemplaza a docs/plantilla_index.html tras el cambio de
estructura autorizado por el propietario (2026-12-01).
"""
import os
import re

RAIZ = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"
BASE = os.path.join(RAIZ, "1RO_SECUNDARIA", "01_INTRODUCCION_A_LA_ECONOMIA", "separata.html")
DEST = os.path.join(RAIZ, "docs", "plantillas")

AVISO = """
  <div class="nota-parte">
    <p><strong>Aviso de plantilla:</strong> este archivo es una plantilla estándar del
    proyecto. Las partes entre «comillas angulares» son marcadores que deben sustituirse
    por el contenido real del tema. Elimina este aviso cuando el documento esté completo.
    No inventes contenidos para llenar secciones: si un apartado no corresponde al tema,
    se omite por decisión documentada.</p>
  </div>
"""

CAB_PLANTILLA = """<!--
  ================================================================================
  PLANTILLA ESTÁNDAR DEL PROYECTO — {nombre}
  Proyecto: ECONOMÍA — SECUNDARIA PREUNIVERSITARIA
  Documento de referencia: docs/estandares_html.md y README maestro (secciones 8 a 13).
  Estructura del tema: separata.html, cuestionario.html, practica_A.html,
  practica_B.html, practica_C.html y apuntes_pizarra.html
  (modificación autorizada por el propietario el 2026-12-01).
  ================================================================================
-->
"""

SEP_SKEL = """
  <section class="parte parte-primera" id="parte1">
    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>

    <h3>1. Introducción</h3>
    <p>«Introducción al tema: situación de partida, conexión con los temas anteriores y
    relevancia para el curso.»</p>

    <h3>2. Propósito de aprendizaje</h3>
    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>
    <ul>
      <li>«Capacidad 1 (verbo de comprensión o aplicación).»</li>
      <li>«Capacidad 2.»</li>
      <li>«Capacidad 3.»</li>
    </ul>

    <h3>3. Desarrollo teórico del tema</h3>
    <h4>«3.1 Apartado»</h4>
    <p>«Desarrollo completo del apartado: definición precisa, explicación, ejemplo.»</p>
    <div class="caja">
      <div class="rotulo">Concepto importante</div>
      <p>«Definición destacada con precisión académica.»</p>
    </div>
    <div class="caja ejemplo">
      <div class="rotulo">Ejemplo</div>
      <p>«Ejemplo desarrollado, preferentemente peruano y, cuando aporte, de Piura.»</p>
    </div>

    <h3>4. Clasificaciones y características</h3>
    <p>«Clasificaciones del tema, presentadas y explicadas.»</p>
    <table class="datos">
      <caption>Cuadro comparativo 1. «Título»</caption>
      <tr><th style="width:20%;">«Criterio»</th><th>«Concepto A»</th><th>«Concepto B»</th></tr>
      <tr><td>«Aspecto»</td><td>«Detalle»</td><td>«Detalle»</td></tr>
    </table>

    <h3>5. Gráficos y esquemas</h3>
    <figure class="grafico">
      <figcaption><strong>Figura 1. «Título».</strong> «Explicación e interpretación
      económica del gráfico; fuente o carácter ilustrativo.»</figcaption>
      «SVG en línea o esquema CSS, con título, elementos identificados y etiquetas legibles.»
    </figure>

    <h3>6. Aplicaciones al Perú</h3>
    <p>«Aplicaciones nacionales del tema. Toda estadística indica fuente, periodo y unidad;
    si el dato es hipotético, se rotula como ilustrativo.»</p>

    <h3>7. Aplicaciones a Piura</h3>
    <p>«Aplicaciones regionales cuando correspondan al tema.»</p>

    <h3>8. Ejercicios resueltos</h3>
    <div class="ejercicio">
      <div class="rotulo">Ejercicio resuelto 1</div>
      <p>«Enunciado.»</p>
      <ol class="procedimiento">
        <li>«Paso 1.»</li>
        <li>«Paso 2.»</li>
      </ol>
      <p>«Respuesta e interpretación económica.»</p>
    </div>

    <h3>9. Síntesis: ideas fundamentales</h3>
    <ul>
      <li>«Idea fundamental 1.»</li>
      <li>«Idea fundamental 2.»</li>
    </ul>

    <h3>10. Glosario de términos importantes</h3>
    <table class="datos">
      <caption>Glosario del tema</caption>
      <tr><th style="width:26%;">Término</th><th>Definición</th></tr>
      <tr><td>«Término»</td><td>«Definición precisa.»</td></tr>
    </table>

    <h3>11. Bibliografía y fuentes consultadas</h3>
    <p>«Referencias verificadas en formato APA 7 cuando corresponda. No se inventan
    autores, obras ni enlaces.»</p>
  </section>
"""

CUEST_SKEL = """
  <section class="parte" id="parte2">
    <h2 class="parte-titulo">CUESTIONARIO DE ESTUDIO</h2>
    <div class="nota-parte">
      <p><strong>Propósito:</strong> reforzar lo estudiado en la separata y practicar
      diferentes formas de razonamiento. El cuestionario contiene <strong>«30 a 50» preguntas</strong>
      organizadas en seis bloques y cubre todos los apartados de la teoría.
      <strong>No se califica sobre 20</strong>: es material de estudio. Las respuestas están en la
      zona docente de este mismo archivo.</p>
    </div>

    <h3>Bloque A. Preguntas de opción múltiple («14» preguntas)</h3>
    <p><em>Instrucciones:</em> marca con un círculo la alternativa correcta.</p>
    <div class="item-pregunta">
      <p><strong>1.</strong> «Enunciado.»</p>
      <ul class="alternativas">
        <li>A) «Alternativa.»</li>
        <li>B) «Alternativa.»</li>
        <li>C) «Alternativa.»</li>
        <li>D) «Alternativa.»</li>
      </ul>
    </div>

    <h3>Bloque B. Verdadero o falso («8» preguntas)</h3>
    <p><em>Instrucciones:</em> escribe V o F; si es falso, corrige en una línea.</p>
    <table class="datos">
      <tr><th style="width:8%;">N.º</th><th>Enunciado</th><th style="width:12%;">V / F</th><th style="width:26%;">Corrección (si es falso)</th></tr>
      <tr><td>1</td><td>«Enunciado.»</td><td></td><td></td></tr>
    </table>

    <h3>Bloque C. Completar enunciados («6» preguntas)</h3>
    <div class="item-pregunta">
      <p><strong>1.</strong> «Enunciado con <span class="linea-respuesta">&nbsp;</span> para completar.»</p>
    </div>

    <h3>Bloque D. Relacionar columnas («6» correspondencias)</h3>
    <table class="datos">
      <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>
      <tr><td>1. «Elemento» ( )</td><td>A. «Opción.»</td></tr>
    </table>

    <h3>Bloque E. Interpretación de información económica («4» preguntas)</h3>
    <table class="datos">
      <caption>Tabla. «Datos (ilustrativos, indicar si son hipotéticos)»</caption>
      <tr><th>«Columna»</th><th>«Columna»</th></tr>
      <tr><td>«Dato»</td><td>«Dato»</td></tr>
    </table>
    <div class="item-pregunta">
      <p><strong>1.</strong> «Pregunta de interpretación.»</p>
    </div>

    <h3>Bloque F. Ejercicios numéricos, casos y razonamiento («6» preguntas)</h3>
    <div class="item-pregunta">
      <p><strong>1.</strong> (Numérico) «Enunciado con procedimiento esperado.»</p>
      <p><strong>2.</strong> (Caso) «Situación económica a analizar.»</p>
    </div>
  </section>
"""

PRACT_SKEL = """
  <section class="parte" id="parte3">
    <h2 class="parte-titulo">PRÁCTICA CALIFICADA «A»</h2>
    <div class="nota-parte">
      <p><strong>Valor: 20 puntos.</strong> La prueba contiene «20» preguntas con formatos
      combinados. La suma de la ponderación debe ser exactamente 20 puntos y se verifica
      aritméticamente antes de entregar. Lee con atención y muestra el procedimiento donde
      se pida. Los casos y ejercicios usan situaciones hipotéticas de estudio.</p>
    </div>
    <table class="datos-practica">
      <tr><td class="etiqueta">Apellidos y nombres</td><td>______________________________________________</td></tr>
      <tr><td class="etiqueta">Grado y sección</td><td>«1.º» ________ — Fecha: ______________</td></tr>
      <tr><td class="etiqueta">Nota</td><td><strong>__________ / 20</strong></td></tr>
    </table>

    <div class="item-pregunta">
      <p><strong>1.</strong> <span class="puntaje">(«0.5» pts.)</span> «Enunciado de opción múltiple.»</p>
      <ul class="alternativas">
        <li>A) «Alternativa.»</li>
        <li>B) «Alternativa.»</li>
        <li>C) «Alternativa.»</li>
        <li>D) «Alternativa.»</li>
      </ul>
    </div>
    <div class="item-pregunta">
      <p><strong>«15».</strong> <span class="puntaje">(«2» pts.)</span> Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.</p>
      <table class="datos">
        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>
        <tr><td>1. «Elemento» ( )</td><td>A. «Opción.»</td></tr>
      </table>
    </div>

    <table class="datos" id="pond-«A»">
      <caption>Tabla de ponderación — Práctica «A» (suma exacta: 20 puntos)</caption>
      <tr><th style="width:16%;">Pregunta</th><th>Tipo</th><th style="width:20%;">Puntaje</th></tr>
      <tr><td>1</td><td>«Tipo»</td><td>«0.5»</td></tr>
      <tr class="total"><td colspan="2">Total</td><td>20</td></tr>
    </table>
  </section>
"""

APUNTES_SKEL = """
  <section class="parte parte-primera" id="apuntes">
    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>
    <div class="nota-parte">
      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente
      lleva a la pizarra durante la clase del tema: la secuencia sugerida con apuntes por
      checks, el mapa conceptual, los gráficos esenciales y las tablas cortas. No sustituye a
      la separata: el estudiante estudia con separata.html y practica con cuestionario.html
      y practica_A/B/C.html.</p>
    </div>

    <h3>1. Secuencia de la clase y apuntes por checks</h3>
    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al
    cerrar el bloque. Los tiempos son orientativos.</p>
    <table class="datos">
      <tr><th style="width:14%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:12%;">Hecho</th></tr>
      <tr><td>«Apertura»</td><td>☐ «Punto 1.» ☐ «Punto 2.»</td><td></td></tr>
    </table>

    <h3>2. Mapa conceptual del tema</h3>
    <figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual.</strong> «Explicación de las conexiones.»</figcaption>
      «SVG en línea con cajas y flechas legibles.»
    </figure>

    <h3>3. Gráficos esenciales para la pizarra</h3>
    <figure class="grafico">
      <figcaption><strong>Figura 2. «Título».</strong> «Cómo dibujarlo paso a paso y qué
      destacar en la explicación.»</figcaption>
      «SVG o esquema.»
    </figure>

    <h3>4. Tablas cortas para copiar en la pizarra</h3>
    <table class="datos">
      <caption>Tabla 1. «Comparación corta»</caption>
      <tr><th>«Criterio»</th><th>«A»</th><th>«B»</th></tr>
      <tr><td>«Aspecto»</td><td>«Detalle corto»</td><td>«Detalle corto»</td></tr>
    </table>

    <h3>5. Errores frecuentes y preguntas para la clase</h3>
    <ul>
      <li>☐ «Error frecuente y cómo corregirlo en la pizarra.»</li>
      <li>☐ «Pregunta que promueve el razonamiento económico.»</li>
    </ul>

    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>
    <p>Al terminar la clase, el estudiante debe poder:</p>
    <ul>
      <li>☐ «Logro observable 1.»</li>
      <li>☐ «Logro observable 2.»</li>
    </ul>
  </section>
"""

DOCENTE_SKEL = """
  <section class="parte zona-docente" id="docente">
    <div class="banner-docente">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>
    <p>«Introducción de la zona docente: qué contiene el solucionario y cómo usarlo.»</p>

    <h3>Solucionario de «la prueba correspondiente»</h3>
    <table class="datos" id="sol-«X»">
      <caption>Solucionario — «prueba»</caption>
      <tr><th style="width:12%;">Ítem</th><th style="width:30%;">Respuesta</th><th>Justificación</th></tr>
      <tr><td>«1»</td><td>«Clave»</td><td>«Explicación que permite comprobar por qué es correcta.»</td></tr>
    </table>
  </section>
"""


def construir(nombre_plantilla, cabecera_nombre, titulo_doc, cuerpo, con_docente=False):
    html = open(BASE, encoding="utf-8").read()
    fin_head = html.index("</head>") + len("</head>")
    cabecera = html[:fin_head] + '\n<body>\n<div class="pagina">\n'
    cabecera = re.sub(r"(?s)<!--.*?-->", CAB_PLANTILLA.format(nombre=cabecera_nombre), cabecera, count=1)
    cabecera = re.sub(r"<title>[^<]+</title>",
                      "<title>PLANTILLA — %s</title>" % titulo_doc, cabecera, count=1)
    # Portada estándar con marcador de tema
    m = re.search(r'<header class="encabezado-curso">.*?</header>', html, re.S)
    portada = m.group(0)
    portada = re.sub(r'<tr><td class="etiqueta">Tema</td><td>.*?</td></tr>',
                     '<tr><td class="etiqueta">Tema</td><td><strong>Tema «NN»: «Nombre del tema»</strong></td></tr>',
                     portada, count=1, flags=re.S)
    doc = (cabecera + portada + "\n" + cuerpo + "\n"
           + (DOCENTE_SKEL if con_docente else "")
           + '\n  <footer class="pie">\n'
           + '    <p>Plantilla estándar del proyecto. Sustituir los marcadores «...» por el contenido del tema.</p>\n'
           + "  </footer>\n</div>\n</body>\n</html>\n")
    ruta = os.path.join(DEST, nombre_plantilla)
    open(ruta, "w", encoding="utf-8").write(doc)
    print("Generada:", ruta, "(%d bytes)" % os.path.getsize(ruta))


os.makedirs(DEST, exist_ok=True)
construir("plantilla_separata.html", "PLANTILLA DE SEPARATA TEÓRICA",
          "Economía — plantilla de separata teórica", SEP_SKEL)
construir("plantilla_cuestionario.html", "PLANTILLA DE CUESTIONARIO DE ESTUDIO",
          "Economía — plantilla de cuestionario de estudio", CUEST_SKEL, con_docente=True)
construir("plantilla_practica.html", "PLANTILLA DE PRÁCTICA CALIFICADA (A/B/C)",
          "Economía — plantilla de práctica calificada", PRACT_SKEL, con_docente=True)
construir("plantilla_apuntes_pizarra.html", "PLANTILLA DE APUNTES DE PIZARRA",
          "Economía — plantilla de apuntes de pizarra", APUNTES_SKEL)
print("Listo.")
