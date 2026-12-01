#!/usr/bin/env python3
"""Alinea los temas 01 y 02 de 1.º de secundaria a la estructura estándar de seis
archivos (misma que 03-07). Corrige: sufijos de título y pie (cuestionario y
prácticas), nombre del tema 02 en caja baja, distribución de claves OM del
cuestionario 01 (3/4/4/3), ejercicio resuelto 4 de la separata 01, y la
reestructuración de la separata 02 a 11 apartados (secciones 4-8 con cuadros
comparativos, figuras, aplicaciones y ejercicios resueltos). Asserts estrictos:
si una modificación no ocurre, aborta sin escribir.
"""
import os
import re
import sys

GRADO = os.path.join(os.path.dirname(__file__), "..", "download", "ECONOMIA_SECUNDARIA", "1RO_SECUNDARIA")
T1 = os.path.join(GRADO, "01_INTRODUCCION_A_LA_ECONOMIA")
T2 = os.path.join(GRADO, "02_NECESIDADES_HUMANAS_Y_DESEOS")

def leer(p):
    return open(p, encoding="utf-8").read()

def grabar(p, h):
    open(p, "w", encoding="utf-8").write(h)

def reemplazar(h, viejo, nuevo, ctx, n=1):
    if h.count(viejo) < n:
        raise SystemExit(f"FALLO ({ctx}): no se encontró {n}x el texto objetivo:\n{viejo[:120]}...")
    return h.replace(viejo, nuevo, n)

# ============================================================ TEMA 01
print("== TEMA 01 ==")

# --- títulos y pies
p = os.path.join(T1, "cuestionario.html")
h = leer(p)
h = reemplazar(h, "Tema 01: Introducción a la Economía — cuestionario de estudio</title>",
               "Tema 01: Introducción a la Economía — cuestionario de estudio, con solucionario del docente</title>", "01 cuest título")
h = reemplazar(h, "Documento: cuestionario de estudio\n", "Documento: cuestionario de estudio, con solucionario del docente\n", "01 cuest comentario")
h = reemplazar(h, '<tr><td>Cuestionario de estudio (bloque A)</td><td>3</td><td>3</td><td>4</td><td>4</td><td>14</td></tr>',
               '<tr><td>Cuestionario de estudio (bloque A)</td><td>3</td><td>4</td><td>4</td><td>3</td><td>14</td></tr>', "01 claves")
h = reemplazar(h, "<tr><td>A-11</td><td>D</td><td>Enfrentar disyuntivas = renunciar a alternativas al elegir. A, B y C niegan la limitación de recursos, que es la base del principio.</td></tr>",
               "<tr><td>A-11</td><td>B</td><td>Enfrentar disyuntivas = renunciar a alternativas al elegir. A, C y D niegan la limitación de recursos, que es la base del principio.</td></tr>", "01 sol A-11")
viejo_ul = """      <ul class="alternativas">
        <li>A) todas las decisiones humanas son gratuitas e inmediatas.</li>
        <li>B) las personas siempre obtienen todo lo que desean sin límite.</li>
        <li>C) el dinero puede comprar cualquier cosa sin ningún sacrificio.</li>
        <li>D) al elegir una opción, se renuncia necesariamente a otras.</li>
      </ul>"""
nuevo_ul = """      <ul class="alternativas">
        <li>A) todas las decisiones humanas son gratuitas e inmediatas.</li>
        <li>B) al elegir una opción, se renuncia necesariamente a otras.</li>
        <li>C) el dinero puede comprar cualquier cosa sin ningún sacrificio.</li>
        <li>D) las personas siempre obtienen todo lo que desean sin límite.</li>
      </ul>"""
h = reemplazar(h, viejo_ul, nuevo_ul, "01 alternativas p11")
grabar(p, h)

