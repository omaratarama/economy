#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 12 — prácticas calificadas A/B/C, apuntes de pizarra y ensamblaje."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from ed_share import (doc_html, escribir, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_PRA, SUB_PRA, DOC_SEP, DOC_CUE, DOC_APU,
                      SUB_SEP, SUB_CUE, SUB_APU)
from generar_tema12 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)
from generar_tema11b import ID_SECCION, zona_docente_practica, VF

TIPOS_POND = (
    [("Opción múltiple", "0.5")] * 8
    + [("Verdadero o falso con justificación", "0.5")] * 4
    + [("Completar", "1")] * 2
    + [("Relacionar columnas", "2"),
       ("Interpretación de tabla", "2"),
       ("Ejercicio aplicado (decisión del consumidor)", "3"),
       ("Análisis de caso", "3"),
       ("Razonamiento (consumo responsable)", "1"),
       ("Razonamiento (explicación)", "1")]
)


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
    b.append('      <p><strong>Valor: 20 puntos.</strong> La prueba contiene 20 preguntas con formatos combinados. Lee con atención y muestra el procedimiento donde se pida. Los casos y ejercicios usan situaciones hipotéticas de estudio.</p>\n')
    b.append('    </div>\n')
    b.append('    <table class="datos-practica">\n')
    b.append('      <tr><td class="etiqueta">Apellidos y nombres</td><td>______________________________________________</td></tr>\n')
    b.append('      <tr><td class="etiqueta">Grado y sección</td><td>1.º ________ — Fecha: ______________</td></tr>\n')
    b.append('      <tr><td class="etiqueta">Nota</td><td><strong>__________ / 20</strong></td></tr>\n')
    b.append('    </table>\n')
    b.append(items_html)
    b.append(pond_html)
    b.append('  </section>\n')
    return "".join(b)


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


# ------------------------------------------------------------------
# PRÁCTICA A — Tema 12
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "Consumir responsablemente significa:", ["no gastar nunca el dinero.",
                                                        "gastar todo en las ofertas del día.",
                                                        "decidir con información, presupuesto y derechos.",
                                                        "comprar solo la marca más cara."], "0.5")
    h += OM(2, "Las tres preguntas del consumidor se aplican:", ["después de pagar, para arrepentirse.",
                                                                "solo en el supermercado.",
                                                                "solo en diciembre.",
                                                                "antes de comprar, en la pausa de la decisión."], "0.5")
    h += OM(3, "La publicidad 'crea deseos' cuando:", ["informa el precio del producto.",
                                                       "hace desear algo que antes no se necesitaba.",
                                                       "muestra la fecha de vencimiento.",
                                                       "cobra el impuesto de la boleta."], "0.5")
    h += OM(4, "El consumo impulsivo:", ["compra sin pausa y rompe el presupuesto.",
                                         "usa la lista de compras.",
                                         "compara precios entre puestos.",
                                         "pide la boleta en cada compra."], "0.5")
    h += OM(5, "La boleta:", ["es opcional y no sirve para nada.",
                              "respalda la garantía y el reclamo.",
                              "sube el precio del producto.",
                              "reemplaza al Indecopi."], "0.5")
    h += OM(6, "Si un producto falla y se tiene la boleta, el consumidor:", ["lo tira y compra otro en silencio.",
                                                                            "lo regala para no discutir.",
                                                                            "olvida el asunto por apuro.",
                                                                            "pide la garantía y reclama ante el Indecopi si hace falta."], "0.5")
    h += OM(7, "Reusar botellas y reciclar residuos:", ["son gastos innecesarios.",
                                                        "son deudas del barrio.",
                                                        "cuidan el bolsillo y el ambiente.",
                                                        "son temas de publicidad."], "0.5")
    h += OM(8, "Comprar en el mercado del barrio:", ["fortalece la economía local.",
                                                     "daña la economía del barrio.",
                                                     "es siempre informal.",
                                                     "exige fiar cada compra."], "0.5")
    h += VF(9, "El consumo responsable es decidir mejor, no dejar de consumir.")
    h += VF(10, "Toda oferta es una oportunidad que conviene comprar.")
    h += VF(11, "Comparar precios es parte de la pausa del consumidor responsable.")
    h += VF(12, "El fiado sin registro es una buena forma de controlar el gasto.")
    h += AP(13, "Completa: La compra no planificada que responde a un deseo del momento es el consumo " + LINEA() + ".", "1")
    h += AP(14, "Completa: La institución que protege al consumidor en el Perú es el " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Impulso ( )</td><td>A. Compra sin planificación.</td></tr>'
           '<tr><td>2. Lista de compras ( )</td><td>B. Plan escrito que frena el antojo.</td></tr>'
           '<tr><td>3. Boleta ( )</td><td>C. Respaldo del reclamo.</td></tr>'
           '<tr><td>4. Garantía ( )</td><td>D. Cambio o reparación del producto defectuoso.</td></tr>'
           '<tr><td>5. Indecopi ( )</td><td>E. Protección del consumidor.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Descripción</th><th>Marzo (impulsivo)</th><th>Abril (planificado)</th></tr>\n'
              '        <tr><td>Gasto mensual en antojos (S/)</td><td>120</td><td>70</td></tr>'
              '<tr><td>Compras con pausa de las tres preguntas</td><td>0 de 24</td><td>18 de 21</td></tr>'
              '<tr><td>Boletas pedidas</td><td>2</td><td>19</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el registro mensual de antojos de un estudiante y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Calcula la brecha entre marzo y abril. (1) (b) ¿Qué significa esa brecha para su meta de ahorro? (0.5) (c) ¿Qué hábitos explican el cambio de abril? (0.5)</p>\n')
    h += AP(17, "Un estudiante compra agua embotellada a S/1.50 cada día de clase (20 días al mes). (a) Calcula su gasto mensual. (1) (b) Si usa una botella reutilizable de S/12, ¿cuánto ahorra el primer mes? (1.5) (c) ¿Cuánto ahorra en los meses siguientes y qué meta podría financiar? (0.5)", "3")
    h += AP(18, "Carla ve zapatillas 'solo hoy S/80'; tiene ahorrados S/60 y su meta son los útiles escolares (S/90). Aplica las tres preguntas del consumidor, identifica el problema económico y decide con razones.", "3")
    h += AP(19, "Explica el dicho 'lo barato que se rompe sale caro' con el concepto de precio y valor.", "1")
    h += AP(20, "¿Por qué pedir la boleta protege al consumidor y también al país?", "1")
    return h


