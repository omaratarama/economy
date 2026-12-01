#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 08 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do08 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (cálculo del equilibrio)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (desequilibrios)", "1"),
    ("Razonamiento (mecanismo de precios)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 08 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El equilibrio de mercado se alcanza cuando:", ["la oferta supera a la demanda.",
                                                               "la cantidad demandada es igual a la ofrecida.",
                                                               "el vendedor fija el precio mayor posible.",
                                                               "los compradores se retiran del mercado."], "0.5")
    h += OM(2, "Según la ley de la oferta, a un precio mayor los vendedores:", ["traen menos mercadería.",
                                                                               "cierran sus puestos.",
                                                                               "regalan el producto.",
                                                                               "traen más mercadería."], "0.5")
    h += OM(3, "La curva de oferta, en el gráfico:", ["sube de izquierda a derecha.",
                                                      "baja de izquierda a derecha.",
                                                      "es una línea horizontal.",
                                                      "no se puede dibujar."], "0.5")
    h += OM(4, "Si el precio está por debajo del equilibrio, se observa:", ["un excedente con cajones llenos.",
                                                                           "una escasez con filas y producto agotado.",
                                                                           "un precio que baja solo.",
                                                                           "un mercado sin compradores."], "0.5")
    h += OM(5, "El precio de equilibrio es el que:", ["prefiere la municipalidad.",
                                                      "cambia cada minuto.",
                                                      "deja el mercado sin faltantes ni sobrantes.",
                                                      "impone el vendedor más grande."], "0.5")
    h += OM(6, "A S/2.50 se traen 8 kg y solo se venden 4 kg. Hay:", ["una escasez de 4 kg.",
                                                                      "un equilibrio de 12 kg.",
                                                                      "un excedente de 4 kg.",
                                                                      "un desplazamiento de la demanda."], "0.5")
    h += OM(7, "La «mano invisible» de Adam Smith describe que:", ["el interés individual coordina el mercado a través del precio.",
                                                                   "el Estado esconde los precios.",
                                                                   "los precios nunca cambian.",
                                                                   "un solo vendedor decide todo."], "0.5")
    h += OM(8, "Con filas de compradores y producto agotado a mediodía, el precio actual:", ["está por encima del equilibrio.",
                                                                                            "no tiene relación con la escasez.",
                                                                                            "está en el punto E.",
                                                                                            "está por debajo del equilibrio."], "0.5")
    h += VF(9, "En el punto de equilibrio se determinan a la vez el precio y la cantidad del mercado.")
    h += VF(10, "Un precio por encima del equilibrio genera escasez de mercadería.")
    h += VF(11, "La curva de demanda baja y la curva de oferta sube: por eso se cruzan una sola vez.")
    h += VF(12, "El excedente dura para siempre aunque los vendedores puedan rebajar el precio.")
    h += AP(13, "Completa: El precio al que no faltan ni sobran unidades se llama precio de " + LINEA() + ".", "1")
    h += AP(14, "Completa: Cuando se piden más unidades de las que se ofrecen, hay " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Precio de equilibrio ( )", "A. Se ofrecen más unidades de las que se piden."),
        ("Excedente ( )", "B. Relación directa entre precio y cantidad ofrecida."),
        ("Ley de la oferta ( )", "C. Cantidad que se compra y se vende en el equilibrio."),
        ("Escasez ( )", "D. Se piden más unidades de las que se ofrecen."),
        ("Cantidad de equilibrio ( )", "E. Precio que limpia el mercado."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Precio (S/ por vaso)</th><th>Vasos demandados</th><th>Vasos ofrecidos</th></tr>\n'
              '        <tr><td>3.00</td><td>40</td><td>80</td></tr>'
              '<tr><td>2.00</td><td>60</td><td>60</td></tr>'
              '<tr><td>1.00</td><td>80</td><td>40</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el mercado de jugos de la playa y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Cuál es el precio de equilibrio? (0.5) (b) A S/3.00, ¿cuántos vasos sobran y cómo se llama ese desequilibrio? (0.5) (c) Al bajar el precio de S/3.00 a S/2.00, ¿qué pasa con la cantidad demandada y con la ofrecida? (1)</p>\n')
    h += AP(17, "El mercado del pollo registró: a S/12 se piden 30 kg y se traen 50; a S/10, 40 y 40; a S/8, 50 y 30. (a) ¿Cuál es el equilibrio? (1) (b) ¿Cuántos kilos sobran a S/12? (1) (c) ¿Cómo se llama la situación a S/8 y hacia dónde se moverá el precio? (1)", "3")
    h += AP(18, "El kiosco de emolientes del colegio cobra S/2.00 el vaso y cada recreo quedan vasos sin vender al final. (a) ¿Qué desequilibrio hay y por qué? (1) (b) ¿Qué hará la presión del mercado con el precio? (1) (c) ¿Cómo se sabrá que el kiosco llegó a su equilibrio? (1)", "3")
    h += AP(19, "¿Por qué el precio de equilibrio no es necesariamente el precio más barato?", "1")
    h += AP(20, "¿Qué señal de tu barrio te indica que un producto está vendido a un precio por debajo de su equilibrio?", "1")
    return h


SOL_A = [
    ("B", "El equilibrio exige igualdad entre cantidad demandada y ofrecida."),
    ("D", "Ley de la oferta: relación directa entre precio y cantidad ofrecida."),
    ("A", "La curva de oferta sube de izquierda a derecha."),
    ("B", "El precio bajo genera escasez: se piden más unidades de las que se ofrecen."),
    ("C", "El precio de equilibrio limpia el mercado: sin faltantes ni sobrantes."),
    ("C", "Se traen 8 y se venden 4: sobran 4 kg, excedente."),
    ("A", "Smith (1776): el interés individual, guiado por los precios, coordina el mercado."),
    ("D", "Filas y producto agotado son la señal de un precio por debajo del equilibrio."),
    ("V", "En E se fijan a la vez el precio y la cantidad de equilibrio."),
    ("F", "Es al revés. Corrección: el precio alto genera excedente; la escasez aparece con el precio bajo."),
    ("V", "Relación inversa de la demanda y directa de la oferta: una sola intersección."),
    ("F", "El sobrante empuja rebajas. Corrección: el excedente desaparece cuando el precio baja hacia el equilibrio."),
    ("equilibrio", "Precio de equilibrio: no faltan ni sobran unidades."),
    ("escasez", "Escasez: se piden más unidades de las que se ofrecen."),
    ("1-E; 2-A; 3-B; 4-D; 5-C", "Precio de equilibrio (E), excedente (A), ley de la oferta (B), escasez (D), cantidad de equilibrio (C). Cada letra se usa una sola vez."),
    ("(a) S/2.00, donde 60 = 60; (b) sobran 40 vasos: excedente; (c) la demandada sube de 40 a 60 y la ofrecida baja de 80 a 60",
     "(a) La fila central iguala las dos cantidades. (b) 80 − 40 = 40 vasos sin vender. (c) El movimiento hacia el equilibrio cierra la brecha por los dos lados."),
    ("Respuesta esperada",
     "(a) S/10, con 40 kg y 40 kg. (b) Sobran 50 − 30 = 20 kg (excedente). (c) Escasez: faltan 50 − 30 = 20 kg; el precio tenderá a subir hacia S/10."),
    ("Respuesta esperada",
     "(a) Excedente: quedan vasos sin vender porque a S/2.00 se ofrecen más de los que se piden. (b) El precio tenderá a bajar: con rebaja se venden más vasos y quizá se preparen menos. (c) Cuando al precio final no queden vasos sobrantes ni compradores sin atender."),
    ("Respuesta esperada",
     "El equilibrio es el precio que cuadra los planes, no el más barato: por debajo de él faltan unidades y se forman filas. Un precio bajo con producto agotado deja compradores sin atender y ventas perdidas; el equilibrio maximiza lo que efectivamente se compra y se vende."),
    ("Respuesta esperada",
     "Filas tempranas, «ya no hay» a mediodía o vendedores que venden todo antes de la hora habitual: señales de escasez. Con el tiempo, se vería también el alza del precio hacia el equilibrio."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 08 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "En el gráfico del mercado, el punto de equilibrio es:", ["el punto más alto de la curva de oferta.",
                                                                        "el origen del gráfico.",
                                                                        "el cruce de las curvas de demanda y oferta.",
                                                                        "el final de la curva de demanda."], "0.5")
    h += OM(2, "Si el precio está por encima del equilibrio, la competencia entre vendedores con sobrantes:", ["sube el precio todavía más.",
                                                                                                              "rebaja el precio hacia el equilibrio.",
                                                                                                              "elimina la oferta.",
                                                                                                              "fija el precio por decreto."], "0.5")
    h += OM(3, "La cantidad que los vendedores están dispuestos y en capacidad de ofrecer a cada precio es:", ["la demanda.",
                                                                                                              "el excedente.",
                                                                                                              "la oferta.",
                                                                                                              "el equilibrio."], "0.5")
    h += OM(4, "Una cosecha abundante desplaza la oferta a la derecha. El nuevo equilibrio suele tener:", ["precio mayor y cantidad menor.",
                                                                                                          "las mismas cifras de antes.",
                                                                                                          "solo cantidad menor.",
                                                                                                          "precio menor y cantidad mayor."], "0.5")
    h += OM(5, "A S/1.50 se piden 8 kg de limón y se traen 4 kg. Faltan:", ["12 kg.",
                                                                           "4 kg: es una escasez.",
                                                                           "2 kg: es un excedente.",
                                                                           "8 kg: es un equilibrio."], "0.5")
    h += OM(6, "El mecanismo de precios consiste en:", ["el ajuste automático del precio que elimina escaseces y excedentes.",
                                                        "la lista de precios que publica el municipio.",
                                                        "el precio que fija el mayor vendedor.",
                                                        "un impuesto sobre los mercados."], "0.5")
    h += OM(7, "La «mano invisible» fue descrita por Adam Smith en:", ["1976.",
                                                                       "la Constitución peruana.",
                                                                       "un cartel municipal.",
                                                                       "1776, en La riqueza de las naciones."], "0.5")
    h += OM(8, "Cuando el precio baja hacia el equilibrio desde un precio alto:", ["la cantidad demandada sube y la ofrecida baja.",
                                                                                   "ambas cantidades bajan.",
                                                                                   "la cantidad demandada baja y la ofrecida sube.",
                                                                                   "ninguna cantidad cambia."], "0.5")
    h += VF(9, "La curva de oferta tiene pendiente negativa.")
    h += VF(10, "El punto de equilibrio muestra a la vez el precio y la cantidad de equilibrio.")
    h += VF(11, "El mecanismo de precios necesita que una autoridad ordene cada alza y cada rebaja.")
    h += VF(12, "Con cajones sobrantes, rebajar el precio ayuda a vender lo que quedó.")
    h += AP(13, "Completa: La cantidad que los vendedores traen a cada precio se llama cantidad " + LINEA() + ".", "1")
    h += AP(14, "Completa: El ajuste automático que elimina escaseces y excedentes se llama " + LINEA() + " de precios.", "1")
    rel = rel_tabla([
        ("Escasez ( )", "A. Curva con pendiente positiva."),
        ("Excedente ( )", "B. Se piden más unidades de las que se ofrecen."),
        ("Curva de oferta ( )", "C. Cruce de demanda y oferta."),
        ("Mecanismo de precios ( )", "D. Se ofrecen más unidades de las que se piden."),
        ("Punto de equilibrio ( )", "E. Ajuste automático del precio."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Precio (S/ por par)</th><th>Pares demandados</th><th>Pares ofrecidos</th></tr>\n'
              '        <tr><td>60.00</td><td>30</td><td>70</td></tr>'
              '<tr><td>50.00</td><td>50</td><td>50</td></tr>'
              '<tr><td>40.00</td><td>70</td><td>30</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el mercado de zapatos escolares en campaña y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Cuál es el precio de equilibrio? (0.5) (b) A S/60.00, ¿cuántos pares sobran y cómo se llama ese desequilibrio? (0.5) (c) ¿Qué presión siente el precio a S/40.00 y hacia dónde se moverá? (1)</p>\n')
    h += AP(17, "El puesto de emolientes registró: a S/1.60 se piden 20 vasos y se preparan 60; a S/1.20, 40 y 40; a S/0.80, 60 y 20. (a) ¿Cuál es el equilibrio? (1) (b) ¿Cuántos vasos sobran a S/1.60? (1) (c) ¿Qué hará el precio a S/0.80 y por qué? (1)", "3")
    h += AP(18, "El puesto de mango de Juan vende a S/3.50 el kilo mientras los vecinos venden a S/3.00; al final del día a Juan le sobran cajas. (a) ¿Qué desequilibrio enfrenta Juan y por qué? (1) (b) ¿Qué decisión razonable le sugiere el mecanismo de precios? (1) (c) Si Juan iguala S/3.00, ¿qué esperaría observar? (1)", "3")
    h += AP(19, "¿Por qué se dice que el precio de equilibrio no lo fija nadie en particular?", "1")
    h += AP(20, "¿Cómo ayuda el mecanismo de precios a una familia que planifica sus compras de la semana?", "1")
    return h


SOL_B = [
    ("C", "El equilibrio es la intersección de las dos curvas: ahí coinciden las cantidades."),
    ("B", "El sobrante es la señal: rebajar atrae compradores y el mercado vuelve a E."),
    ("C", "Definición de la oferta (tema 07): disposición y capacidad de ofrecer."),
    ("D", "Más oferta disponible: precio de equilibrio menor y cantidad mayor."),
    ("B", "Faltan 8 − 4 = 4 kg: escasez."),
    ("A", "El mecanismo de precios corrige los desequilibrios sin orden alguna."),
    ("D", "Smith publicó La riqueza de las naciones en 1776."),
    ("A", "Precio menor: se piden más unidades y se traen menos; la brecha se cierra."),
    ("F", "La ley de la oferta es directa. Corrección: la curva de oferta sube de izquierda a derecha."),
    ("V", "El punto E entrega las dos cifras: precio y cantidad de equilibrio."),
    ("F", "Nadie ordena el ajuste. Corrección: lo hacen las decisiones de compradores y vendedores."),
    ("V", "La rebaja atrae compradores y despeja el sobrante."),
    ("ofrecida", "Cantidad ofrecida: la que los vendedores traen a cada precio."),
    ("mecanismo", "Mecanismo de precios: ajuste automático del mercado."),
    ("1-B; 2-D; 3-A; 4-E; 5-C", "Escasez (B), excedente (D), curva de oferta (A), mecanismo de precios (E), punto de equilibrio (C). Cada letra se usa una sola vez."),
    ("(a) S/50.00, donde 50 = 50; (b) sobran 40 pares: excedente; (c) hay escasez (faltan 40 pares): el precio sube hacia S/50.00",
     "(a) La fila central. (b) 70 − 30 = 40 pares sin vender. (c) Con filas y producto faltante, el precio tiende a subir."),
    ("Respuesta esperada",
     "(a) S/1.20, con 40 vasos y 40 vasos. (b) Sobran 60 − 20 = 40 vasos (excedente). (c) El precio tenderá a subir: con vasos agotados, cobrar un poco más no espanta a todos y la fila se acorta."),
    ("Respuesta esperada",
     "(a) Excedente relativo: a S/3.50 los compradores prefieren a los vecinos y a Juan le sobra mercadería. (b) Igualar o acercarse al precio del vecino para despejar el sobrante. (c) Ventas más parecidas a las de los vecinos: menos cajas sobrantes al cierre."),
    ("Respuesta esperada",
     "Porque emerge de miles de decisiones: ningún funcionario ni vendedor único lo elige. Si el precio queda fuera, filas o sobrantes lo empujan de vuelta; el precio de equilibrio es el resultado, no la orden."),
    ("Respuesta esperada",
     "Los precios que se ajustan avisan: si un producto está barato y se agota, conviene comprarlo temprano o buscar sustituto; si sobra y rebaja, puede esperarse mejor precio. El mecanismo entrega información gratis a quien la lee."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 08 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La ley de la oferta dice que, con todo lo demás constante, el precio y la cantidad ofrecida se relacionan:", ["inversamente.",
                                                                                                                             "directamente.",
                                                                                                                             "sin relación alguna.",
                                                                                                                             "solo por escrito."], "0.5")
    h += OM(2, "A S/3.00 se traen 10 kg de limón y solo se piden 2 kg. La situación es:", ["un equilibrio estable.",
                                                                                          "una escasez de 8 kg.",
                                                                                          "un desplazamiento de la demanda.",
                                                                                          "un excedente de 8 kg."], "0.5")
    h += OM(3, "La señal típica de una escasez es:", ["cajones llenos al final del día.",
                                                      "rebajas de última hora.",
                                                      "filas de compradores y producto agotado.",
                                                      "anuncios de sobrantes."], "0.5")
    h += OM(4, "Si el precio sube desde un punto de escasez hacia el equilibrio:", ["la cantidad demandada baja y la ofrecida sube.",
                                                                                    "la cantidad demandada sube y la ofrecida baja.",
                                                                                    "ambas cantidades suben.",
                                                                                    "ninguna cantidad cambia."], "0.5")
    h += OM(5, "La «mano invisible» explica que:", ["los precios los esconde el Estado.",
                                                    "los mercados no se corrigen jamás.",
                                                    "el interés individual coordina el mercado a través del precio.",
                                                    "un solo vendedor fija todos los precios."], "0.5")
    h += OM(6, "En la tabla del limón, el precio de equilibrio S/2.00 es la fila donde:", ["la demanda supera a la oferta.",
                                                                                          "las dos cantidades valen 6 kg.",
                                                                                          "la oferta vale cero.",
                                                                                          "el precio es el más alto."], "0.5")
    h += OM(7, "Un excedente desaparece porque:", ["el municipio recoge la mercadería.",
                                                   "los compradores aceptan cualquier precio.",
                                                   "la oferta vuelve a subir el precio.",
                                                   "los vendedores rebajan y los compradores llevan más."], "0.5")
    h += OM(8, "Si las lluvias dañan la cosecha de limón, en el mercado se espera:", ["un nuevo equilibrio con precio mayor y cantidad menor.",
                                                                                      "un precio menor y cantidad mayor.",
                                                                                      "el mismo precio de siempre.",
                                                                                      "la desaparición de la demanda."], "0.5")
    h += VF(9, "El equilibrio de mercado es el punto donde la cantidad demandada iguala a la ofrecida.")
    h += VF(10, "La escasez presiona el precio hacia arriba y el excedente lo presiona hacia abajo.")
    h += VF(11, "El precio de equilibrio es el precio más barato del mercado.")
    h += VF(12, "Una cosecha abundante desplaza la oferta a la izquierda.")
    h += AP(13, "Completa: Al final del día quedan cajones sin vender porque el precio quedó sobre el equilibrio: hay " + LINEA() + ".", "1")
    h += AP(14, "Completa: La «mano invisible» fue descrita por " + LINEA() + " en 1776.", "1")
    rel = rel_tabla([
        ("Demanda ( )", "A. Relación directa con el precio."),
        ("Oferta ( )", "B. Relación inversa con el precio."),
        ("Escasez ( )", "C. Se ve en filas y producto agotado."),
        ("Excedente ( )", "D. Se ve en cajones llenos y rebajas."),
        ("Equilibrio ( )", "E. No faltan ni sobran unidades."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Precio (S/ por kg)</th><th>Kilos demandados</th><th>Kilos ofrecidos</th></tr>\n'
              '        <tr><td>1</td><td>2.50</td><td>4</td><td>8</td></tr>'
              '<tr><td>2</td><td>2.00</td><td>6</td><td>6</td></tr>'
              '<tr><td>3</td><td>1.50</td><td>8</td><td>4</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el mercado del limón de tres semanas y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿En qué semana el mercado estuvo en equilibrio? (0.5) (b) ¿Qué desequilibrio se ve en la semana 1 y de cuántos kilos? (0.5) (c) Si el precio de la semana 3 sube hasta S/2.00, ¿qué pasa con las dos cantidades? (1)</p>\n')
    h += AP(17, "El puesto de quinua del mercado registró: a S/7.00 se piden 10 kg y se traen 25; a S/5.00, 18 y 18; a S/4.00, 24 y 12. (a) ¿Cuál es el equilibrio? (1) (b) ¿Cuántos kilos sobran a S/7.00? (1) (c) ¿Qué señal se vería a S/4.00 y hacia dónde se moverá el precio? (1)", "3")
    h += AP(18, "La bodega del barrio vende panetones: en diciembre faltan por las mañanas y la bodega sube S/1.00 al precio; en enero sobran y anuncia rebajas. (a) ¿Qué desequilibrio se ve en diciembre? (1) (b) ¿Por qué el alza es una decisión razonable? (1) (c) ¿Qué hace el mecanismo de precios en enero? (1)", "3")
    h += AP(19, "¿Qué pasaría con el mercado del limón si una norma fijara su precio en S/1.00, muy por debajo del equilibrio?", "1")
    h += AP(20, "¿Por qué el equilibrio ayuda a planificar a compradores y vendedores?", "1")
    return h


SOL_C = [
    ("B", "Ley de la oferta: relación directa entre precio y cantidad ofrecida."),
    ("D", "Se traen 10 y se piden 2: sobran 8 kg, excedente."),
    ("C", "Las filas y el producto agotado son la señal visible de la escasez."),
    ("A", "Precio mayor: se piden menos unidades y se traen más; la brecha se cierra."),
    ("C", "Smith (1776): el interés individual, guiado por los precios, coordina el mercado."),
    ("B", "La fila central de la tabla: 6 kg y 6 kg."),
    ("D", "La rebaja atrae compradores y despeja el sobrante: eso elimina el excedente."),
    ("A", "Menos oferta desplaza la curva a la izquierda: precio mayor y cantidad menor en el nuevo E."),
    ("V", "Definición del equilibrio."),
    ("V", "Las dos presiones trabajan en direcciones opuestas y ambas llevan al punto E."),
    ("F", "No es el más barato. Corrección: es el precio que cuadra los planes; por debajo de él faltan unidades."),
    ("F", "Es al revés. Corrección: la abundancia desplaza la oferta a la derecha; la escasez de cosecha, a la izquierda."),
    ("excedente", "Excedente: se ofrecen más unidades de las que se piden."),
    ("Adam Smith", "Autor de La riqueza de las naciones (1776)."),
    ("1-B; 2-A; 3-C; 4-D; 5-E", "Demanda (B), oferta (A), escasez (C), excedente (D), equilibrio (E). Cada letra se usa una sola vez."),
    ("(a) en la semana 2, a S/2.00 con 6 kg y 6 kg; (b) excedente de 4 kg (8 − 4); (c) la demandada sube de 8 a 6 y la ofrecida baja de 4 a 6",
     "(a) La fila 2. (b) Se traen 8 y se piden 4. (c) El movimiento hacia el equilibrio cierra la brecha por los dos lados."),
    ("Respuesta esperada",
     "(a) S/5.00, con 18 kg y 18 kg. (b) Sobran 25 − 10 = 15 kg (excedente). (c) Se verían filas y quinua agotada temprano (escasez de 12 kg); el precio tenderá a subir hacia S/5.00."),
    ("Respuesta esperada",
     "(a) Escasez: se piden más panetones de los que la bodega puede vender a ese precio. (b) Con compradores que no alcanzan producto, cobrar S/1.00 más reduce la fila y mejora el margen; el mercado empuja el precio hacia arriba. (c) El sobrante de enero presiona rebajas: el precio baja, se llevan más unidades y el desequilibrio desaparece."),
    ("Respuesta esperada",
     "Se formaría una escasez permanente: a S/1.00 se piden 10 kg y se traen solo 2. Faltaría producto casi todo el día, aparecerían filas y revendedores, y la norma debería completarse con racionamiento, porque el precio ya no podría cumplir su función de ajuste."),
    ("Respuesta esperada",
     "Porque el precio de equilibrio resume la información del mercado: indica cuánto habrá disponible y a qué costo. El comprador planifica con precios que no cambian de golpe y el vendedor ordena su stock sabiendo que, en E, no le sobra ni le falta mercadería."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 08 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: equilibrio de mercado.</strong> De las dos fuerzas (demanda y oferta) al punto E, los desequilibrios y el mecanismo de precios, con los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m08c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="290" y="14" width="200" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">EQUILIBRIO DE MERCADO</text>
        <line x1="390" y1="56" x2="390" y2="76" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m08c)"/>
        <rect x="190" y="78" width="400" height="62" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">PUNTO E: CRUCE DE LAS DOS CURVAS</text>
        <text x="390" y="120" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">demanda (inversa) · oferta (directa) · precio y cantidad de equilibrio</text>
        <line x1="390" y1="140" x2="210" y2="168" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m08c)"/>
        <line x1="390" y1="140" x2="570" y2="168" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m08c)"/>
        <rect x="40" y="170" width="340" height="120" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="210" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">DESEQUILIBRIOS</text>
        <text x="210" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">escasez: precio bajo, faltan unidades</text>
        <text x="210" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">filas y producto agotado → precio sube</text>
        <text x="210" y="250" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">excedente: precio alto, sobran unidades</text>
        <text x="210" y="268" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">cajones llenos y rebajas → precio baja</text>
        <rect x="400" y="170" width="340" height="120" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="570" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">MECANISMO DE PRECIOS</text>
        <text x="570" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">el mercado se corrige solo: «mano invisible»</text>
        <text x="570" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Adam Smith, 1776</text>
        <text x="570" y="250" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">nadie ordena cada alza ni cada rebaja</text>
        <text x="570" y="268" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">todo desequilibrio empuja el precio hacia E</text>
        <line x1="210" y1="290" x2="330" y2="322" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m08c)"/>
        <line x1="570" y1="290" x2="450" y2="322" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m08c)"/>
        <rect x="210" y="324" width="360" height="52" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="344" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="362" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">limón y lluvias · jugos de playa · mercados de abastos · cosechas</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El cruce de demanda y oferta, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra con la escala del limón: (1) ejes; (2) curva de demanda que baja; (3) curva de oferta que sube; (4) marcar E y leer el precio y la cantidad de equilibrio. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Cruce de demanda y oferta para la pizarra">
        <defs>
          <marker id="m08d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="280" x2="640" y2="280" stroke="#20242c" stroke-width="1.6" marker-end="url(#m08d)"/>
        <line x1="70" y1="280" x2="70" y2="55" stroke="#20242c" stroke-width="1.6" marker-end="url(#m08d)"/>
        <text x="86" y="66" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: ejes (precio, kilos por semana)</text>
        <line x1="160" y1="80" x2="520" y2="220" stroke="#1f3a5f" stroke-width="2.2"/>
        <text x="528" y="230" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">paso 2: D baja</text>
        <line x1="160" y1="220" x2="520" y2="80" stroke="#3c6e3c" stroke-width="2.2"/>
        <text x="528" y="80" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">paso 3: O sube</text>
        <circle cx="340" cy="140" r="6" fill="#7a1e1e"/>
        <text x="340" y="126" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">E</text>
        <text x="354" y="156" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">paso 4: S/2.00 y 6 kg</text>
        <text x="420" y="255" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">leer en voz alta: «a S/2.00 no falta ni sobra nada»</text>
        <text x="80" y="302" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Pregunta a la sección: ¿qué pasa si el precio queda en S/1.50? ¿Y en S/2.50?</text>
        <text x="80" y="320" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Por qué casi todos los puestos del mercado cobran lo mismo por el limón?"<br>'
         '☐ Conectar: el tema 06 estudió a los compradores y el tema 07 a los vendedores; hoy se encuentran.<br>'
         '☐ Anunciar el tema: equilibrio, desequilibrios y mecanismo de precios.'),
        ("Bloque 1<br>(12 min)",
         '☐ Repasar las dos fuerzas: demanda inversa, oferta directa.<br>'
         '☐ Leer la tabla combinada del limón (Tabla 3 de este documento) fila por fila: piden, traen, diferencia.<br>'
         '☐ Verificar: cada estudiante dice qué pasa en una fila dictada.'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar el cruce paso a paso (Figura 2 de este documento): ejes, D que baja, O que sube, punto E.<br>'
         '☐ Leer E: precio y cantidad de equilibrio a la vez.<br>'
         '☐ Primer check: ¿por qué las curvas se cruzan una sola vez?'),
        ("Bloque 3<br>(12 min)",
         '☐ Escasez: precio bajo el equilibrio, faltan unidades, filas; calcular 8 − 4 = 4.<br>'
         '☐ Excedente: precio sobre el equilibrio, sobran unidades, rebajas; calcular 8 − 4 = 4.<br>'
         '☐ Clasificación guiada: tres precios dictados y su situación.'),
        ("Bloque 4<br>(9 min)",
         '☐ Mecanismo de precios y «mano invisible»: el mercado se corrige solo.<br>'
         '☐ Piura: limón tras las lluvias, jugos de playa en verano, mercados de abastos.<br>'
         '☐ Errores frecuentes: confundir escasez con excedente y creer que el equilibrio es el precio más barato.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Las dos fuerzas del mercado (versión corta)",
         ["Fuerza", "Ley", "Curva"],
         [30, 40, 30],
         [
             ("Demanda", "Inversa: precio mayor, cantidad menor", "Baja de izquierda a derecha"),
             ("Oferta", "Directa: precio mayor, cantidad mayor", "Sube de izquierda a derecha"),
             ("Cruce", "Punto E: precio y cantidad de equilibrio", "Una sola intersección"),
         ]),
        ("Tabla 3. Mercado del limón (versión corta)",
         ["Precio (S/ por kg)", "Piden (kg)", "Traen (kg)", "Situación"],
         [22, 20, 20, 38],
         [
             ("3.00", "2", "10", "Excedente: sobran 8 kg"),
             ("2.00", "6", "6", "EQUILIBRIO"),
             ("1.00", "10", "2", "Escasez: faltan 8 kg"),
         ]),
        ("Tabla 4. Desequilibrios (versión corta)",
         ["Situación", "Precio frente a E", "Señal visible"],
         [28, 30, 42],
         [
             ("Escasez", "Por debajo", "Filas, «ya no hay», agotado a mediodía"),
             ("Excedente", "Por encima", "Cajones llenos, ofertas de última hora"),
             ("Equilibrio", "En E", "Sin filas y sin sobrantes"),
         ]),
        ("Tabla 5. Regla del ajuste (versión corta)",
         ["Desequilibrio", "Presión sobre el precio", "Resultado"],
         [30, 36, 34],
         [
             ("Escasez", "Hacia arriba", "Se pide menos y se trae más"),
             ("Excedente", "Hacia abajo", "Se pide más y se trae menos"),
             ("Recuerda", "El mercado se corrige solo", "Mecanismo de precios"),
         ]),
    ]
    errores = [
        "Confundir escasez con excedente. Corrección: la escasez aparece con el precio bajo el equilibrio; el excedente, con el precio sobre el equilibrio.",
        "Creer que el equilibrio es el precio más barato. Corrección: es el precio que cuadra los planes; por debajo de él faltan unidades.",
        "Dibujar la oferta con pendiente negativa. Corrección: la ley de la oferta es directa; la curva sube de izquierda a derecha.",
        "Pensar que alguien ordena cada alza y cada rebaja. Corrección: el mecanismo de precios actúa por decisiones de compradores y vendedores.",
        "Olvidar que en E se determinan dos cifras. Corrección: el precio y la cantidad de equilibrio se fijan a la vez.",
    ]
    preguntas = [
        "¿Qué producto del barrio se agota temprano y qué indica eso sobre su precio?",
        "¿Por qué los puestos del mercado central cobran precios casi iguales por el mismo producto?",
        "¿Qué pasaría con los jugos de la playa si llegara el doble de turistas?",
        "¿Cómo te ayudaría leer una tabla de demanda y oferta antes de ir al mercado?",
    ]
    cotejo = [
        "Leer una tabla combinada de demanda y oferta e identificar el equilibrio.",
        "Encontrar el punto E en el gráfico y nombrar el precio y la cantidad de equilibrio.",
        "Calcular cuánto falta o sobra a un precio dado y nombrar el desequilibrio.",
        "Explicar el mecanismo de precios con un ejemplo de Piura.",
        "Distinguir la señal de escasez (filas) de la de excedente (sobrantes).",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar primero las dos curvas y pedir a la sección que prediga dónde se cruzan antes de marcar E; completar la tabla del limón fila por fila con la sección. Encerrar «bajo el equilibrio hay escasez; sobre el equilibrio hay excedente» en un recuadro doble: es la regla que más se olvida.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que describa qué pasa a S/1.50 y a S/2.50 usando la tabla antes de mostrarlo en el gráfico. Cerrar preguntando qué producto del barrio está hoy con filas y cuál con sobrantes.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