for letra in ("A", "B", "C"):
    p = os.path.join(T1, f"practica_{letra}.html")
    h = leer(p)
    h = reemplazar(h, f"Tema 01: Introducción a la Economía — práctica calificada {letra}</title>",
                   f"Tema 01: Introducción a la Economía — práctica calificada {letra} (20 puntos), con solucionario</title>", f"01 p{letra} título")
    h = reemplazar(h, f"Documento: práctica calificada {letra}\n",
                   f"Documento: práctica calificada {letra} (20 puntos), con solucionario\n", f"01 p{letra} comentario")
    grabar(p, h)

# --- ejercicio resuelto 4 en la separata
p = os.path.join(T1, "separata.html")
h = leer(p)
ej4 = """
    <div class="ejercicio">
      <span class="rotulo">Ejercicio resuelto 4 — ¿Enunciado positivo o normativo?</span>
      <p><strong>Enunciado:</strong> clasifica cada afirmación como un enunciado económico positivo (describe lo que es) o normativo (propone lo que debería ser): (a) "El precio del pan subió 5% este mes"; (b) "El pan debería costar menos"; (c) "La inflación anual fue de 2%"; (d) "El gobierno debería subir el sueldo mínimo".</p>
      <ol class="procedimiento">
        <li><strong>Recordar la definición:</strong> la economía positiva describe y explica hechos verificables; la normativa formula recomendaciones y opiniones sobre lo que conviene hacer.</li>
        <li><strong>Evaluar (a):</strong> describe un hecho medible del pasado (el alza de 5%): es positiva.</li>
        <li><strong>Evaluar (b):</strong> propone lo que debería pasar con el precio: es normativa.</li>
        <li><strong>Evaluar (c):</strong> informa una cifra verificable de la inflación: es positiva.</li>
        <li><strong>Evaluar (d):</strong> recomienda una decisión de política: es normativa.</li>
      </ol>
      <p><strong>Conclusión:</strong> distinguir positivo de normativo evita confundir el análisis de los hechos con las opiniones sobre las políticas; el economista debe explicitar cuál de las dos está usando en cada momento.</p>
    </div>
"""
if h.count("Ejercicio resuelto 4") != 0:
    raise SystemExit("FALLO: ejercicio 4 ya existe en separata 01")
h = reemplazar(h, "    <h3>9. Síntesis: ideas fundamentales</h3>", ej4 + "\n    <h3>9. Síntesis: ideas fundamentales</h3>", "01 insertar ej4")
grabar(p, h)
print("tema 01: títulos, pie, claves 3/4/4/3, pregunta 11 y ejercicio 4 corregidos")

# ============================================================ TEMA 02
print("== TEMA 02 ==")

for fname in ("separata.html", "cuestionario.html", "practica_A.html", "practica_B.html", "practica_C.html", "apuntes_pizarra.html"):
    p = os.path.join(T2, fname)
    h = leer(p)
    h = reemplazar(h, "Necesidades Humanas y Deseos", "Necesidades humanas y deseos", f"02 {fname} nombre", h.count("Necesidades Humanas y Deseos"))
    if fname == "cuestionario.html":
        h = reemplazar(h, "Tema 02: Necesidades humanas y deseos — cuestionario de estudio</title>",
                       "Tema 02: Necesidades humanas y deseos — cuestionario de estudio, con solucionario del docente</title>", "02 cuest título")
        h = reemplazar(h, "Documento: cuestionario de estudio\n", "Documento: cuestionario de estudio, con solucionario del docente\n", "02 cuest comentario")
    for letra in ("A", "B", "C"):
        if fname == f"practica_{letra}.html":
            h = reemplazar(h, f"Tema 02: Necesidades humanas y deseos — práctica calificada {letra}</title>",
                           f"Tema 02: Necesidades humanas y deseos — práctica calificada {letra} (20 puntos), con solucionario</title>", f"02 p{letra} título")
            h = reemplazar(h, f"Documento: práctica calificada {letra}\n",
                           f"Documento: práctica calificada {letra} (20 puntos), con solucionario\n", f"02 p{letra} comentario")
    grabar(p, fname + " ok" and h)