SOL_A = [
    ("C", "El consumo responsable decide con información, respeta el presupuesto y ejerce derechos; no es no gastar ni gastar en ofertas."),
    ("D", "La pausa de las tres preguntas ocurre antes de la compra; después ya es arrepentimiento."),
    ("B", "El deseo creado nace del anuncio; informar el precio o el vencimiento es información legítima."),
    ("A", "El impulso decide en el momento, sin pausa ni lista, y vacía el presupuesto."),
    ("B", "La boleta es el comprobante que activa garantía y reclamo."),
    ("D", "Con boleta corresponde garantía y, si el establecimiento no responde, el reclamo ante el Indecopi."),
    ("C", "Reusar y reciclar reducen compras evitables y residuos: cuidan el bolsillo y el ambiente."),
    ("A", "Cada compra local sostiene el empleo e ingresos del barrio y la región."),
    ("V", "El consumo es necesario para la vida; lo que se mejora es la decisión, no la existencia del consumo."),
    ("F", "La oferta solo conviene si hay necesidad. Corrección: comprar por oferta sin necesidad es un deseo creado."),
    ("V", "Comparar es la tercera pregunta del consumidor: hay mejor opción de precio y calidad."),
    ("F", "Es lo contrario. Corrección: el fiado sin registro olvida deudas y rompe el presupuesto; se registra o se evita."),
    ("impulsivo", "Compra no planificada por un deseo del momento."),
    ("Indecopi", "Institución de protección del consumidor en el Perú."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Impulso (A), lista (B), boleta (C), garantía (D), Indecopi (E). Cada letra se usa una sola vez."),
    ("(a) 120 − 70 = S/50; (b) es el ahorro mensual que financia su meta; (c) la lista de compras, la pausa de las tres preguntas y pedir la boleta",
     "(a) La brecha entre ambos meses. (b) S/50 mensuales se convierten en ahorro disponible. (c) Los hábitos de abril: pausa, lista y boleta; se admite cualquier combinación equivalente."),
    ("Respuesta esperada",
     "(a) 20 × 1.50 = S/30. (b) 30 − 12 = S/18 el primer mes. (c) S/30 mensuales después; puede financiar su meta de ahorro o los útiles. Se admite cualquier meta razonable."),
    ("Respuesta esperada",
     "Problema: el costo de oportunidad de un deseo frente a la meta. ¿Lo necesita? No; tiene zapatillas. ¿Puede pagarlo sin romper el presupuesto? S/80 superan sus S/60 y abandonan la meta de S/90. ¿Hay mejor opción? Comparar después sin la presión del 'solo hoy'. Decisión razonada: esperar y mantener la meta; si luego la desea y el presupuesto lo permite, la planifica."),
    ("Respuesta esperada",
     "El precio es lo que se paga hoy; el valor es la utilidad y duración del producto. Lo barato que se rompe obliga a comprar dos veces y sale más caro que el producto de calidad comprado una vez."),
    ("Respuesta esperada",
     "Al consumidor: activa la garantía y el reclamo. Al país: la boleta registra la venta, alimenta el circuito tributario y financia servicios públicos. Se admite cualquier explicación equivalente."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 12
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El consumidor informado:", ["compra rápido para no perder la oferta.",
                                            "compara, pregunta y planifica antes de comprar.",
                                            "confía solo en los anuncios.",
                                            "fiar siempre en la bodega."], "0.5")
    h += OM(2, "La pausa de las tres preguntas:", ["convierte el impulso en decisión informada.",
                                                   "reemplaza al presupuesto.",
                                                   "solo funciona en tiendas grandes.",
                                                   "prohíbe las compras."], "0.5")
    h += OM(3, "Un deseo creado:", ["nace de una necesidad básica de la familia.",
                                    "se paga con la boleta.",
                                    "es siempre más barato.",
                                    "nace del anuncio, no de una necesidad previa."], "0.5")
    h += OM(4, "El costo de oportunidad de comprar un antojo es:", ["el impuesto de la boleta.",
                                                                    "el precio del antojo.",
                                                                    "lo que se deja de comprar con ese dinero.",
                                                                    "la oferta del mes siguiente."], "0.5")
    h += OM(5, "Antes de reclamar por un producto fallado conviene:", ["tener la boleta de la compra.",
                                                                      "tirar la boleta para no perderla.",
                                                                      "esperar al año siguiente.",
                                                                      "fiar otro producto."], "0.5")
    h += OM(6, "El consumo sostenible en el verano:", ["enciende más ventiladores.",
                                                       "deja las fugas para después.",
                                                       "ahorra agua y luz para bajar los gastos fijos.",
                                                       "compra más botellas desechables."], "0.5")
    h += OM(7, "La lista de compras:", ["es un papel que se tira en el mercado.",
                                        "reemplaza a la boleta.",
                                        "solo sirve en diciembre.",
                                        "es el plan escrito que frena el antojo."], "0.5")
    h += OM(8, "Comprar directo al artesano en la feria de Catacaos:", ["sube los precios del barrio.",
                                                                       "sostiene el precio justo y la economía local.",
                                                                       "es un hábito impulsivo.",
                                                                       "reemplaza al Indecopi."], "0.5")
    h += VF(9, "El consumo responsable significa no consumir nunca.")
    h += VF(10, "El deseo creado nace después del anuncio; la necesidad existía antes.")
    h += VF(11, "La publicidad siempre informa con veracidad y sin urgencias.")
    h += VF(12, "La boleta alimenta el circuito tributario y protege el reclamo.")
    h += AP(13, "Completa: Lo que se deja de comprar al elegir otra cosa con el mismo dinero es el costo de " + LINEA() + ".", "1")
    h += AP(14, "Completa: Comprar en el mercado y las ferias de la comunidad es consumo " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Consumidor ( )</td><td>A. Decide qué y cuánto consumir.</td></tr>'
           '<tr><td>2. Publicidad ( )</td><td>B. Persuade y puede crear deseos.</td></tr>'
           '<tr><td>3. Costo de oportunidad ( )</td><td>C. Lo que se deja de comprar.</td></tr>'
           '<tr><td>4. Garantía ( )</td><td>D. Reparación o cambio del producto.</td></tr>'
           '<tr><td>5. Reclamo ( )</td><td>E. Petición formal ante la falla.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Gasto impulsivo (S/)</th><th>Gasto planificado (S/)</th><th>Ahorro (S/)</th></tr>\n'
              '        <tr><td>1</td><td>30</td><td>20</td><td>10</td></tr>'
              '<tr><td>2</td><td>35</td><td>15</td><td>20</td></tr>'
              '<tr><td>3</td><td>25</td><td>20</td><td>5</td></tr>'
              '<tr><td>4</td><td>30</td><td>15</td><td>15</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el registro semanal de antojos de un estudiante y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Calcula los totales del mes de cada columna. (1) (b) ¿Qué semana muestra el mejor control y cuánto ahorró? (0.5) (c) ¿Qué regla explica la columna planificada? (0.5)</p>\n')
    h += AP(17, "Un estudiante gasta en promedio S/40 al mes en antojos impulsivos y propone un plan de S/6 semanales con lista y pausa. (a) Calcula su gasto planificado mensual. (1) (b) ¿Cuánto libera al mes y cuánto en cuatro meses? ¿Qué meta podría financiar? (1.5) (c) ¿Por qué no conviene fiar el antojo de la semana? (0.5)", "3")
    h += AP(18, "Una familia compró una licuadora 'en oferta' sin pedir boleta; falló a la semana y el establecimiento no la reconoce. Identifica el problema económico, explica qué se perdió al no pedir boleta y describe los pasos que la boleta habría activado.", "3")
    h += AP(19, "Diferencia precio y valor con un ejemplo de tu casa.", "1")
    h += AP(20, "¿Cómo defiende el presupuesto del Tema 10 al consumidor frente a un deseo creado?", "1")
    return h


SOL_B = [
    ("B", "El consumidor informado compara, pregunta y planifica; el resto describe impulsos o malentendidos."),
    ("A", "La pausa convierte el antojo en decisión: comprar, esperar, comparar o no comprar."),
    ("D", "El deseo creado nace del anuncio; la necesidad existía antes de la publicidad."),
    ("C", "Costo de oportunidad: lo que se deja de comprar al elegir otra cosa con el mismo dinero."),
    ("A", "La boleta es el respaldo del reclamo; sin ella, la garantía es difícil de activar."),
    ("C", "Ahorrar agua y luz en el verano baja los gastos fijos y cuida recursos."),
    ("D", "La lista de compras es el plan escrito que frena el antojo en el mercado."),
    ("B", "Comprar directo al artesano protege el precio justo y sostiene la economía local."),
    ("F", "Es al revés. Corrección: el consumo es necesario; lo responsable es decidir mejor con información y presupuesto."),
    ("V", "La necesidad precede al anuncio; el deseo creado es producto de la publicidad."),
    ("F", "No siempre. Corrección: la publicidad puede exagerar y crear urgencias; se lee con criterio y se compara."),
    ("V", "La boleta registra la venta (tributación) y activa garantía y reclamo."),
    ("oportunidad", "Costo de oportunidad: lo que se deja de comprar."),
    ("local", "Consumo que fortalece la economía de la comunidad."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Consumidor (A), publicidad (B), costo de oportunidad (C), garantía (D), reclamo (E). Cada letra se usa una sola vez."),
    ("(a) impulsivo: 120; planificado: 70; (b) la semana 2, con S/20 de ahorro; (c) la lista y la pausa de las tres preguntas",
     "(a) 30+35+25+30 = 120 y 20+15+20+15 = 70. (b) La semana 2 tiene el menor gasto planificado y el mayor ahorro. (c) Cualquier regla equivalente: lista semanal, pausa, presupuesto de antojos."),
    ("Respuesta esperada",
     "(a) 4 × 6 = S/24. (b) Libera S/16 al mes; en cuatro meses, S/64: puede financiar los útiles o una parte de la meta de ahorro. (c) El fiado del antojo es deuda por un deseo: sin registro rompe el presupuesto siguiente. Se admite cualquier meta razonable."),
    ("Respuesta esperada",
     "Problema: pérdida de derechos por falta de comprobante. Al no pedir boleta se perdió el respaldo de la garantía y del reclamo. La boleta habría activado: cambio o reparación en el establecimiento y, si no respondía, el reclamo ante el Indecopi."),
    ("Respuesta esperada",
     "El precio es lo que se paga hoy; el valor es la utilidad y duración. Ejemplo: una mochila barata que se rompe en dos meses frente a una de calidad que dura el año. Se admite cualquier ejemplo equivalente."),
    ("Respuesta esperada",
     "El presupuesto asigna primero las necesidades y define cuánto se puede gastar en deseos; el deseo creado que no está en el plan no pasa el filtro de la pausa. Se admite cualquier explicación equivalente."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 12
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "Consumir es:", ["usar bienes y servicios para satisfacer necesidades y deseos.",
                                "producir para el mercado.",
                                "guardar dinero sin destino.",
                                "cobrar por un servicio."], "0.5")
    h += OM(2, "La pausa del consumidor se compone de:", ["dos descuentos y una oferta.",
                                                          "tres preguntas sobre necesidad, capacidad y opción.",
                                                          "cuanto más rápida, mejor.",
                                                          "la opinión del vendedor."], "0.5")
    h += OM(3, "El deseo creado:", ["sostiene la vida de la familia.",
                                    "se apaga cuando pasa el anuncio, si no se compra.",
                                    "es una necesidad básica.",
                                    "se paga con la garantía."], "0.5")
    h += OM(4, "La boleta:", ["sube el precio de la compra.",
                              "es solo para tiendas grandes.",
                              "reemplaza al presupuesto.",
                              "es comprobante y respaldo del reclamo."], "0.5")
    h += OM(5, "El Indecopi:", ["fija los precios del mercado.",
                                "vende productos con garantía.",
                                "es la caja de ahorros del Estado.",
                                "protege al consumidor y atiende reclamos."], "0.5")
    h += OM(6, "Reusar cuadernos y botellas:", ["aumenta las compras del mes.",
                                                "reduce compras evitables y residuos.",
                                                "es un hábito impulsivo.",
                                                "es tarea del vendedor."], "0.5")
    h += OM(7, "El consumo local:", ["sostiene el empleo del barrio y la región.",
                                     "debilita a los artesanos.",
                                     "exige fiar cada compra.",
                                     "es igual al consumo impulsivo."], "0.5")
    h += OM(8, "La oferta 'solo hoy':", ["garantiza el mejor precio de la ciudad.",
                                         "es información neutral.",
                                         "crea urgencia para inducir el impulso.",
                                         "protege al consumidor."], "0.5")
    h += VF(9, "Cada compra tiene un costo de oportunidad en el presupuesto.")
    h += VF(10, "El Indecopi es la caja de ahorros del Estado.")
    h += VF(11, "La lista de compras es la versión familiar de la pausa.")
    h += VF(12, "El consumo local debilita la economía del barrio.")
    h += AP(13, "Completa: El uso de bienes y servicios para satisfacer necesidades y deseos es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: Pedir la " + LINEA() + " en cada compra protege el reclamo y ordena el gasto.", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Necesidad ( )</td><td>A. Prioridad que sostiene la vida.</td></tr>'
           '<tr><td>2. Deseo creado ( )</td><td>B. Nace del anuncio.</td></tr>'
           '<tr><td>3. Boleta ( )</td><td>C. Respaldo del reclamo.</td></tr>'
           '<tr><td>4. Indecopi ( )</td><td>D. Protección del consumidor.</td></tr>'
           '<tr><td>5. Consumo local ( )</td><td>E. Fortalece la economía del barrio.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Antojos sin pausa (S/)</th><th>Antojos con pausa (S/)</th></tr>\n'
              '        <tr><td>1</td><td>28</td><td>18</td></tr>'
              '<tr><td>2</td><td>32</td><td>16</td></tr>'
              '<tr><td>3</td><td>26</td><td>18</td></tr>'
              '<tr><td>4</td><td>34</td><td>18</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el registro semanal de antojos de una estudiante y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Calcula los totales del mes de cada columna. (1) (b) ¿Cuánto ahorró al aplicar la pausa? (0.5) (c) Menciona dos hábitos que explican la columna con pausa. (0.5)</p>\n')
    h += AP(17, "Una estudiante compra botellas de agua a S/1.50 por día de clase (15 días al mes). (a) Calcula su gasto mensual. (1) (b) Si usa una botella reutilizable de S/12, ¿cuánto ahorra el primer mes? (1.5) (c) ¿Cuánto ahorra en los meses siguientes? (0.5)", "3")
    h += AP(18, "Luis deseaba audífonos 'solo hoy S/45' y decidió esperar. Una semana después encontró audífonos similares de mejor calidad a S/30 en el mercado. Identifica el problema económico y explica qué enseñanza deja la pausa.", "3")
    h += AP(19, "¿Por qué el consumo sostenible reduce también los gastos fijos de la familia?", "1")
    h += AP(20, "Concluye con tus palabras la frase 'consumir bien también es ahorrar'.", "1")
    return h


SOL_C = [
    ("A", "El consumo es el uso de bienes y servicios para necesidades y deseos; producir y cobrar son otras funciones."),
    ("C", "Las tres preguntas: ¿lo necesito?, ¿puedo pagarlo?, ¿hay mejor opción?"),
    ("B", "El deseo creado pierde fuerza cuando pasa el estímulo del anuncio; la necesidad sigue."),
    ("D", "La boleta es el comprobante que activa garantía y reclamo."),
    ("D", "El Indecopi es la institución de protección del consumidor, no fija precios ni ahorra dinero."),
    ("B", "Reusar reduce compras evitables y residuos: es hábito sostenible."),
    ("A", "Cada compra local sostiene el empleo e ingresos de la comunidad."),
    ("C", "La urgencia artificial ('solo hoy') es la técnica clásica del impulso."),
    ("V", "El dinero gastado en una compra ya no está disponible para otra: costo de oportunidad."),
    ("F", "Es una confusión. Corrección: el Indecopi es la institución que protege al consumidor y atiende reclamos."),
    ("V", "La lista escrita aplica la pausa en la compra familiar."),
    ("F", "Es lo contrario. Corrección: el consumo local fortalece la economía del barrio y a sus artesanos."),
    ("consumo", "Uso de bienes y servicios para necesidades y deseos."),
    ("boleta", "Comprobante que respalda reclamos y ordena el gasto."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Necesidad (A), deseo creado (B), boleta (C), Indecopi (D), consumo local (E). Cada letra se usa una sola vez."),
    ("(a) sin pausa: 120; con pausa: 70; (b) S/50 al mes; (c) la lista de compras y las tres preguntas (u otros hábitos equivalentes)",
     "(a) 28+32+26+34 = 120 y 18+16+18+18 = 70. (b) La brecha de S/50 es el ahorro. (c) Cualquier par de hábitos equivalentes."),
    ("Respuesta esperada",
     "(a) 15 × 1.50 = S/22.50. (b) 22.50 − 12 = S/10.50 el primer mes. (c) S/22.50 en los meses siguientes."),
    ("Respuesta esperada",
     "Problema: el apuro inducido por la oferta. Al esperar, Luis comparó precio y calidad sin la presión del 'solo hoy' y compró mejor por menos. Enseñanza: la pausa revela opciones que el impulso esconde; se admite cualquier análisis equivalente."),
    ("Respuesta esperada",
     "Ahorrar agua y luz baja los recibos del verano: el recibo menor es gasto fijo liberado que puede ir al presupuesto de necesidades o al ahorro."),
    ("Respuesta esperada",
     "Consumir con pausa, lista y comparación libera dinero del impulso y lo convierte en ahorro para las metas; consumir bien termina en ahorro, no en arrepentimiento. Se admite cualquier conclusión equivalente."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 12
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: del impulso al consumo responsable.</strong> El anuncio y el antojo empujan; la pausa de las tres preguntas abre la decisión; el resultado es un consumo que cuida el bolsillo, los derechos y la economía local. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual de consumo responsable">
        <defs>
          <marker id="m12c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="270" y="14" width="240" height="42" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13.5" font-weight="bold" fill="#7a1e1e">IMPULSO: anuncio y antojo</text>
        <line x1="390" y1="56" x2="390" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m12c)"/>
        <rect x="240" y="94" width="300" height="88" rx="10" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="390" y="118" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">LA PAUSA: tres preguntas</text>
        <text x="390" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">¿Lo necesito?</text>
        <text x="390" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">¿Puedo pagarlo sin romper el presupuesto?</text>
        <text x="390" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">¿Hay mejor opción de precio y calidad?</text>
        <line x1="300" y1="182" x2="210" y2="222" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m12c)"/>
        <line x1="480" y1="182" x2="570" y2="222" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m12c)"/>
        <rect x="30" y="224" width="270" height="72" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="165" y="246" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">DECISIÓN RESPONSABLE</text>
        <text x="165" y="266" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">comprar con lista · esperar · comparar</text>
        <text x="165" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">pedir la boleta en cada compra</text>
        <rect x="480" y="224" width="270" height="72" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="615" y="246" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">RESULTADO</text>
        <text x="615" y="266" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">bolsillo sano · derechos protegidos</text>
        <text x="615" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">ahorro para la meta · ambiente cuidado</text>
        <line x1="165" y1="296" x2="330" y2="330" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m12c)"/>
        <line x1="615" y1="296" x2="450" y2="330" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m12c)"/>
        <rect x="230" y="332" width="320" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="352" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">CONSUMO RESPONSABLE</text>
        <text x="390" y="370" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">decisión informada + presupuesto + derechos + hábitos sostenibles</text>
        <text x="390" y="394" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#4a5361">La diferencia entre consumir bien y mal está en la pausa, no en el monto.</text>
      </svg>
    </figure>'''

def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El gasto de antojos, dibujado paso a paso.</strong> Cómo dibujarlo: (1) ejes: soles (vertical) y meses (horizontal); (2) barra del mes impulsivo (S/120) y del mes planificado (S/70); (3) marcar la brecha; (4) leerla: S/50 se convierten en ahorro. Interpretación: la pausa no cuesta dinero, lo libera. Datos de estudio.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Gasto de antojos para la pizarra">
        <defs>
          <marker id="m12d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="270" x2="640" y2="270" stroke="#20242c" stroke-width="1.6" marker-end="url(#m12d)"/>
        <line x1="70" y1="270" x2="70" y2="30" stroke="#20242c" stroke-width="1.6" marker-end="url(#m12d)"/>
        <text x="60" y="46" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 1: ejes</text>
        <text x="340" y="304" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" fill="#20242c">Gasto mensual de antojos (datos de estudio)</text>
        <rect x="180" y="30" width="90" height="240" fill="#7a1e1e"/>
        <text x="225" y="23" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#7a1e1e">120</text>
        <text x="225" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">paso 2: mes impulsivo</text>
        <rect x="430" y="130" width="90" height="140" fill="#3c6e3c"/>
        <text x="475" y="123" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#3c6e3c">70</text>
        <text x="475" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">paso 2: mes planificado</text>
        <line x1="280" y1="100" x2="420" y2="100" stroke="#8b97a8" stroke-width="1.2" stroke-dasharray="4,4"/>
        <text x="350" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">paso 3: brecha S/50</text>
        <text x="90" y="322" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#3c6e3c">paso 4: la brecha es el ahorro — la pausa libera dinero</text>
      </svg>
    </figure>'''

def apuntes_body():
    b = ['  <section class="parte parte-primera" id="apuntes">\n']
    b.append('    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente lleva a la pizarra durante la clase del Tema 12: la secuencia sugerida con apuntes por checks, el mapa conceptual del tema, los gráficos esenciales para dibujar en la pizarra y las tablas cortas comparativas. No sustituye a la separata: el estudiante estudia con separata.html, practica con cuestionario.html y se evalúa con practica_A.html, practica_B.html o practica_C.html.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>1. Secuencia de la clase y apuntes por checks</h3>\n')
    b.append('    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al cerrar el bloque. Los tiempos son orientativos y se ajustan al ritmo de la sección.</p>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 1. Guion de la clase por bloques (apuntes por checks)</caption>\n')
    b.append('      <tr><th style="width:16%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:11%;">Marca al cerrar</th></tr>\n')
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué compraste la última vez que no estaba en tu lista?" Concluir: el impulso decide rápido y se arrepiente después.<br>'
         '☐ Conectar con los temas anteriores: el gasto de antojos compite con la meta de ahorro del presupuesto.<br>'
         '☐ Anunciar el tema: consumir es decidir; hoy aprendemos a decidir mejor.'),
        ("Bloque 1<br>(12 min)",
         '☐ Definir consumo y consumidor en la pizarra, con el costo de oportunidad de cada compra.<br>'
         '☐ Escribir las tres preguntas del consumidor y aplicarlas a un caso del aula.<br>'
         '☐ Subrayar: la pausa convierte el impulso en decisión.'),
        ("Bloque 2<br>(13 min)",
         '☐ La publicidad: informar frente a crear deseos; ejemplos de ofertas "solo hoy" de la sección.<br>'
         '☐ Distinguir en la pizarra necesidad, deseo y deseo creado con tres ejemplos locales.<br>'
         '☐ Cerrar el bloque: el presupuesto funciona como filtro del deseo creado.'),
        ("Bloque 3<br>(12 min)",
         '☐ Derechos del consumidor: información, boleta, garantía y reclamo (Tabla 4).<br>'
         '☐ El Indecopi en la pizarra: qué reclama, dónde y con qué documento.<br>'
         '☐ Ejemplo aplicado: la plancha dañada con boleta (separata, ejercicio 3).'),
        ("Bloque 4<br>(9 min)",
         '☐ Hábitos sostenibles: agua, luz, reuso y reciclaje (Tabla 5) con casos del verano piurano.<br>'
         '☐ Dibujar el gasto de antojos (Figura 2 de este documento) y leer la brecha de S/50.<br>'
         '☐ Aplicar a Piura: botella reutilizable, Mercado Modelo y feria de Catacaos.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    for bloque, pts in guion:
        b.append(f'      <tr>\n        <td>{bloque}</td>\n        <td>{pts}</td>\n        <td>☐</td>\n      </tr>')
    b.append('\n    </table>\n')
    b.append('\n    <h3>2. Mapa conceptual del tema</h3>\n')
    b.append(figura1_apu())
    b.append('\n')
    b.append('    <p>Uso en pizarra: dibujar primero la caja del impulso y preguntar qué ofertas vieron esta semana; seguir la flecha hacia la pausa y hacer responder las tres preguntas en voz alta. Encerrar "la pausa convierte el impulso en decisión" en un recuadro doble: es la idea que más se olvida en los casos de examen.</p>\n')
    b.append('    <h3>3. Gráficos esenciales para la pizarra</h3>\n')
    b.append(figura2_apu())
    b.append('\n')
    b.append('    <p>Indicación de dibujo: preguntar a la sección cuánto creen que se gasta en antojos sin pausa (anotar estimaciones) y mostrar la barra real del ejemplo; luego preguntar qué harían con los S/50 liberados (destinarlos a la meta de ahorro del tema anterior). Cerrar con la regla: la pausa no cuesta dinero, lo libera.</p>\n')
    b.append('    <h3>4. Tablas cortas para copiar en la pizarra</h3>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 2. Las tres preguntas del consumidor (versión corta)</caption>\n')
    b.append('<tr><th style="width:36%;">Pregunta</th><th style="width:64%;">¿Qué evita?</th></tr>\n')
    b.append('<tr><td>¿Lo necesito o solo lo deseo?</td><td>El deseo creado por la publicidad</td></tr>\n')
    b.append('<tr><td>¿Puedo pagarlo sin romper el presupuesto?</td><td>El déficit y el fiado innecesario</td></tr>\n')
    b.append('<tr><td>¿Hay mejor opción de precio y calidad?</td><td>Pagar de más por apuro</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 3. Necesidad frente a impulso (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Aspecto</th><th style="width:36%;">Consumo por necesidad</th><th style="width:36%;">Consumo impulsivo</th></tr>\n')
    b.append('<tr><td>¿Qué lo guía?</td><td>Presupuesto y lista</td><td>Antojo y oferta</td></tr>\n')
    b.append('<tr><td>¿Hay pausa?</td><td>Sí</td><td>No</td></tr>\n')
    b.append('<tr><td>Ejemplo</td><td>Canasta con lista</td><td>Golosina por la ventana</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 4. Derechos del consumidor (versión corta)</caption>\n')
    b.append('<tr><th style="width:26%;">Derecho</th><th style="width:74%;">Ejemplo</th></tr>\n')
    b.append('<tr><td>Información clara</td><td>Leer precio, contenido y vencimiento</td></tr>\n')
    b.append('<tr><td>Boleta</td><td>Pedirla en cada compra</td></tr>\n')
    b.append('<tr><td>Garantía</td><td>Cambio o reparación del producto defectuoso</td></tr>\n')
    b.append('<tr><td>Reclamo</td><td>En el establecimiento o ante el Indecopi</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 5. Hábitos sostenibles (versión corta)</caption>\n')
    b.append('<tr><th style="width:30%;">Hábito</th><th style="width:70%;">Beneficio</th></tr>\n')
    b.append('<tr><td>Ahorrar agua y luz</td><td>Gastos fijos menores y recursos cuidados</td></tr>\n')
    b.append('<tr><td>Reusar botellas y cuadernos</td><td>Menos compras evitables y residuos</td></tr>\n')
    b.append('<tr><td>Reciclar</td><td>Menos basura y materiales que vuelven al uso</td></tr>\n')
    b.append('<tr><td>Comprar local</td><td>Empleo e ingresos del barrio y la región</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>5. Errores frecuentes y preguntas para la clase</h3>\n')
    b.append('    <p>Checks de puntos que el docente debe corregir o enfatizar durante la explicación:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Creer que el consumo responsable es no consumir. Corrección: es decidir mejor, con información y presupuesto.</li>\n')
    b.append('      <li>☐ Comprar toda oferta. Corrección: la oferta solo conviene si hay necesidad; sin ella es deseo creado.</li>\n')
    b.append('      <li>☐ Confundir precio con valor. Corrección: lo barato que se rompe sale caro.</li>\n')
    b.append('      <li>☐ Comprar sin boleta. Corrección: la boleta activa garantía y reclamo y ordena el gasto.</li>\n')
    b.append('      <li>☐ Fiar el antojo sin registro. Corrección: el fiado es deuda; se registra o se evita.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <p>Preguntas para promover el razonamiento (usar una o dos por clase):</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ ¿Qué anuncio de esta semana creó un deseo que no tenías el lunes?</li>\n')
    b.append('      <li>☐ ¿Qué libraría tu presupuesto si aplicaras las tres preguntas durante un mes?</li>\n')
    b.append('      <li>☐ La botella reutilizable, ¿es gasto o inversión? ¿En cuántas semanas se recupera?</li>\n')
    b.append('      <li>☐ ¿Por qué comprar directo al artesano de Catacaos es consumo local y no impulsivo?</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>\n')
    b.append('    <p>Al terminar la clase, el estudiante debe poder:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Distinguir consumo por necesidad, consumo impulsivo y deseo creado, con ejemplos propios.</li>\n')
    b.append('      <li>☐ Aplicar las tres preguntas del consumidor antes de una compra real o simulada.</li>\n')
    b.append('      <li>☐ Explicar la diferencia entre precio y valor con un ejemplo.</li>\n')
    b.append('      <li>☐ Mencionar sus derechos de consumidor y el papel del Indecopi, con la boleta como respaldo.</li>\n')
    b.append('      <li>☐ Proponer un hábito de consumo sostenible aplicable a su casa esta semana.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# Ensamblaje y verificación rápida
# ------------------------------------------------------------------
def main():
    errores = []
    from generar_tema12 import CUE_A
    dist_cue = dist_letras([x[5] for x in CUE_A])
    if dist_cue != {"A": 4, "B": 3, "C": 4, "D": 3}:
        errores.append(f"cuestionario: distribución de claves {dist_cue}")

    cuerpos = {}
    cue_body, dist = cuestionario_body()
    cuerpos["cuestionario.html"] = doc_html(NUM, NOMBRE, DOC_CUE, SUB_CUE, cue_body)
    cuerpos["separata.html"] = doc_html(NUM, NOMBRE, DOC_SEP, SUB_SEP, separata_body())

    for letra, items, sol in (("A", practica_A_items(), SOL_A),
                              ("B", practica_B_items(), SOL_B),
                              ("C", practica_C_items(), SOL_C)):
        cuerpo = practica_body(letra, items, pond_table(letra))
        zona = zona_docente_practica(letra, sol)
        cuerpos[f"practica_{letra}.html"] = doc_html(NUM, NOMBRE, DOC_PRA[letra], SUB_PRA[letra], cuerpo + "\n" + zona)
        keys = [s[0] for s in sol[:8]]
        d = dist_letras(keys)
        if d != {"A": 2, "B": 2, "C": 2, "D": 2}:
            errores.append(f"practica_{letra}: claves OM {d}")
        if len(sol) != 20:
            errores.append(f"practica_{letra}: solucionario {len(sol)} filas")

    cuerpos["apuntes_pizarra.html"] = doc_html(NUM, NOMBRE, DOC_APU, SUB_APU, apuntes_body(), dirigido=True)

    if len(re.findall(r'<ul class="alternativas">', cuerpos["cuestionario.html"])) != 14:
        errores.append("cuestionario: listas OM != 14")
    msc = re.search(r'id="sol-cuest".*?</table>', cuerpos["cuestionario.html"], re.S)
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
    for nombre, html in cuerpos.items():
        comprobar_prohibidos(html, nombre)

    if errores:
        for e in errores:
            print(" - " + e)
        raise SystemExit("COMPROBACIONES INTERNAS FALLIDAS")

    resumen = escribir(CARPETA, cuerpos)
    for k, v in resumen.items():
        print(f"{k}: {v} bytes")
    print("Tema 12 generado.")


if __name__ == "__main__":
    main()
