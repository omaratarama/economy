#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 10 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do10 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (identificación de estructuras)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (competencia y consumidor)", "1"),
    ("Razonamiento (poder de mercado y regulación)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 10 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La competencia entre vendedores es:", ["un impuesto municipal.",
                                                       "un acuerdo secreto de precios.",
                                                       "la rivalidad por atraer a los mismos compradores.",
                                                       "un tipo de publicidad."], "0.5")
    h += OM(2, "En la competencia perfecta, el producto es:", ["homogéneo: idéntico en todos los puestos.",
                                                               "exclusivo de cada marca.",
                                                               "de lujo.",
                                                               "diferenciado por sazón."], "0.5")
    h += OM(3, "El vendedor que acepta el precio que fija el mercado es:", ["un fijador de precios.",
                                                                            "un tomador de precios.",
                                                                            "un cartel.",
                                                                            "un regulador."], "0.5")
    h += OM(4, "La estructura con un único vendedor sin sustitutos cercanos es el:", ["oligopolio.",
                                                                                      "mercado de abastos.",
                                                                                      "monopolio natural de la feria.",
                                                                                      "monopolio."], "0.5")
    h += OM(5, "Los restaurantes de una cuadra, cada uno con su sazón, son un ejemplo de:", ["competencia perfecta.",
                                                                                            "competencia monopolística.",
                                                                                            "monopolio.",
                                                                                            "cartel."], "0.5")
    h += OM(6, "El oligopolio se caracteriza por:", ["muchísimos vendedores pequeños.",
                                                     "un solo vendedor.",
                                                     "pocos vendedores grandes que se vigilan entre sí.",
                                                     "entrada libre sin barreras."], "0.5")
    h += OM(7, "Las tarifas del agua potable de una ciudad las revisa:", ["el puesto vecino.",
                                                                          "la publicidad.",
                                                                          "la asamblea de compradores.",
                                                                          "el Estado, a través de la SUNASS."], "0.5")
    h += OM(8, "La colusión es:", ["un acuerdo secreto entre competidores para fijar precios.",
                                   "una promoción legal de temporada.",
                                   "un tipo de impuesto al consumo.",
                                   "una feria de productores."], "0.5")
    h += VF(9, "La competencia trae precios menores, mejor calidad y más variedad.")
    h += VF(10, "En competencia perfecta, cada puesto fija el precio que prefiere.")
    h += VF(11, "El INDECOPI investiga y sanciona las colusiones.")
    h += VF(12, "El agua de una ciudad la vende un solo proveedor sin revisión alguna.")
    h += AP(13, "Completa: En la competencia perfecta el producto es " + LINEA() + ": idéntico en todos los puestos.", "1")
    h += AP(14, "Completa: La estructura con pocos vendedores grandes se llama " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Competencia perfecta ( )", "A. Muchísimos vendedores, producto homogéneo."),
        ("Competencia monopolística ( )", "B. Un único vendedor sin sustitutos."),
        ("Oligopolio ( )", "C. Muchos vendedores con producto diferenciado."),
        ("Monopolio ( )", "D. Pocos vendedores grandes."),
        ("Cartel ( )", "E. Acuerdo secreto entre competidores."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mercado</th><th>Vendedores</th><th>Rango de precios</th></tr>\n'
              '        <tr><td>Limón, mercado central</td><td>24 puestos</td><td>S/2.00 – S/2.20</td></tr>'
              '<tr><td>Juguerías del centro</td><td>15 locales</td><td>S/4.00 – S/6.00</td></tr>'
              '<tr><td>Gasolineras de la avenida</td><td>4 estaciones</td><td>S/15.90 – S/15.95</td></tr>'
              '<tr><td>Agua potable</td><td>1 empresa</td><td>Tarifa única regulada</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los mercados registrados en la ciudad y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué estructura corresponde al mercado del limón y qué dato lo muestra? (0.5) (b) ¿Por qué los precios de las gasolineras son tan parecidos? (0.5) (c) ¿Quién revisa la tarifa del agua y por qué no la fija la competencia? (1)</p>\n')
    h += AP(17, "Rosa vende limones a S/3.00 cuando todos los puestos cobran S/2.00. (a) ¿Qué le pasará con sus compradores? (1) (b) ¿Por qué? (1) (c) ¿Cómo se llama su papel en esa estructura de mercado? (1)", "3")
    h += AP(18, "En la feria nueva del barrio se instalan diez puestos de pollo que compiten con la bodega que vendía sola hasta ahora. (a) ¿Qué pasará con los precios y la calidad? (1) (b) ¿Qué estructura se forma? (1) (c) ¿Quién gana con el cambio? (1)", "3")
    h += AP(19, "¿Qué beneficios de la competencia ve tu familia cada semana en la feria o en el supermercado?", "1")
    h += AP(20, "¿Por qué conviene que el Estado regule el precio del agua aunque no haya competencia?", "1")
    return h


SOL_A = [
    ("C", "Definición de la competencia: rivalidad por los mismos compradores."),
    ("A", "Producto homogéneo: el de un puesto es igual al del vecino."),
    ("B", "Tomador de precios: acepta el precio del mercado."),
    ("D", "Monopolio: un único vendedor sin sustitutos cercanos."),
    ("B", "Producto diferenciado por sazón: competencia monopolística."),
    ("C", "Oligopolio: pocos grandes, vigilancia mutua y barreras de entrada."),
    ("D", "SUNASS: revisa las tarifas del agua de cada ciudad."),
    ("A", "Colusión: acuerdo secreto de precios entre competidores."),
    ("V", "La presión de los rivales beneficia al consumidor."),
    ("F", "Es tomador de precios. Corrección: el precio lo fija el mercado; cobrar de más pierde al cliente."),
    ("V", "Es la autoridad de libre competencia y protección al consumidor."),
    ("F", "Es un monopolio regulado. Corrección: la SUNASS revisa sus tarifas en favor del usuario."),
    ("homogéneo", "Producto idéntico en cualquier vendedor."),
    ("oligopolio", "Pocos vendedores grandes que se vigilan."),
    ("1-A; 2-C; 3-D; 4-B; 5-E", "Competencia perfecta (A), competencia monopolística (C), oligopolio (D), monopolio (B), cartel (E). Cada letra se usa una sola vez."),
    ("(a) competencia perfecta: 24 puestos y precios casi iguales; (b) oligopolio: cuatro estaciones que se vigilan mutuamente; (c) la SUNASS: no hay competencia que fije el precio, así que regula el Estado",
     "(a) El producto es idéntico y los vendedores abundan. (b) Cada alza o rebaja obliga a las demás a responder. (c) Sin rivales, la tarifa la revisa la autoridad."),
    ("Respuesta esperada",
     "(a) Perderá sus compradores el mismo día. (b) Su producto es idéntico al del vecino: el comprador camina tres pasos y compra a S/2.00. (c) Es un tomador de precios: acepta el precio que fija el mercado."),
    ("Respuesta esperada",
     "(a) Los precios bajan y la calidad y la atención mejoran: cada puesto compite por el cliente. (b) Una competencia: perfecta si el pollo es igual en todos, monopolística si cada uno diferencia su sazón. (c) Gana el consumidor; la bodega deberá mejorar para no perder ventas."),
    ("Respuesta esperada",
     "Menores precios en los productos que compiten, promociones de temporada, mejor atención y más variedad: cada vendedor cuida su fila porque sabe que el comprador puede irse al vecino."),
    ("Respuesta esperada",
     "Porque sin rivales, la empresa podría fijar tarifas altas sin mejorar el servicio. La regulación revisa el precio y pone metas de calidad en favor del usuario: donde no hay competencia, el Estado protege al consumidor."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 10 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "La competencia es:", ["una orden del municipio.",
                                      "la rivalidad entre vendedores por atraer a los mismos compradores.",
                                      "un impuesto al consumo.",
                                      "una marca registrada."], "0.5")
    h += OM(2, "La estructura con pocos vendedores grandes es:", ["competencia perfecta.",
                                                                  "competencia monopolística.",
                                                                  "monopolio.",
                                                                  "oligopolio."], "0.5")
    h += OM(3, "Al ir, en el espectro de estructuras, de muchos vendedores a uno solo, el control del precio:", ["desaparece.",
                                                                                                                 "baja.",
                                                                                                                 "aumenta.",
                                                                                                                 "no cambia nunca."], "0.5")
    h += OM(4, "Un producto homogéneo es:", ["idéntico en cualquier vendedor.",
                                             "exclusivo de una marca.",
                                             "de lujo.",
                                             "diferenciado por sazón."], "0.5")
    h += OM(5, "El acuerdo secreto entre competidores para fijar precios es:", ["libre entrada.",
                                                                                "diferenciación de producto.",
                                                                                "tomador de precios.",
                                                                                "una colusión o cartel."], "0.5")
    h += OM(6, "La tarifa del agua de la ciudad la revisa:", ["la empresa a su antojo.",
                                                              "el Estado, a través de la SUNASS.",
                                                              "el puesto vecino.",
                                                              "la publicidad."], "0.5")
    h += OM(7, "Las barreras de entrada son:", ["obstáculos que impiden que nuevos vendedores entren al mercado.",
                                                "los vallados de la feria en días de lluvia.",
                                                "los impuestos que pagan todos los productos.",
                                                "una promoción de precios."], "0.5")
    h += OM(8, "El INDECOPI, en materia de competencia:", ["fija los precios de las frutas cada semana.",
                                                           "administra los mercados de abastos.",
                                                           "sanciona colusiones y abusos de posición de dominio.",
                                                           "vende productos de primera necesidad."], "0.5")
    h += VF(9, "En el monopolio hay muchos vendedores pequeños compitiendo.")
    h += VF(10, "La diferenciación por marca da a cada vendedor un pequeño control del precio.")
    h += VF(11, "Un cartel beneficia a los compradores.")
    h += VF(12, "El oligopolio tiene pocas empresas y barreras de entrada.")
    h += AP(13, "Completa: La rivalidad entre vendedores por los mismos compradores se llama " + LINEA() + ".", "1")
    h += AP(14, "Completa: El instituto que protege la libre competencia en el Perú es el " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Producto homogéneo ( )", "A. Un único vendedor."),
        ("Tomador de precios ( )", "B. Idéntico en todos los puestos."),
        ("Oligopolio ( )", "C. Acepta el precio del mercado."),
        ("Monopolio ( )", "D. Pocos grandes con barreras de entrada."),
        ("Colusión ( )", "E. Acuerdo secreto de precios."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mercado</th><th>Vendedores</th><th>Precios observados</th></tr>\n'
              '        <tr><td>Arroz en la feria</td><td>Cientos de sacos iguales</td><td>S/4.50 – S/4.60</td></tr>'
              '<tr><td>Panaderías del centro</td><td>30 locales</td><td>S/0.20 – S/0.30</td></tr>'
              '<tr><td>Telefonía móvil</td><td>3 operadores grandes</td><td>Planes parecidos</td></tr>'
              '<tr><td>Tren turístico de la ruta</td><td>1 empresa</td><td>Tarifa alta única</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los mercados registrados y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) Clasifica cada mercado con una estructura. (0.5) (b) ¿Por qué el arroz de la feria tiene precios casi iguales? (0.5) (c) ¿Quién protege al consumidor si los operadores de telefonía se acuerdan? (1)</p>\n')
    h += AP(17, "Tres gasolineras de la misma avenida acuerdan en secreto cobrar todas S/17.00. (a) ¿Cómo se llama esa práctica? (1) (b) ¿Qué institución la investiga y la sanciona? (1) (c) ¿Qué efecto tiene sobre el consumidor? (1)", "3")
    h += AP(18, "El único cine de la ciudad sube la entrada cada mes sin mejoras; llega un segundo cine con promociones. (a) ¿Qué estructura había antes? (1) (b) ¿Qué pasará con los precios y la calidad? (1) (c) ¿Qué estructura se forma? (1)", "3")
    h += AP(19, "¿Por qué la competencia entre diez puestos de pollo beneficia al comprador?", "1")
    h += AP(20, "¿Qué le pasaría a los precios de la feria si los puestos se acordaran entre ellos?", "1")
    return h


SOL_B = [
    ("B", "Definición de la competencia."),
    ("D", "Oligopolio: pocos grandes, vigilancia mutua, barreras de entrada."),
    ("C", "Menos vendedores = más poder de mercado: el control del precio aumenta."),
    ("A", "Homogéneo: el producto es el mismo en todas partes."),
    ("D", "Colusión o cartel: acuerdo secreto que actúa como monopolio."),
    ("B", "SUNASS: revisa las tarifas del agua de cada ciudad."),
    ("A", "Barreras de entrada: capital, redes, permisos."),
    ("C", "INDECOPI: autoridad de libre competencia y protección al consumidor."),
    ("F", "Es al revés. Corrección: el monopolio tiene un único vendedor sin rivales."),
    ("V", "El producto diferenciado da un margen propio de precio."),
    ("F", "Daña al comprador. Corrección: el cartel sube los precios como si fuera un monopolio; el INDECOPI lo sanciona."),
    ("V", "Pocas empresas y obstáculos para que entren nuevos rivales."),
    ("competencia", "Rivalidad entre vendedores por los mismos compradores."),
    ("INDECOPI", "Instituto Nacional de Defensa de la Competencia y de la Protección de la Propiedad Intelectual."),
    ("1-B; 2-C; 3-D; 4-A; 5-E", "Producto homogéneo (B), tomador de precios (C), oligopolio (D), monopolio (A), colusión (E). Cada letra se usa una sola vez."),
    ("(a) arroz: competencia perfecta; panaderías: competencia monopolística; telefonía: oligopolio; tren: monopolio; (b) producto idéntico y muchísimos vendedores: el mercado iguala el precio; (c) el INDECOPI, que sanciona las colusiones",
     "(a) Cada estructura por número de vendedores y producto. (b) Nadie puede cobrar de más con sacos idénticos en cientos de puestos. (c) La autoridad de libre competencia protege al consumidor."),
    ("Respuesta esperada",
     "(a) Una colusión: un cartel encubierto. (b) El INDECOPI la investiga y sanciona. (c) El consumidor paga precios de monopolio sin que exista uno: pierde dinero y variedad."),
    ("Respuesta esperada",
     "(a) Monopolio: un único proveedor sin rivales. (b) Con el rival, los precios bajan o se estabilizan y la calidad y las promociones mejoran: cada cine compite por el público. (c) Una competencia (monopolística si cada sala se diferencia por experiencia, perfecta si la función es igual)."),
    ("Respuesta esperada",
     "Porque cada puesto sabe que el comprador compara: precio justo, porción servida y atención rápida. La rivalidad obliga a mejorar sin que nadie lo ordene, y el comprador elige con el bolsillo y con la boca."),
    ("Respuesta esperada",
     "Se formarían precios de cartel: todos cobrarían de más y el comprador no tendría adónde irse. Por eso los acuerdos de precios están prohibidos y el INDECOPI los sanciona: la feria se volvería un monopolio encubierto."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 10 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La estructura con muchísimos vendedores, producto homogéneo y libre entrada es:", ["el oligopolio.",
                                                                                                   "el monopolio.",
                                                                                                   "la competencia monopolística.",
                                                                                                   "la competencia perfecta."], "0.5")
    h += OM(2, "El vendedor que acepta el precio que fija el mercado es:", ["un cartel.",
                                                                            "un fijador de precios.",
                                                                            "un tomador de precios.",
                                                                            "un regulador."], "0.5")
    h += OM(3, "En la competencia monopolística, el producto es:", ["diferenciado por marca o sazón.",
                                                                    "idéntico en todos los locales.",
                                                                    "único y sin sustitutos.",
                                                                    "regulado por el Estado."], "0.5")
    h += OM(4, "El único proveedor de agua de una ciudad es un ejemplo de:", ["competencia perfecta.",
                                                                              "monopolio regulado.",
                                                                              "oligopolio.",
                                                                              "colusión."], "0.5")
    h += OM(5, "Los pocos operadores grandes de telefonía móvil forman un:", ["monopolio.",
                                                                              "mercado de frutas.",
                                                                              "oligopolio.",
                                                                              "cartel legal."], "0.5")
    h += OM(6, "El acuerdo secreto de precios entre competidores se llama:", ["diferenciación.",
                                                                              "libre entrada.",
                                                                              "regulación.",
                                                                              "colusión."], "0.5")
    h += OM(7, "La SUNASS revisa las tarifas de:", ["el agua potable.",
                                                    "las frutas de la feria.",
                                                    "la publicidad de la televisión.",
                                                    "los restaurantes del centro."], "0.5")
    h += OM(8, "Cuando diez puestos nuevos compiten con una bodega que vendía sola, el consumidor:", ["pierde variedad.",
                                                                                                      "gana precios menores y mejor atención.",
                                                                                                      "paga más caro.",
                                                                                                      "no nota ningún cambio."], "0.5")
    h += VF(9, "En competencia perfecta, cobrar de más pierde al comprador.")
    h += VF(10, "El poder de mercado crece cuando disminuye el número de vendedores.")
    h += VF(11, "La colusión es una práctica legal que beneficia al comprador.")
    h += VF(12, "El producto homogéneo da a cada vendedor control sobre el precio.")
    h += AP(13, "Completa: En la competencia perfecta el vendedor es un " + LINEA() + " de precios.", "1")
    h += AP(14, "Completa: Los obstáculos que impiden que nuevos vendedores entren al mercado son las " + LINEA() + " de entrada.", "1")
    rel = rel_tabla([
        ("Competencia perfecta ( )", "A. Revisa las tarifas del agua."),
        ("Oligopolio ( )", "B. Muchos vendedores, producto homogéneo."),
        ("Monopolio ( )", "C. Sanciona colusiones y abusos."),
        ("SUNASS ( )", "D. Un único vendedor regulado."),
        ("INDECOPI ( )", "E. Pocos vendedores grandes."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mercado</th><th>Vendedores</th><th>Precios observados</th></tr>\n'
              '        <tr><td>Restaurantes de la avenida</td><td>12 locales</td><td>Menús de S/8.00 – S/12.00</td></tr>'
              '<tr><td>Gasolineras</td><td>4 estaciones</td><td>S/15.90 – S/15.95</td></tr>'
              '<tr><td>Agua potable</td><td>1 empresa</td><td>Tarifa única regulada</td></tr>'
              '<tr><td>Limón, mercado central</td><td>24 puestos</td><td>S/2.00 – S/2.20</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los mercados registrados y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) Clasifica los cuatro mercados con su estructura. (0.5) (b) ¿Qué característica del limón explica que su precio casi no varíe? (0.5) (c) ¿Qué pasaría si una sola empresa comprara todas las gasolineras de la ciudad? (1)</p>\n')
    h += AP(17, "El único cine de la ciudad subía la entrada cada mes; llegó un segundo cine con promociones. (a) ¿Qué estructura había antes? (1) (b) ¿Qué efecto tiene el rival nuevo? (1) (c) ¿Qué estructura se forma ahora? (1)", "3")
    h += AP(18, "Tres puestos de emolientes se ponen de acuerdo para cobrar S/2.50 cuando el resto del mercado está en S/1.50. (a) ¿Cómo se llama esa práctica? (1) (b) ¿Qué institución puede sancionarla? (1) (c) ¿Qué gana el comprador si el acuerdo se rompe? (1)", "3")
    h += AP(19, "¿Por qué el mercado del limón no necesita regulación de tarifas pero el agua sí?", "1")
    h += AP(20, "¿Qué estructura tendría el mercado de jugos de tu zona y cómo lo comprobarías?", "1")
    return h


SOL_C = [
    ("D", "Las tres condiciones de la competencia perfecta: muchísimos, homogéneo, libre entrada."),
    ("C", "Tomador de precios: acepta el precio del mercado."),
    ("A", "La diferenciación por marca o sazón es la clave de esa estructura."),
    ("B", "Monopolio natural regulado: un único proveedor con tarifa revisada."),
    ("C", "Oligopolio: pocos operadores grandes."),
    ("D", "Colusión: acuerdo secreto entre competidores."),
    ("A", "SUNASS: revisa las tarifas del agua de cada ciudad."),
    ("B", "La competencia trae precios menores y mejor atención."),
    ("V", "El producto es idéntico al del vecino: el comprador se va."),
    ("V", "Menos rivales = más capacidad de influir en el precio."),
    ("F", "Es ilegal y dañina. Corrección: el INDECOPI sanciona las colusiones porque perjudican al comprador."),
    ("F", "Es al revés. Corrección: el producto homogéneo impide cobrar de más; el control aparece con la diferenciación o con pocos rivales."),
    ("tomador", "Acepta el precio que fija el mercado."),
    ("barreras", "Obstáculos de entrada: capital, redes, permisos."),
    ("1-B; 2-E; 3-D; 4-A; 5-C", "Competencia perfecta (B), oligopolio (E), monopolio (D), SUNASS (A), INDECOPI (C). Cada letra se usa una sola vez."),
    ("(a) restaurantes: competencia monopolística; gasolineras: oligopolio; agua: monopolio regulado; limón: competencia perfecta; (b) producto homogéneo y 24 puestos: la competencia iguala el precio; (c) se formaría un monopolio: precios sin rival que los discipline, con riesgo de alzas",
     "(a) Cada estructura por vendedores y producto. (b) El limón es el mismo en cualquier caseta. (c) Sin rivales, la única empresa podría fijar precios altos; por eso el Estado regula."),
    ("Respuesta esperada",
     "(a) Monopolio: un único proveedor. (b) El rival trae promociones y presión: los precios se estabilizan o bajan y la calidad mejora. (c) Una competencia: el espectro se mueve de un vendedor a dos."),
    ("Respuesta esperada",
     "(a) Una colusión (cartel encubierto). (b) El INDECOPI, autoridad de libre competencia. (c) Volvería la competencia: precios cerca de S/1.50, mejores porciones y atención; el comprador recupera su poder de elección."),
    ("Respuesta esperada",
     "En el limón hay decenas de puestos con producto idéntico: la competencia fija el precio sola y nadie puede cobrar de más. El agua la vende una sola empresa sin sustitutos: no hay rival que discipline el precio, y por eso la tarifa la revisa la SUNASS."),
    ("Respuesta esperada",
     "Si hay muchas juguerías con sazón distinta, será competencia monopolística. Se comprueba contando los locales y comparando precios: rangos amplios por la diferenciación; si el producto fuera idéntico y abundante, sería competencia perfecta."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 10 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: competencia y estructuras de mercado.</strong> De la competencia y sus beneficios a las cuatro estructuras, el poder de mercado y el papel del Estado y del INDECOPI, con los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="410" viewBox="0 0 780 410" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m10c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="280" y="14" width="220" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">COMPETENCIA</text>
        <line x1="390" y1="56" x2="390" y2="74" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m10c)"/>
        <rect x="170" y="76" width="440" height="50" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="96" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">BENEFICIOS PARA EL CONSUMIDOR</text>
        <text x="390" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">precios menores · mejor calidad · más variedad</text>
        <line x1="390" y1="126" x2="120" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m10c)"/>
        <line x1="390" y1="126" x2="390" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m10c)"/>
        <line x1="390" y1="126" x2="660" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m10c)"/>
        <rect x="40" y="154" width="250" height="104" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="165" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">COMPETENCIA PERFECTA</text>
        <text x="165" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">muchísimos · homogéneo · libre entrada</text>
        <text x="165" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">tomador de precios</text>
        <text x="165" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">mercado de frutas</text>
        <rect x="265" y="154" width="250" height="104" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="390" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">COMPETENCIA MONOPOLÍSTICA</text>
        <text x="390" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">muchos · producto diferenciado</text>
        <text x="390" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cierto control por marca</text>
        <text x="390" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">restaurantes, barberías</text>
        <rect x="490" y="154" width="250" height="104" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="615" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">OLIGOPOLIO Y MONOPOLIO</text>
        <text x="615" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">pocos grandes · un solo vendedor</text>
        <text x="615" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">poder de mercado · barreras</text>
        <text x="615" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">gasolineras · agua regulada</text>
        <line x1="165" y1="258" x2="330" y2="288" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m10c)"/>
        <line x1="615" y1="258" x2="450" y2="288" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m10c)"/>
        <rect x="210" y="290" width="360" height="62" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="390" y="310" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">EL ESTADO PROTEGE</text>
        <text x="390" y="328" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">INDECOPI: sanciona colusiones y abusos · SUNASS y Osinergmin: regulan tarifas</text>
        <text x="390" y="346" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">donde no hay competencia, regula el Estado</text>
        <rect x="150" y="360" width="480" height="40" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="378" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="394" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">mercado central · juguerías · gasolineras · EPS Grau (agua, regulada)</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El espectro de estructuras, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) línea con flecha de muchos a uno; (2) casilla de competencia perfecta; (3) casillas de competencia monopolística y oligopolio; (4) casilla de monopolio y la flecha del control del precio. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Espectro de estructuras para la pizarra">
        <defs>
          <marker id="m10d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="60" y1="90" x2="640" y2="90" stroke="#20242c" stroke-width="1.8" marker-end="url(#m10d)"/>
        <text x="70" y="78" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: flecha de muchos vendedores a uno</text>
        <rect x="70" y="110" width="120" height="70" rx="7" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="130" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" font-weight="bold" fill="#3c6e3c">paso 2</text>
        <text x="130" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">perfecta: muchísimos</text>
        <text x="130" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">homogéneo</text>
        <rect x="210" y="110" width="120" height="70" rx="7" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="270" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" font-weight="bold" fill="#8a5a13">paso 3</text>
        <text x="270" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">monopolística:</text>
        <text x="270" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">diferenciado</text>
        <rect x="350" y="110" width="120" height="70" rx="7" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="410" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" font-weight="bold" fill="#1f3a5f">paso 3</text>
        <text x="410" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">oligopolio:</text>
        <text x="410" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">pocos grandes</text>
        <rect x="490" y="110" width="120" height="70" rx="7" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="550" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" font-weight="bold" fill="#7a1e1e">paso 4</text>
        <text x="550" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">monopolio:</text>
        <text x="550" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">uno solo</text>
        <text x="350" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">el control del precio aumenta de izquierda a derecha →</text>
        <text x="80" y="302" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Pregunta a la sección: ¿en qué casilla pondrían la feria, las juguerías, las gasolineras y el agua?</text>
        <text x="80" y="320" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Ejemplos ilustrativos para la clase.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Por qué en la feria casi todos cobran lo mismo y el agua lo fija una empresa?"<br>'
         '☐ Conectar: el tema 08 explicó el precio del mercado; hoy se estudia quién puede fijarlo.<br>'
         '☐ Anunciar el tema: competencia, estructuras y el papel del Estado.'),
        ("Bloque 1<br>(12 min)",
         '☐ Competencia y beneficios: precios menores, calidad, variedad.<br>'
         '☐ Producto homogéneo frente a producto diferenciado, con ejemplos del barrio.<br>'
         '☐ Tomador de precios: por qué el puesto de limones no cobra de más.'),
        ("Bloque 2<br>(13 min)",
         '☐ Las cuatro estructuras: perfecta, monopolística, oligopolio, monopolio.<br>'
         '☐ Dibujar el espectro paso a paso (Figura 2 de este documento).<br>'
         '☐ Primer check: clasificar dos mercados dictados por la sección.'),
        ("Bloque 3<br>(12 min)",
         '☐ Leer la tabla de mercados de Piura (Tabla 3 de este documento) y clasificar.<br>'
         '☐ ¿Quién fija el precio en cada estructura? Completar la tabla con la sección.<br>'
         '☐ Verificar: cada estudiante clasifica un mercado propio.'),
        ("Bloque 4<br>(9 min)",
         '☐ Poder de mercado y colusión: el cartel encubierto y el INDECOPI.<br>'
         '☐ Regulación de los servicios de un solo proveedor: SUNASS y Osinergmin.<br>'
         '☐ Errores frecuentes: confundir oligopolio con monopolio y olvidar la regulación.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Las cuatro estructuras (versión corta)",
         ["Estructura", "Vendedores", "Producto", "Precio"],
         [28, 22, 26, 24],
         [
             ("Perfecta", "Muchísimos", "Homogéneo", "Lo fija el mercado"),
             ("Monopolística", "Muchos", "Diferenciado", "Margen por marca"),
             ("Oligopolio", "Pocos grandes", "Igual o diferenciado", "Vigilancia mutua"),
             ("Monopolio", "Uno", "Sin sustitutos", "Lo fija el vendedor (regulado)"),
         ]),
        ("Tabla 3. Mercados de Piura (versión corta, datos de estudio)",
         ["Mercado", "Vendedores", "Estructura probable"],
         [34, 26, 40],
         [
             ("Limón del mercado central", "24 puestos", "Competencia perfecta"),
             ("Juguerías del centro", "15 locales", "Competencia monopolística"),
             ("Gasolineras de la avenida", "4 estaciones", "Oligopolio"),
             ("Agua potable", "1 empresa", "Monopolio regulado"),
         ]),
        ("Tabla 4. Beneficios de la competencia (versión corta)",
         ["Beneficio", "Por qué ocurre", "Ejemplo"],
         [28, 40, 32],
         [
             ("Precios menores", "Cada puesto teme perder la fila", "Frutas de temporada"),
             ("Mejor calidad", "El cliente compara", "Sazón de las juguerías"),
             ("Más variedad", "Cada vendedor se diferencia", "Menús y promociones"),
         ]),
        ("Tabla 5. El Estado y la competencia (versión corta)",
         ["Institución", "Función", "Ejemplo"],
         [26, 42, 32],
         [
             ("INDECOPI", "Sanciona colusiones y abusos de dominio", "Acuerdos secretos de precios"),
             ("SUNASS", "Revisa tarifas del agua", "Tarifa de la ciudad"),
             ("Osinergmin", "Supervisa electricidad y combustibles", "Estaciones de servicio"),
         ]),
    ]
    errores = [
        "Confundir oligopolio con monopolio. Corrección: oligopolio son pocos grandes; monopolio, un solo vendedor.",
        "Creer que en competencia perfecta cada puesto fija su precio. Corrección: es tomador de precios; el mercado fija.",
        "Olvidar la regulación de los servicios de un solo proveedor. Corrección: el agua se revisa con la SUNASS; electricidad y combustibles, con el Osinergmin.",
        "Ver la colusión como práctica aceptable. Corrección: el cartel encarece los precios y el INDECOPI lo sanciona.",
        "Confundir producto homogéneo con diferenciado. Corrección: homogéneo es idéntico; diferenciado distingue por marca o sazón.",
    ]
    preguntas = [
        "¿Qué mercado de tu zona tiene tantos vendedores que nadie puede cobrar de más?",
        "¿Qué diferencia a las juguerías de una cuadra entre sí?",
        "¿Por qué las gasolineras de la avenida cobran casi lo mismo?",
        "¿Quién protege al comprador cuando un proveedor no tiene rivales?",
    ]
    cotejo = [
        "Explicar la competencia y sus beneficios para el consumidor.",
        "Clasificar un mercado en una de las cuatro estructuras.",
        "Distinguir el tomador de precios del vendedor con poder de mercado.",
        "Explicar por qué se regulan los servicios de un solo proveedor.",
        "Identificar la colusión como práctica sancionada por el INDECOPI.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar la flecha del espectro primero y completar las cuatro casillas con ejemplos propuestos por la sección; cerrar el recuadro «donde no hay competencia, regula el Estado» con doble marco: es la idea que más se olvida.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que ubique cuatro mercados del barrio en las casillas antes de mostrar la tabla. Cerrar preguntando qué pasaría si una sola empresa comprara todas las gasolineras de la ciudad.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