print("tema 02: nombre y títulos/pies corregidos en los 6 archivos")

# --- reestructuración de la separata 02
p = os.path.join(T2, "separata.html")
h = leer(p)

# capturas de figuras: renombrar y añadir leyenda estándar
h = reemplazar(h, "<strong>Gráfico 1. Pirámide de la jerarquía de necesidades de Maslow.</strong> Elaboración propia con base en Maslow (1943).",
               "<strong>Figura 1. Pirámide de la jerarquía de necesidades de Maslow.</strong> Elaboración propia con base en Maslow (1943). Esquema ilustrativo elaborado para la clase.", "02 fig1 caption")
h = reemplazar(h, "<strong>Gráfico 2. La cadena económica de las necesidades.</strong> Elaboración propia.",
               "<strong>Figura 2. La cadena económica de las necesidades.</strong> Elaboración propia. Esquema ilustrativo elaborado para la clase.", "02 fig2 caption")

# extraer las dos figuras
figs = re.findall(r'<figure class="grafico">.*?</figure>', h, re.S)
if len(figs) != 2:
    raise SystemExit(f"FALLO: esperaba 2 figuras, hay {len(figs)}")
h = reemplazar(h, figs[0], "", "02 extraer fig1")
h = reemplazar(h, figs[1], "", "02 extraer fig2")

# extraer los tres ejercicios de 3.11
ini = h.index("<h4>3.11 Ejercicios resueltos</h4>")
fin = h.index("<h3>9. Síntesis")
bloque = h[ini:fin]
ejer = re.findall(r'<div class="ejercicio">.*?</div>\s*', bloque, re.S)
if len(ejer) != 3:
    raise SystemExit(f"FALLO: esperaba 3 ejercicios, hay {len(ejer)}")
h = h[:ini] + h[fin:]

# referencias cruzadas en los apartados 3.6 y 3.10
h = reemplazar(h, "La teoría se representa con una pirámide porque cada nivel se apoya en el anterior.</p>",
               "La teoría se representa con una pirámide porque cada nivel se apoya en el anterior; la verás dibujada como la Figura 1 de la sección 5.</p>", "02 ref fig1")
h = reemplazar(h, "sin ellas no habría motivos para producir, vender, trabajar ni comerciar.</p>",
               "sin ellas no habría motivos para producir, vender, trabajar ni comerciar; la cadena completa se dibuja como la Figura 2 de la sección 5.</p>", "02 ref fig2")

