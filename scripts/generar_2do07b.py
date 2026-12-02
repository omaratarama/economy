#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 07 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do07 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (tabla y curva de oferta)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (ley de la oferta)", "1"),
    ("Razonamiento (movimiento y desplazamiento)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 07 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La oferta es la cantidad que los vendedores:", ["están dispuestos y en capacidad de ofrecer a los distintos precios.",
                                                                 "desean comprar cuando el precio sube.",
                                                                 "gastan para producir su mercadería.",
                                                                 "reciben del Estado por cosechar."], "0.5")
    h += OM(2, "La ley de la oferta establece que, ante un precio mayor:", ["los compradores se retiran del mercado.",
                                                                            "se ofrece mayor cantidad del producto.",
                                                                            "se ofrece menor cantidad del producto.",
                                                                            "el producto desaparece de las casetas."], "0.5")
    h += OM(3, "Con precio en el eje vertical y cantidad en el horizontal, la curva de oferta:", ["baja de izquierda a derecha.",
                                                                                                  "es una línea plana.",
                                                                                                  "sube de izquierda a derecha.",
                                                                                                  "dibuja un círculo."], "0.5")
    h += OM(4, "La curva de oferta se construye suponiendo que:", ["los demás factores se mantienen constantes (ceteris paribus).",
                                                                    "el precio cambia cada día.",
                                                                    "la demanda se duplica cada semana.",
                                                                    "el vendedor no quiere ganar."], "0.5")
    h += OM(5, "Si solo cambia el precio del producto, en el gráfico se observa:", ["un desplazamiento de la curva a la derecha.",
                                                                                     "un desplazamiento de la curva a la izquierda.",
                                                                                     "una nueva curva paralela.",
                                                                                     "un movimiento a lo largo de la misma curva."], "0.5")
    h += OM(6, "El fertilizante baja de precio y el agricultor cosecha más: la curva de oferta:", ["se desplaza a la derecha.",
                                                                                                    "se desplaza a la izquierda.",
                                                                                                    "se mantiene sin cambio.",
                                                                                                    "cambia de eje."], "0.5")
    h += OM(7, "Una helada que daña la cosecha de un valle desplaza la oferta:", ["a la derecha: se ofrece más.",
                                                                                   "a la izquierda: se ofrece menos a cada precio.",
                                                                                   "hacia el eje del precio.",
                                                                                   "no la desplaza: solo mueve la demanda."], "0.5")
    h += OM(8, "La oferta de mercado se forma:", ["pidiendo el dato a la municipalidad.",
                                                   "restando la demanda al total producido.",
                                                   "duplicando la oferta de la feria más cercana.",
                                                   "sumando las ofertas individuales de todos los vendedores."], "0.5")
    h += VF(9, "La ley de la oferta es una relación directa entre el precio y la cantidad ofrecida.")
    h += VF(10, "La curva de oferta baja de izquierda a derecha.")
    h += VF(11, "El clima puede mover la oferta agrícola aunque el precio no haya cambiado.")
    h += VF(12, "Cuando cambia el precio, la curva de oferta se desplaza a una nueva posición.")
    h += AP(13, "Completa: la ley de la oferta es una relación " + LINEA() + " entre el precio y la cantidad ofrecida.", "1")
    h += AP(14, "Completa: cuando cambia un factor distinto del precio, la curva de oferta se " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Ley de la oferta ( )", "A. Se ofrece menos a cada precio."),
        ("Curva de oferta ( )", "B. Los demás factores constantes."),
        ("Desplazamiento a la derecha ( )", "C. A mayor precio, más cantidad ofrecida."),
        ("Desplazamiento a la izquierda ( )", "D. Gráfico que sube de izquierda a derecha."),
        ("Ceteris paribus ( )", "E. Se ofrece más a cada precio."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Precio (S/ por kg)</th><th>Cantidad ofrecida (kg por semana)</th></tr>\n'
              '        <tr><td>2.00</td><td>50</td></tr>'
              '<tr><td>2.50</td><td>80</td></tr>'
              '<tr><td>3.00</td><td>110</td></tr>'
              '<tr><td>3.50</td><td>140</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de oferta del limón y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué relación muestran los datos? (0.5) (b) ¿Cuántos kg se ofrecen a S/2.50? (0.5) (c) ¿Cómo se llama el cambio del precio de S/3.00 a S/3.50? (1)</p>\n')
    h += AP(17, "Construye una tabla de oferta de tres precios para la venta de emolientes de una caseta: elige precios, cantidades coherentes con la ley de la oferta y explica en dos líneas por qué crece la cantidad.", "3")
    h += AP(18, "En la feria del barrio abren cinco puestos nuevos de fruta. (a) ¿Qué ocurre con la oferta del barrio? (1) (b) ¿Cómo se espera que reaccionen los precios? (1) (c) ¿Quién gana con el cambio? (1)", "3")
    h += AP(19, "¿Por qué la curva de oferta sube de izquierda a derecha y no baja?", "1")
    h += AP(20, "El precio del arroz no cambió, pero la cosecha del valle fue abundante. ¿Cómo se dibuja ese cambio y cómo se espera que reaccione el precio?", "1")
    return h


SOL_A = [
    ("A", "Definición de la oferta: dispuestos y en capacidad de ofrecer."),
    ("B", "Ley de la oferta: relación directa precio–cantidad."),
    ("C", "La curva de oferta es ascendente."),
    ("A", "Ceteris paribus: los demás factores constantes."),
    ("D", "El precio propio genera movimiento a lo largo de la curva."),
    ("C", "Costos menores: desplazamiento a la derecha."),
    ("B", "Clima dañino: desplazamiento a la izquierda."),
    ("D", "Oferta de mercado: suma de las ofertas individuales."),
    ("V", "Es la definición de la ley de la oferta."),
    ("F", "Es al revés. Corrección: la curva de oferta sube de izquierda a derecha."),
    ("V", "El clima es un determinante: mueve la curva sin cambio del precio."),
    ("F", "El precio propio genera movimiento. Corrección: la curva solo se desplaza con otros factores."),
    ("directa", "A mayor precio, mayor cantidad ofrecida."),
    ("desplaza", "Un factor distinto del precio mueve la curva entera."),
    ("1-C; 2-B; 3-A; 4-E; 5-D", "Costos menores (C), sequía (B), sube el precio propio (A), nueva feria (E), guardar mercadería (D)."),
    ("(a) relación directa: a mayor precio, más cantidad; (b) 80 kg; (c) un movimiento a lo largo de la curva: sube el precio y se ofrece más",
     "(a) Los datos cumplen la ley de la oferta. (b) Según la tabla de estudio. (c) La causa es el precio propio, no otro factor."),
    ("Respuesta esperada",
     "Tabla con precios crecientes (por ejemplo S/1.50, S/2.00 y S/2.50) y cantidades crecientes coherentes (por ejemplo 20, 35 y 50 vasos). La explicación debe citar el margen: a mayor precio, conviene traer más."),
    ("Respuesta esperada",
     "(a) La oferta se amplía: la curva de mercado se desplaza a la derecha. (b) Los precios tienden a bajar o estabilizarse. (c) Gana el comprador; los vendedores deben competir con calidad y servicio."),
    ("Respuesta esperada",
     "Porque la relación precio–cantidad ofrecida es directa: un precio mayor mejora el margen de cada unidad vendida, así que conviene ofrecer más; con precio menor el margen se estrecha y se ofrece menos."),
    ("Respuesta esperada",
     "Es un desplazamiento de la curva a la derecha: la cosecha abundante ofrece más cantidad a cada precio; con más oferta, el precio tiende a bajar."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 07 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "Ofrecer más mercadería cuando el precio sube es propio de:", ["los compradores del mercado.",
                                                                              "la ley de la oferta.",
                                                                              "la ley de la demanda.",
                                                                              "la publicidad del producto."], "0.5")
    h += OM(2, "La tabla de oferta de una caseta muestra:", ["los gustos de los compradores.",
                                                             "precios y cantidades ofrecidas a cada precio.",
                                                             "el gasto mensual de la familia.",
                                                             "la lista de la municipalidad."], "0.5")
    h += OM(3, "Si el costo del transporte de la fruta baja, la oferta:", ["se desplaza a la derecha.",
                                                                           "se desplaza a la izquierda.",
                                                                           "desaparece del gráfico.",
                                                                           "no puede cambiar."], "0.5")
    h += OM(4, "El supuesto ceteris paribus significa que:", ["el precio sube cada día.",
                                                              "los compradores no participan.",
                                                              "el vendedor no gana.",
                                                              "los demás factores se mantienen constantes al mover el precio."], "0.5")
    h += OM(5, "La suma de las ofertas individuales de un mercado se llama:", ["oferta regulada.",
                                                                               "demanda de mercado.",
                                                                               "oferta de mercado.",
                                                                               "cosecha total del país."], "0.5")
    h += OM(6, "Un casetero que guarda su arroz esperando un precio mayor está actuando por:", ["la publicidad.",
                                                                                                "sus expectativas de precio.",
                                                                                                "una orden municipal.",
                                                                                                "el clima de la semana."], "0.5")
    h += OM(7, "Fuera de temporada, la oferta de mango de Chulucanas:", ["aumenta sin límite.",
                                                                         "se reduce y el precio tiende a subir.",
                                                                         "desaparece del mercado por completo.",
                                                                         "se regula por tarifa."], "0.5")
    h += OM(8, "Abrir una feria nueva con más puestos desplaza la oferta del barrio:", ["a la izquierda.",
                                                                                        "al eje del precio.",
                                                                                        "a la derecha.",
                                                                                        "hacia el eje vertical."], "0.5")
    h += VF(9, "Cuando el precio baja, los vendedores ofrecen menos cantidad del producto.")
    h += VF(10, "Un desplazamiento de la curva a la izquierda significa que a cada precio se ofrece más.")
    h += VF(11, "El número de vendedores es un determinante de la oferta.")
    h += VF(12, "La curva de oferta y la curva de demanda tienen la misma pendiente.")
    h += AP(13, "Completa: la curva de oferta sube de izquierda a " + LINEA() + ".", "1")
    h += AP(14, "Completa: en Piura, la oferta de limón del Bajo Piura depende de la " + LINEA() + " y del clima de cada semana.", "1")
    rel = rel_tabla([
        ("Costos menores ( )", "C. Desplaza la oferta a la derecha."),
        ("Sequía en el valle ( )", "B. Desplaza la oferta a la izquierda."),
        ("Sube el precio propio ( )", "A. Movimiento a lo largo de la curva."),
        ("Nueva feria con más puestos ( )", "E. Amplía la oferta: hay más vendedores."),
        ("Guardar mercadería para mañana ( )", "D. Expectativas del productor."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Momento de la campaña</th><th>Kilos de mango que llegan a la feria</th><th>Precio por kg</th></tr>\n'
              '        <tr><td>Plena temporada</td><td>600</td><td>S/2.50</td></tr>'
              '<tr><td>Media temporada</td><td>350</td><td>S/3.20</td></tr>'
              '<tr><td>Fin de temporada</td><td>120</td><td>S/4.50</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la oferta del mango durante la campaña y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué ocurre con la cantidad ofrecida al avanzar la temporada? (0.5) (b) ¿Qué ocurre con el precio? (0.5) (c) ¿Qué determinante de la oferta explica estos cambios? (1)</p>\n')
    h += AP(17, "El riego tecnificado llega a las chacras del valle y la producción por hectárea aumenta. (a) ¿Qué ocurre con la curva de oferta del valle? (1) (b) ¿Qué se espera del precio si la demanda no cambia? (1) (c) ¿Qué determinante de la oferta actuó? (1)", "3")
    h += AP(18, "La pescadería del mercado ofrece mucho pescado los días de buen desembarque en Paita y casi nada cuando el mar está bravo. (a) ¿Qué determinante de la oferta se observa? (1) (b) ¿Cómo se dibuja cada situación? (1) (c) ¿Qué pasa con el precio del pescado en el día bravo? (1)", "3")
    h += AP(19, "¿Por qué no se puede explicar el aumento de la cantidad ofrecida solo mirando el precio?", "1")
    h += AP(20, "Menciona un producto de tu zona y explica qué factor mueve más su oferta a lo largo del año.", "1")
    return h


SOL_B = [
    ("B", "Ofrecer más ante precios mayores es la ley de la oferta."),
    ("D", "La tabla de oferta ordena precios y cantidades ofrecidas."),
    ("A", "Costos menores: desplazamiento a la derecha."),
    ("D", "Ceteris paribus: los demás factores constantes."),
    ("C", "Oferta de mercado: suma de las ofertas individuales."),
    ("A", "Las expectativas del precio futuro mueven la venta de hoy."),
    ("B", "Fuera de temporada la oferta baja y el precio sube."),
    ("C", "Más vendedores: la curva de mercado se desplaza a la derecha."),
    ("V", "Menor precio, menor margen: se ofrece menos (relación directa)."),
    ("F", "Es al revés. Corrección: a la izquierda se ofrece menos cantidad a cada precio."),
    ("V", "Más vendedores amplían la oferta del mercado."),
    ("F", "Son opuestas. Corrección: la oferta sube y la demanda baja de izquierda a derecha."),
    ("derecha", "La curva de oferta es ascendente."),
    ("temporada", "La cosecha semanal depende del periodo del año."),
    ("1-C; 2-A; 3-B; 4-C; 5-D", "Costos menores (C), sequía (A), sube el precio propio (B), nueva feria (C), guardar mercadería (D)."),
    ("(a) la cantidad ofrecida se reduce al avanzar la temporada; (b) el precio sube; (c) la temporada de cosecha: la oferta se reduce y el precio sube",
     "(a) De 600 a 120 kg. (b) De S/2.50 a S/4.50. (c) La oferta agrícola depende de la temporada; el determinante es la cosecha disponible."),
    ("Respuesta esperada",
     "(a) La curva de oferta se desplaza a la derecha: se produce más a cada precio. (b) Con más oferta y demanda constante, el precio tiende a bajar. (c) La tecnología (el riego tecnificado)."),
    ("Respuesta esperada",
     "(a) El clima y la condición del mar. (b) Buen desembarque: curva a la derecha (mucha oferta); mar bravo: curva a la izquierda (poca oferta). (c) El precio tiende a subir porque se ofrece menos."),
    ("Respuesta esperada",
     "Porque la cantidad ofrecida también la mueven factores distintos del precio: costos, tecnología, clima, número de vendedores y expectativas. Solo cuando el único cambio es el precio se puede hablar de movimiento sobre la misma curva."),
    ("Respuesta esperada",
     "Por ejemplo, el limón: la oferta la mueve la lluvia de cada semana sobre las chacras; o el mango: la temporada. Se admite cualquier producto con un determinante correcto y explicado."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 07 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "El lado de los vendedores del mercado se estudia mediante:", ["la demanda.",
                                                                              "el presupuesto familiar.",
                                                                              "la oferta.",
                                                                              "la inflación."], "0.5")
    h += OM(2, "Según la ley de la oferta, si el precio del limón cae, el casetero:", ["trae más cajas que ayer.",
                                                                                       "trae menos cajas: el margen se estrecha.",
                                                                                       "cambia el eje del gráfico.",
                                                                                       "ofrece exactamente lo mismo siempre."], "0.5")
    h += OM(3, "Un desplazamiento de la curva de oferta a la derecha ocurre cuando:", ["una sequía daña la cosecha.",
                                                                                       "el precio del producto sube.",
                                                                                       "muchos vendedores se retiran.",
                                                                                       "llega una tecnología que produce más."], "0.5")
    h += OM(4, "El cambio del número de puestos de una feria:", ["no afecta a la oferta.",
                                                                 "desplaza la oferta de mercado.",
                                                                 "solo afecta a la demanda.",
                                                                 "regula la tarifa del agua."], "0.5")
    h += OM(5, "Espera que el precio del arroz suba mañana, así que vendo menos hoy: es el determinante llamado:", ["expectativas del productor.",
                                                                                                                     "clima.",
                                                                                                                     "tecnología.",
                                                                                                                     "transporte."], "0.5")
    h += OM(6, "En la tabla de oferta del limón (S/2.00 → 50 kg; S/3.00 → 110 kg), el aumento de la cantidad ofrecida se explica por:", ["la publicidad de la municipalidad.",
                                                                                                                                          "la ley de la demanda.",
                                                                                                                                          "el margen mayor que deja cada kilo vendido.",
                                                                                                                                          "una orden de precios."], "0.5")
    h += OM(7, "Si a cada precio del mercado se ofrecen 20 kg menos de limón por lluvias, el gráfico muestra:", ["una curva desplazada a la izquierda.",
                                                                                                                 "un movimiento por la misma curva.",
                                                                                                                 "una curva horizontal nueva.",
                                                                                                                 "el mismo gráfico sin cambios."], "0.5")
    h += OM(8, "La oferta individual y la oferta de mercado se diferencian porque la de mercado:", ["es la de la caseta más grande.",
                                                                                                    "no incluye a los productores.",
                                                                                                    "solo cuenta los productos importados.",
                                                                                                    "suma las ofertas de todos los vendedores."], "0.5")
    h += VF(9, "La oferta agrícola de un valle puede cambiar por el clima sin que el precio cambie primero.")
    h += VF(10, "El movimiento a lo largo de la curva se debe a un cambio en los costos de producción.")
    h += VF(11, "La ley de la oferta y la ley de la demanda establecen relaciones opuestas frente al precio.")
    h += VF(12, "Cuando el precio sube, los vendedores se animan a ofrecer más mercadería.")
    h += AP(13, "Completa: los factores que mueven la oferta se llaman " + LINEA() + " de la oferta.", "1")
    h += AP(14, "Completa: el supuesto de construir la curva con los demás factores constantes se llama " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Campaña del mango ( )", "A. Determinante: número de vendedores."),
        ("Feria nueva del barrio ( )", "B. Determinante: clima."),
        ("Lluvia sobre las chacras ( )", "C. Movimiento a lo largo de la curva."),
        ("Sube el precio del limón ( )", "D. Ejemplo de oferta estacional."),
        ("Riego tecnificado ( )", "E. Determinante: tecnología."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Situación del mercado de frutas</th><th>Kilos ofrecidos a S/3.00</th><th>Puestos que abren</th></tr>\n'
              '        <tr><td>Semana normal</td><td>400</td><td>8</td></tr>'
              '<tr><td>Semana con feria nueva</td><td>650</td><td>13</td></tr>'
              '<tr><td>Semana tras la lluvia fuerte</td><td>230</td><td>8</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la oferta semanal del mercado de frutas y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué cambio muestra la fila de la feria nueva y a qué determinante corresponde? (1) (b) ¿Qué muestra la fila tras la lluvia y cómo se dibuja? (1)</p>\n')
    h += AP(17, "El precio de los huevos sube de S/8.00 a S/9.00 la docena y las granjas del valle aumentan su producción. (a) ¿Qué ley explica la decisión? (1) (b) ¿Cómo se llama el cambio en el gráfico? (1) (c) ¿Por qué conviene producir más? (1)", "3")
    h += AP(18, "Una plaga daña los cultivos de un valle agrícola. (a) ¿Qué ocurre con la oferta? (1) (b) ¿Qué se espera del precio? (1) (c) ¿Qué acciones oficiales ayudan a que la oferta vuelva a crecer? (1)", "3")
    h += AP(19, "¿Por qué decimos que la demanda y la oferta son fuerzas opuestas frente al precio?", "1")
    h += AP(20, "Elige un determinante de la oferta y describe un ejemplo real de Piura donde se observe.", "1")
    return h


SOL_C = [
    ("C", "La oferta estudia el lado de los vendedores."),
    ("B", "Menor precio, menor margen: se ofrece menos."),
    ("D", "La tecnología amplía la producción: desplazamiento a la derecha."),
    ("B", "El número de vendedores desplaza la oferta de mercado."),
    ("A", "Las expectativas del productor sobre el precio futuro."),
    ("C", "A mayor precio, mayor margen: ley de la oferta."),
    ("A", "Menos cantidad a cada precio: desplazamiento a la izquierda."),
    ("D", "Oferta de mercado: suma de todas las ofertas individuales."),
    ("V", "El clima es un determinante: mueve la curva sin cambio del precio."),
    ("F", "Es al revés. Corrección: el movimiento lo causa el cambio del precio propio; los costos desplazan la curva."),
    ("V", "Demanda inversa y oferta directa frente al precio."),
    ("V", "Mayor precio, mayor margen: conviene ofrecer más."),
    ("determinantes", "Costos, tecnología, clima, número de vendedores y expectativas."),
    ("ceteris paribus", "Los demás factores se mantienen constantes."),
    ("1-D; 2-A; 3-B; 4-C; 5-E", "Campaña (D), feria nueva (A), lluvia (B), sube el precio (C), riego (E)."),
    ("(a) la oferta se amplía: 400 a 650 kg con 5 puestos más (determinante: número de vendedores, curva a la derecha); (b) la oferta se reduce: 230 kg, desplazamiento a la izquierda por el clima",
     "(a) Más puestos: más oferta a cada precio. (b) La lluvia daña la cosecha: menos cantidad a cada precio."),
    ("Respuesta esperada",
     "(a) La ley de la oferta. (b) Un movimiento a lo largo de la curva: sube el precio y se ofrece más. (c) Porque cada docena vendida deja más margen para cubrir costos y ganar."),
    ("Respuesta esperada",
     "(a) La oferta se reduce: la curva se desplaza a la izquierda. (b) El precio tiende a subir por la escasez. (c) Sanidad vegetal contra la plaga, apoyo técnico y semillas: buscan que la curva vuelva a la derecha."),
    ("Respuesta esperada",
     "Porque reaccionan en sentidos opuestos ante el mismo precio: si el precio sube, los compradores demandan menos (ley de la demanda) pero los vendedores ofrecen más (ley de la oferta)."),
    ("Respuesta esperada",
     "Por ejemplo el clima en la campaña del mango o del limón, la temporada de pesca en Paita, la feria nueva del barrio o el riego tecnificado del valle. Se admite cualquier ejemplo correcto con su determinante."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 07 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: la oferta.</strong> De la definición y la ley de la oferta a la curva ascendente, el movimiento y el desplazamiento, los determinantes y los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="410" viewBox="0 0 780 410" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m07c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="280" y="14" width="220" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">OFERTA</text>
        <line x1="390" y1="56" x2="390" y2="74" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m07c)"/>
        <rect x="170" y="76" width="440" height="50" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="96" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">LEY DE LA OFERTA: RELACIÓN DIRECTA</text>
        <text x="390" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">a mayor precio, mayor cantidad ofrecida</text>
        <line x1="390" y1="126" x2="120" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m07c)"/>
        <line x1="390" y1="126" x2="390" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m07c)"/>
        <line x1="390" y1="126" x2="660" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m07c)"/>
        <rect x="40" y="154" width="250" height="104" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="165" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">CURVA DE OFERTA</text>
        <text x="165" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">sube de izquierda a derecha</text>
        <text x="165" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">ceteris paribus</text>
        <text x="165" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">tabla y gráfico del limón</text>
        <rect x="265" y="154" width="250" height="104" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="390" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">MOVIMIENTO</text>
        <text x="390" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cambia el precio propio</text>
        <text x="390" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">se sube o baja por la curva</text>
        <text x="390" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">precio sube: se ofrece más</text>
        <rect x="490" y="154" width="250" height="104" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="615" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">DESPLAZAMIENTO</text>
        <text x="615" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cambia otro factor</text>
        <text x="615" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">derecha: más oferta · izquierda: menos</text>
        <text x="615" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">lluvia, riego, fertilizante</text>
        <line x1="390" y1="258" x2="390" y2="288" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m07c)"/>
        <rect x="210" y="290" width="360" height="62" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="390" y="310" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">DETERMINANTES DE LA OFERTA</text>
        <text x="390" y="328" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">costos · tecnología · clima · número de vendedores · expectativas</text>
        <text x="390" y="346" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">derecha: se ofrece más · izquierda: se ofrece menos</text>
        <rect x="150" y="360" width="480" height="40" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="378" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="394" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">mango de Chulucanas · limón del Bajo Piura · pescado de Paita · ferias del barrio</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La curva de oferta, dibujada paso a paso.</strong> Cómo dibujarla en la pizarra: (1) ejes con precio arriba y cantidad a la derecha; (2) tabla de estudio de cuatro precios; (3) los cuatro puntos; (4) línea que sube con flecha; (5) prueba: subir el precio y comprobar que se ofrece más. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Pasos para dibujar la curva de oferta">
        <defs>
          <marker id="m07d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="60" y1="260" x2="330" y2="260" stroke="#20242c" stroke-width="1.8" marker-end="url(#m07d)"/>
        <line x1="60" y1="260" x2="60" y2="80" stroke="#20242c" stroke-width="1.8" marker-end="url(#m07d)"/>
        <text x="60" y="70" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: ejes</text>
        <text x="200" y="120" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 2: tabla de estudio</text>
        <text x="200" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">2.00 → 50 · 2.50 → 80</text>
        <text x="200" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">3.00 → 110 · 3.50 → 140</text>
        <circle cx="120" cy="230" r="4" fill="#1f3a5f"/>
        <circle cx="180" cy="200" r="4" fill="#1f3a5f"/>
        <circle cx="240" cy="170" r="4" fill="#1f3a5f"/>
        <circle cx="300" cy="140" r="4" fill="#1f3a5f"/>
        <text x="210" y="225" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 3: puntos</text>
        <line x1="120" y1="230" x2="300" y2="140" stroke="#1f3a5f" stroke-width="2.2" marker-end="url(#m07d)"/>
        <text x="255" y="115" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#1f3a5f">paso 4: línea que sube</text>
        <rect x="380" y="90" width="280" height="150" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="520" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">paso 5: la prueba en la pizarra</text>
        <text x="520" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">pregunta: ¿y si el precio sube de S/3.00 a S/3.50?</text>
        <text x="520" y="154" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">respuesta de la sección: se ofrece más</text>
        <text x="520" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">marca el deslizamiento con la mano:</text>
        <text x="520" y="194" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">el dedo sube por la curva, no la curva</text>
        <text x="520" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">cambia el precio: movimiento</text>
        <text x="520" y="234" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">cambia el clima o el costo: desplazamiento</text>
        <text x="350" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Recordatorio: la curva de demanda baja; la de oferta sube. No confundir los trazos.</text>
        <text x="350" y="320" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Datos de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Por qué en campaña de mango hay camiones llenos y precios bajos, y fuera de campaña casi nada y caro?"<br>'
         '☐ Conectar: el tema 06 estudió a los compradores; hoy le toca a los vendedores.<br>'
         '☐ Anunciar el tema: la oferta, su ley, su curva y sus determinantes.'),
        ("Bloque 1<br>(12 min)",
         '☐ Oferta: dispuestos y en capacidad de ofrecer a cada precio, en un periodo.<br>'
         '☐ Ley de la oferta: relación directa; el margen de cada unidad vendida.<br>'
         '☐ Comparación con la ley de la demanda: opuestas frente al precio.'),
        ("Bloque 2<br>(13 min)",
         '☐ Construir la tabla y la curva de oferta paso a paso (Figura 2 de este documento).<br>'
         '☐ Ceteris paribus: qué se mantiene constante mientras se mueve el precio.<br>'
         '☐ Primer check: leer dos puntos de la curva dictados por la sección.'),
        ("Bloque 3<br>(12 min)",
         '☐ Movimiento a lo largo de la curva frente a desplazamiento (Tabla 3 de este documento).<br>'
         '☐ Desplazamiento a la derecha y a la izquierda, con dibujos en la pizarra.<br>'
         '☐ Verificar: la sección clasifica dos situaciones dictadas por el docente.'),
        ("Bloque 4<br>(9 min)",
         '☐ Determinantes: costos, tecnología, clima, número de vendedores, expectativas.<br>'
         '☐ Leer la tabla de mercados de Piura (Tabla 4 de este documento).<br>'
         '☐ Errores frecuentes: confundir la curva de oferta con la de demanda.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Demanda frente a oferta (versión corta)",
         ["Aspecto", "Demanda", "Oferta"],
         [24, 38, 38],
         [
             ("Quién actúa", "Compradores", "Vendedores y productores"),
             ("Relación con el precio", "Inversa", "Directa"),
             ("Curva", "Baja", "Sube"),
         ]),
        ("Tabla 3. Movimiento frente a desplazamiento (versión corta)",
         ["Criterio", "Movimiento", "Desplazamiento"],
         [24, 38, 38],
         [
             ("Causa", "Cambia el precio propio", "Cambia otro factor"),
             ("Dibujo", "Se sube o baja por la curva", "La curva pasa a nueva posición"),
             ("Ejemplo", "El limón sube a S/3.00", "Lluvia daña las chacras"),
         ]),
        ("Tabla 4. La oferta en Piura (versión corta, datos de estudio)",
         ["Producto", "Factor que mueve su oferta", "Efecto típico"],
         [28, 40, 32],
         [
             ("Mango de Chulucanas", "Temporada de cosecha", "Abunda en campaña y abarata"),
             ("Limón del Bajo Piura", "Lluvias de cada semana", "Daño: menos oferta, precio sube"),
             ("Pescado de Paita", "Condición del mar", "Día bravo: poca oferta, precio sube"),
             ("Fruta de feria del barrio", "Número de puestos", "Feria nueva: más oferta"),
         ]),
        ("Tabla 5. Determinantes de la oferta (versión corta)",
         ["Determinante", "Si ayuda al vendedor", "Si perjudica al vendedor"],
         [28, 36, 36],
         [
             ("Costos", "Curva a la derecha", "Curva a la izquierda"),
             ("Tecnología", "Curva a la derecha", "Obsolescencia: a la izquierda"),
             ("Clima", "Buena cosecha: a la derecha", "Sequía o helada: a la izquierda"),
             ("Vendedores", "Más puestos: a la derecha", "Retiros: a la izquierda"),
             ("Expectativas", "Vende más hoy", "Guarda mercadería hoy"),
         ]),
    ]
    errores = [
        "Confundir la curva de oferta con la de demanda. Corrección: la de oferta sube de izquierda a derecha; la de demanda baja.",
        "Creer que un cambio del precio desplaza la curva. Corrección: el precio propio genera movimiento a lo largo de la curva.",
        "Olvidar el clima y los costos como determinantes. Corrección: en la oferta agrícola de Piura son los factores que más mueven la curva.",
        "Leer la tabla de oferta al revés. Corrección: a cada precio le corresponde una cantidad mayor según sube el precio.",
        "Confundir oferta individual con oferta de mercado. Corrección: la de mercado suma las ofertas de todos los vendedores.",
    ]
    preguntas = [
        "¿Qué producto de tu zona ofrece más cuando su precio sube?",
        "¿Por qué el mango abarata en campaña aunque nadie rebaje su precio a propósito?",
        "¿Qué pasa en la feria el día en que la lluvia daña las chacras?",
        "¿Qué diferencia hay entre traer más cajas porque subió el precio y traer más porque llegó el riego tecnificado?",
    ]
    cotejo = [
        "Explicar qué es la oferta y qué dice la ley de la oferta.",
        "Construir y leer una tabla y una curva de oferta sencilla.",
        "Distinguir movimiento a lo largo de la curva de desplazamiento.",
        "Mencionar los determinantes de la oferta con un ejemplo local.",
        "Explicar por qué la curva de oferta sube y la de demanda baja.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar la curva ascendente primero y fijarla con el recuadro de determinantes; cerrar con doble marco la diferencia movimiento–desplazamiento: es la idea que más se olvida al evaluar.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que prediga el último punto de la tabla antes de dibujarlo, y cerrar con la prueba del paso 5: ¿qué pasa si el precio sigue subiendo? Recordar la comparación con la curva de demanda del tema anterior.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