seccion4 = """    <h3>4. Clasificaciones y características</h3>
    <p>Los cuadros siguientes ordenan los conceptos del tema. Úsalos al repasar y para comprobar los ejercicios: en economía, la primera pregunta ante cualquier consumo es si atiende una necesidad o solo un deseo.</p>

    <table class="datos">
      <caption>Cuadro comparativo 1. Necesidades naturales y necesidades sociales</caption>
      <tr><th style="width:24%;">Criterio</th><th>Necesidades naturales</th><th>Necesidades sociales</th></tr>
      <tr><td>¿De dónde nacen?</td><td>De la propia condición humana: hambre, sed, sueño, abrigo.</td><td>De la vida en sociedad: educación, respeto, pertenencia, reconocimiento.</td></tr>
      <tr><td>¿Cómo se conocen?</td><td>Se sienten desde que se nace, sin que nadie enseñe.</td><td>Se aprenden viviendo con otras personas.</td></tr>
      <tr><td>¿Qué las satisface?</td><td>Agua, alimentos, vivienda, descanso, salud.</td><td>Colegio, amistad, actividades, juego en grupo, logros reconocidos.</td></tr>
      <tr><td>Ejemplo piurano</td><td>Protegerse del calor del verano con sombra y agua.</td><td>Participar en el equipo de fulbito del colegio.</td></tr>
    </table>

    <table class="datos">
      <caption>Cuadro comparativo 2. Necesidades individuales y necesidades colectivas</caption>
      <tr><th style="width:24%;">Criterio</th><th>Individuales</th><th>Colectivas</th></tr>
      <tr><td>¿Quién las siente?</td><td>Cada persona por sí misma.</td><td>La comunidad o el grupo entero.</td></tr>
      <tr><td>¿Quién las satisface?</td><td>La persona y su familia.</td><td>Familias juntas, empresas y sobre todo el Estado.</td></tr>
      <tr><td>Ejemplos</td><td>Estudiar, comer, descansar.</td><td>Parques, carreteras, serenazgo, agua potable del barrio.</td></tr>
      <tr><td>Detalle importante</td><td>Los gustos varían entre personas.</td><td>Benefician a todos y suelen exigir organización y recursos públicos.</td></tr>
    </table>

    <table class="datos">
      <caption>Cuadro comparativo 3. La publicidad frente al consumo consciente</caption>
      <tr><th style="width:24%;">Criterio</th><th>Lo que busca la publicidad</th><th>Lo que practica el consumo consciente</th></tr>
      <tr><td>Objetivo</td><td>Convertir deseos en compras inmediatas.</td><td>Decidir comparando necesidad, precio y calidad.</td></tr>
      <tr><td>Mensaje típico</td><td>"Todos lo tienen; cómpralo ya."</td><td>"¿Lo necesito o solo lo deseo? ¿Puedo pagar el costo de oportunidad?"</td></tr>
      <tr><td>Efecto en el bolsillo</td><td>Gastos impulsivos que compiten con prioridades.</td><td>Presupuesto con prioridades y ahorro.</td></tr>
      <tr><td>Ejemplo</td><td>Un anuncio de gaseosa que promete popularidad.</td><td>Elegir agua (hidratación real) y gastar la diferencia en útiles.</td></tr>
    </table>

    <table class="datos">
      <caption>Cuadro comparativo 4. Quién satisface cada tipo de necesidad</caption>
      <tr><th style="width:24%;">Agente</th><th>Necesidades que atiende</th><th>Cómo las satisface</th></tr>
      <tr><td>Familia</td><td>Básicas diarias y afectivas.</td><td>Alimentos, hogar, cuidado, cariño y apoyo.</td></tr>
      <tr><td>Empresas</td><td>Básicas y de pertenencia, mediante bienes y servicios.</td><td>Venden comida, ropa, transporte, recreación.</td></tr>
      <tr><td>Estado</td><td>Básicas y colectivas de todos.</td><td>Escuelas, hospitales, agua, parques y programas sociales.</td></tr>
      <tr><td>La persona misma</td><td>Su propio desarrollo.</td><td>Estudiar, capacitarse, cuidar su salud y tomar buenas decisiones.</td></tr>
    </table>

"""

seccion5 = """    <h3>5. Gráficos y esquemas</h3>
    <p>Los dos esquemas del tema se reúnen aquí para el repaso. La pirámide organiza las necesidades por niveles de importancia; la cadena muestra cómo una necesidad se convierte en actividad económica. Memoriza ambos: la pirámide explica el orden de las prioridades y la cadena explica por qué la economía existe.</p>
"""
seccion5 += "    " + figs[0].strip() + "\n"
seccion5 += "    " + figs[1].strip() + "\n"
seccion5 += """    <p>Uso en el repaso: recorre la pirámide de abajo hacia arriba nombrando un ejemplo peruano de cada nivel; luego recorre la cadena de izquierda a derecha nombrando el agente de cada etapa. Entre los dos esquemas tienes el tema completo.</p>

"""

seccion6 = """    <h3>6. Aplicaciones al Perú</h3>
    <p>La jerarquía de las necesidades se observa en las prioridades del gasto de las familias peruanas: primero la canasta (alimentos, agua, luz), luego la vivienda y la salud, después la educación y solo después el recreo y los gustos. Cuando el precio de los alimentos sube, las familias peruanas no "eliminan" la necesidad de comer: la atienden y comprimen las de los niveles superiores (reducen el paseo, posponen la compra de ropa). Esa reacción revela el orden que la pirámide describe.</p>
    <p>El Estado peruano también organiza su acción por niveles: los programas sociales (Qali Warma con la alimentación escolar, Pensión 65 con la pensión de los adultos mayores, Cuna Más con el cuidado de la primera infancia) atienden los niveles inferiores de la pirámide de hogares con menos recursos; la educación pública y los hospitales atienden niveles superiores. Y frente a la publicidad que convierte deseos en compras, el consumo consciente es una decisión de hogar que protege el presupuesto y las prioridades de la familia.</p>

"""

seccion7 = """    <h3>7. Aplicaciones a Piura</h3>
    <p>El clima de Piura enseña la diferencia entre necesidad y deseo cada verano: la sombra, el agua y la ventilación son necesidades reales, no gustos; cuando el calor aprieta, la familia piurana las pone primero. La Tabla 3 de la sección 3.8 muestra esa priorización en el gasto semanal de una familia piurana: la canasta y el agua van antes que el recreo, y si sobra algo, se guarda. Observa tu propia casa una semana y comprobarás la pirámide en acción.</p>
    <p>Los agentes locales satisfacen necesidades de todos los niveles: la bodega de la esquina y el mercado atienden las básicas; el colegio y las academias atienden las de conocimiento; el fulbito de la tarde y las fiestas del barrio atienden las de pertenencia y recreo; el empleo formal y el emprendimiento atienden el reconocimiento y los logros. Y frente a la publicidad que llega por radio y redes sociales, la misma regla del consumo consciente aplica en Piura: preguntarse si se trata de una necesidad real o de un deseo creado, y qué se dejaría de comprar a cambio.</p>

"""

nuevo_ej4 = """    <div class="ejercicio">
      <span class="rotulo">Ejercicio resuelto 4 — Leer un anuncio con criterio económico</span>
      <p><strong>Enunciado:</strong> un anuncio de radio dice: "Nueva gaseosa tropical: la que te hace brillar en la fiesta". Analiza el anuncio con los conceptos del tema: ¿qué necesidad real satisface el producto, qué deseo crea el mensaje y qué recomendaría el consumo consciente?</p>
      <ol class="procedimiento">
        <li><strong>Necesidad real:</strong> la sed y la hidratación; una bebida la satisface, y también lo hace el agua, más barata.</li>
        <li><strong>Deseo creado:</strong> el anuncio no vende solo la bebida: vende "brillar" en la fiesta, es decir, pertenencia y reconocimiento. Esos deseos no se agotan con la compra.</li>
        <li><strong>Costo de oportunidad:</strong> gastar en gaseosas de moda compite con otras prioridades del presupuesto (útiles, ahorro).</li>
        <li><strong>Decisión consciente:</strong> comparar alternativas (agua o gaseosa más económica), comprar lo justo y reservar el resto para las prioridades de la familia.</li>
      </ol>
      <p><strong>Conclusión:</strong> la publicidad convierte deseos en compras; el consumo consciente devuelve la decisión a la persona comparando necesidad, alternativas y costo de oportunidad.</p>
    </div>
"""

seccion8 = """    <h3>8. Ejercicios resueltos</h3>

""" + "".join("    " + e.strip() + "\n\n" for e in ejer) + nuevo_ej4

nuevo = seccion4 + seccion5 + seccion6 + seccion7 + seccion8
h = reemplazar(h, "<h3>9. Síntesis", nuevo + "<h3>9. Síntesis", "02 insertar secciones 4-8")
grabar(p, h)
print("tema 02: separata reestructurada a 11 apartados (4 cuadros, 2 figuras, 6+7 aplicaciones, 8 con 4 ejercicios)")
print("CORRECCIONES COMPLETAS")
