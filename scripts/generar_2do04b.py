#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 04 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do04 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (punto de equilibrio)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (costos y precios)", "1"),
    ("Razonamiento (registro y decisiones)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 04 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "Un costo fijo:", ["desaparece si la empresa no produce nada.",
                                  "no cambia con la cantidad producida.",
                                  "afecta solo a las fábricas grandes.",
                                  "se calcula dividiendo el costo total entre las unidades."], "0.5")
    h += OM(2, "Son costos variables:", ["el alquiler y el seguro anual.",
                                         "el sueldo del administrador y el permiso.",
                                         "ninguno de los anteriores.",
                                         "los insumos, la materia prima y las comisiones por venta."], "0.5")
    h += OM(3, "El ingreso total se calcula:", ["multiplicando el precio por la cantidad vendida.",
                                                "sumando todos los precios de la lista.",
                                                "restando los costos de las unidades.",
                                                "dividiendo el costo total entre el precio."], "0.5")
    h += OM(4, "El beneficio de la empresa es:", ["el dinero que entra por las ventas.",
                                                 "el dinero que sale por los insumos.",
                                                 "el ingreso total menos el costo total.",
                                                 "el costo fijo más el costo variable."], "0.5")
    h += OM(5, "El punto de equilibrio en unidades se calcula:", ["dividiendo el ingreso total entre el precio.",
                                                                  "dividiendo los costos fijos entre el margen de contribución.",
                                                                  "multiplicando el costo fijo por las unidades vendidas.",
                                                                  "sumando el costo fijo y el costo variable."], "0.5")
    h += OM(6, "Si el costo total es S/700 y se produjeron 500 unidades, el costo medio es:", ["S/1.40.", "S/7.00.", "S/0.70.", "S/14.00."], "0.5")
    h += OM(7, "Estar en el punto de equilibrio significa:", ["alcanzar el máximo beneficio del año.",
                                                              "dejar de pagar los costos variables.",
                                                              "duplicar el ingreso del mes.",
                                                              "que el ingreso total iguala al costo total: no se gana ni se pierde."], "0.5")
    h += OM(8, "Un ejemplo de costo fijo de un taller de cerámica de Chulucanas es:", ["la arcilla de cada pieza.",
                                                                                       "el empaque de cada pedido.",
                                                                                       "el alquiler mensual del taller.",
                                                                                       "la comisión por cada venta."], "0.5")
    h += VF(9, "El costo total se calcula sumando el costo fijo y el costo variable.")
    h += VF(10, "El punto de equilibrio es el nivel de ventas donde el beneficio es máximo.")
    h += VF(11, "Si el ingreso total es menor que el costo total, la empresa registra una pérdida.")
    h += VF(12, "El costo variable no depende de la cantidad producida.")
    h += AP(13, "Completa: El ingreso total se calcula multiplicando el precio por la " + LINEA() + " vendida.", "1")
    h += AP(14, "Completa: La producción en la que el ingreso total iguala al costo total se llama punto de " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Costo fijo ( )", "A. Costo que sube o baja con la producción."),
        ("Costo variable ( )", "B. Costo que no cambia con la producción."),
        ("Ingreso total ( )", "C. Ingreso total menos costo total."),
        ("Beneficio ( )", "D. Precio por cantidad vendida."),
        ("Punto de equilibrio ( )", "E. Producción con beneficio igual a cero."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mes</th><th>Unidades vendidas</th><th>Ingreso total (S/)</th><th>Costo total (S/)</th></tr>\n'
              '        <tr><td>Enero</td><td>200</td><td>2 000</td><td>2 100</td></tr>'
              '<tr><td>Febrero</td><td>250</td><td>2 500</td><td>2 400</td></tr>'
              '<tr><td>Marzo</td><td>300</td><td>3 000</td><td>2 700</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las ventas de una bodega y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿En qué mes hubo pérdida y de cuánto? (0.5) (b) ¿Cuál fue el beneficio de febrero? (0.5) (c) ¿Por qué el beneficio crece más rápido que el número de unidades vendidas? (1)</p>\n')
    h += AP(17, "Una juguería de Piura paga S/450 de costos fijos al mes; cada jugo le cuesta S/2.50 de insumos y lo vende a S/4.00. (a) Calcula el margen de contribución. (0.5) (b) Calcula el punto de equilibrio en jugos. (1) (c) Si vende 400 jugos, calcula el ingreso total, el costo total y el beneficio. (1.5)", "3")
    h += AP(18, "Una pollería tiene costos fijos de S/1 200 al mes; cada menú cuesta S/9 de insumos y se vende a S/15. (a) Calcula el punto de equilibrio en menús. (1) (b) Si vende 250 menús, calcula su beneficio. (1) (c) Si los costos fijos suben a S/1 500 por un alquiler mayor, calcula el nuevo punto de equilibrio y explica el cambio. (1)", "3")
    h += AP(19, "¿Por qué el costo fijo pesa menos por unidad cuando la empresa produce más?", "1")
    h += AP(20, "Un compañero dice: «Si la empresa vende mucho, siempre gana». ¿Es siempre cierto? Explica.", "1")
    return h


SOL_A = [
    ("B", "El costo fijo no cambia con la cantidad producida; las demás opciones lo confunden con otras medidas."),
    ("D", "Insumos, materia prima y comisiones dependen de la producción o de la venta; alquiler, sueldo y permiso son fijos."),
    ("A", "Ingreso total = precio × cantidad vendida (IT = P × Q)."),
    ("C", "Beneficio = ingreso total − costo total."),
    ("B", "Punto de equilibrio = costos fijos ÷ margen de contribución."),
    ("A", "Costo medio = CT ÷ Q = 700 ÷ 500 = S/1.40."),
    ("D", "En el punto de equilibrio IT = CT: el beneficio es cero, no máximo ni negativo."),
    ("C", "El alquiler mensual del taller no cambia con las piezas; arcilla, empaques y comisión son variables."),
    ("V", "CT = CF + CV: la definición del tema."),
    ("F", "En el punto de equilibrio el beneficio es cero. Corrección: es el nivel donde el ingreso iguala al costo total."),
    ("V", "Pérdida = resultado negativo cuando CT supera a IT."),
    ("F", "El costo variable depende de la cantidad. Corrección: sube o baja según la producción o la venta."),
    ("cantidad", "IT = P × Q: precio por cantidad vendida."),
    ("equilibrio", "Punto de equilibrio: beneficio igual a cero."),
    ("1-B; 2-A; 3-D; 4-C; 5-E", "Costo fijo (B), costo variable (A), ingreso total (D), beneficio (C), punto de equilibrio (E). Cada letra se usa una sola vez."),
    ("(a) enero: pérdida de S/100; (b) S/100; (c) porque cada unidad adicional aporta el margen de contribución (S/4) y el costo fijo ya está cubierto",
     "(a) Enero: 2 000 − 2 100 = −100. (b) Febrero: 2 500 − 2 400 = +100. (c) Margen S/4 por unidad; el punto de equilibrio es 225 unidades (900 ÷ 4), después cada venta suma beneficio."),
    ("Respuesta esperada",
     "(a) Margen = 4.00 − 2.50 = S/1.50. (b) PE = 450 ÷ 1.50 = 300 jugos. (c) IT = 4.00 × 400 = S/1 600; CT = 450 + 2.50 × 400 = S/1 450; B = S/150."),
    ("Respuesta esperada",
     "(a) Margen = 15 − 9 = S/6; PE = 1 200 ÷ 6 = 200 menús. (b) IT = 15 × 250 = 3 750; CT = 1 200 + 9 × 250 = 3 450; B = S/300. (c) Nuevo PE = 1 500 ÷ 6 = 250 menús: al subir el costo fijo, el negocio necesita vender más para no perder."),
    ("Respuesta esperada",
     "El costo fijo es un monto único que se reparte entre todas las unidades: al producir más, cada unidad soporta una parte menor de ese monto, el costo medio baja y el negocio se vuelve más eficiente por unidad."),
    ("Respuesta esperada",
     "No es siempre cierto: si el precio es menor que el costo variable unitario, cada venta añade pérdida, y si los costos totales superan al ingreso, la empresa pierde aunque venda mucho. Ganar exige cubrir el punto de equilibrio y mantener margen positivo."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 04 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El costo variable:", ["no cambia con la cantidad producida.",
                                      "es siempre el alquiler del local.",
                                      "sube o baja con la cantidad producida.",
                                      "se paga una sola vez al año."], "0.5")
    h += OM(2, "El ingreso de una cevichería es:", ["el dinero que entra por cada menú vendido.",
                                                    "el pago del alquiler del local.",
                                                    "la compra del pescado del día.",
                                                    "el sueldo del mozo."], "0.5")
    h += OM(3, "La fórmula del costo medio es:", ["precio × cantidad.",
                                                  "costo fijo + costo variable.",
                                                  "ingreso total − costo total.",
                                                  "costo total ÷ cantidad producida."], "0.5")
    h += OM(4, "Si el ingreso total es S/800 y el costo total S/700, la empresa:", ["pierde S/100.",
                                                                                   "gana S/100.",
                                                                                   "está en su punto de equilibrio.",
                                                                                   "no tiene resultado."], "0.5")
    h += OM(5, "El margen de contribución se calcula:", ["restando el costo fijo al ingreso total.",
                                                         "restando el costo variable unitario al precio.",
                                                         "multiplicando el precio por la cantidad.",
                                                         "sumando todos los costos del mes."], "0.5")
    h += OM(6, "Una panadería con costo fijo de S/600, precio de S/2.50 y costo variable de S/1.50 por pan alcanza su punto de equilibrio vendiendo:", ["300 panes.", "400 panes.", "600 panes.", "900 panes."], "0.5")
    h += OM(7, "Un ejemplo de costo fijo de una agroexportadora de mango es:", ["el alquiler del almacén.",
                                                                               "las cajas de cada pedido.",
                                                                               "la cosecha por tonelada.",
                                                                               "el transporte por viaje."], "0.5")
    h += OM(8, "Que el costo medio baje al producir más se debe a:", ["que el precio siempre sube.",
                                                                     "que el costo variable desaparece.",
                                                                     "que los insumos se regalan.",
                                                                     "que el costo fijo se reparte entre más unidades."], "0.5")
    h += VF(9, "En el punto de equilibrio la empresa no gana ni pierde.")
    h += VF(10, "El sueldo mensual del administrador es un costo variable.")
    h += VF(11, "Si el precio baja y los costos no cambian, el punto de equilibrio sube.")
    h += VF(12, "El ingreso total se calcula sumando todos los precios de la lista.")
    h += AP(13, "Completa: El costo que sube o baja según la cantidad producida es el costo " + LINEA() + ".", "1")
    h += AP(14, "Completa: El margen de contribución se calcula restando el costo variable unitario al " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Ingreso total ( )", "A. Costo fijo más costo variable."),
        ("Costo total ( )", "B. Ocurre cuando el ingreso no alcanza al costo total."),
        ("Beneficio ( )", "C. Ingreso total menos costo total."),
        ("Pérdida ( )", "D. Precio multiplicado por la cantidad vendida."),
        ("Punto de equilibrio ( )", "E. Producción donde el ingreso iguala al costo total."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mes</th><th>Panes vendidos</th><th>Ingreso total (S/)</th><th>Costo total (S/)</th></tr>\n'
              '        <tr><td>Abril</td><td>500</td><td>1 250</td><td>1 350</td></tr>'
              '<tr><td>Mayo</td><td>700</td><td>1 750</td><td>1 650</td></tr>'
              '<tr><td>Junio</td><td>600</td><td>1 500</td><td>1 500</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las ventas de una panadería y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿En qué mes hubo pérdida y de cuánto? (0.5) (b) ¿En qué mes el resultado fue cero? (0.5) (c) ¿Cuántos panes debe vender la panadería para su punto de equilibrio? Muestra el cálculo. (1)</p>\n')
    h += AP(17, "El puesto de emolientes tiene costo fijo de S/300 al mes, precio de S/1.60 y costo variable de S/0.80 por vaso. (a) Calcula el punto de equilibrio en vasos. (1) (b) Si vende 500 vasos, calcula el beneficio. (1) (c) Si el precio baja a S/1.40 con los mismos costos, calcula el nuevo punto de equilibrio y explica el cambio. (1)", "3")
    h += AP(18, "La artesana de Chulucanas tiene costos fijos de S/800, vende cada pieza a S/20 y cada pieza le cuesta S/12 de insumos. (a) Calcula el punto de equilibrio en piezas. (1) (b) Si vende 120 piezas, calcula su beneficio. (1) (c) Ofrece un descuento y el precio pasa a S/18: calcula el nuevo punto de equilibrio y comenta si le conviene. (1)", "3")
    h += AP(19, "¿Por qué dos empresas del mismo rubro pueden tener puntos de equilibrio distintos?", "1")
    h += AP(20, "¿Qué información necesita el dueño de una bodega para calcular su punto de equilibrio y dónde la encuentra?", "1")
    return h


SOL_B = [
    ("C", "El costo variable sube o baja con la producción; las demás lo confunden con el costo fijo."),
    ("A", "El ingreso es el dinero que entra por las ventas; alquiler y sueldos son costos, y el pescado es un costo variable."),
    ("D", "Costo medio = costo total ÷ cantidad producida."),
    ("B", "Beneficio = 800 − 700 = S/100; pierde o equilibrio solo si la diferencia es negativa o cero."),
    ("B", "Margen de contribución = precio − costo variable unitario."),
    ("C", "Margen = 2.50 − 1.50 = S/1.00; PE = 600 ÷ 1.00 = 600 panes."),
    ("A", "El alquiler del almacén no cambia con la cosecha; cajas, cosecha y transporte son variables."),
    ("D", "Al producir más, el costo fijo se reparte entre más unidades y el costo medio por unidad baja."),
    ("V", "En el punto de equilibrio IT = CT: beneficio cero."),
    ("F", "El sueldo administrativo es fijo. Corrección: se paga aunque la producción varíe."),
    ("V", "Con precio menor, el margen baja y se necesitan más ventas para cubrir los costos fijos."),
    ("F", "Corrección: el ingreso total se calcula multiplicando el precio por la cantidad vendida (IT = P × Q)."),
    ("variable", "Costo variable: insumos, materia prima, empaques."),
    ("precio", "Margen de contribución = precio − costo variable unitario."),
    ("1-D; 2-A; 3-C; 4-B; 5-E", "Ingreso total (D), costo total (A), beneficio (C), pérdida (B), punto de equilibrio (E). Cada letra se usa una sola vez."),
    ("(a) abril: pérdida de S/100; (b) junio; (c) 600 panes: PE = costo fijo ÷ margen = 600 ÷ (2.50 − 1.50) = 600 panes",
     "(a) Abril: 1 250 − 1 350 = −100. (b) Junio: IT = CT = 1 500. (c) La fórmula del margen de contribución confirma el resultado de la tabla."),
    ("Respuesta esperada",
     "(a) Margen = 1.60 − 0.80 = S/0.80; PE = 300 ÷ 0.80 = 375 vasos. (b) IT = 800; CT = 300 + 400 = 700; B = S/100. (c) Nuevo margen = 1.40 − 0.80 = S/0.60; nuevo PE = 300 ÷ 0.60 = 500 vasos: al bajar el precio, se necesitan más ventas para no perder."),
    ("Respuesta esperada",
     "(a) Margen = 20 − 12 = S/8; PE = 800 ÷ 8 = 100 piezas. (b) IT = 2 400; CT = 800 + 1 440 = 2 240; B = S/160. (c) Con precio S/18 el margen es S/6 y el PE = 800 ÷ 6 = 133.33, es decir, 134 piezas: el descuento solo conviene si la demanda crece hasta ese nivel o más."),
    ("Respuesta esperada",
     "El punto de equilibrio depende de los costos fijos, del costo variable unitario y del precio de cada empresa: un negocio con alquiler mayor, insumos más caros o precio distinto necesita vender más (o menos) que otro del mismo rubro para cubrir sus costos."),
    ("Respuesta esperada",
     "Necesita sus costos fijos totales, el costo variable de cada unidad y el precio de venta; los encuentra en el registro de boletas, recibos y comprobantes de cada venta y gasto. Sin registro ordenado, el cálculo del punto de equilibrio es imposible."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 04 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "El costo total es:", ["la suma del costo fijo y el costo variable.",
                                      "el precio multiplicado por la cantidad.",
                                      "el ingreso menos el beneficio.",
                                      "el costo fijo dividido entre las unidades."], "0.5")
    h += OM(2, "Si el costo total es S/2 500 y la producción de 250 unidades, el costo medio es:", ["S/25.00.", "S/10.00.", "S/1.00.", "S/100.00."], "0.5")
    h += OM(3, "El beneficio de la empresa se obtiene:", ["sumando el ingreso y los costos.",
                                                          "multiplicando el margen por el costo fijo.",
                                                          "restando el costo total al ingreso total.",
                                                          "dividiendo el ingreso entre el precio."], "0.5")
    h += OM(4, "Una empresa registra pérdida cuando:", ["vende más que su punto de equilibrio.",
                                                        "el margen de contribución es positivo.",
                                                        "el costo fijo se paga puntualmente.",
                                                        "el ingreso total es menor que el costo total."], "0.5")
    h += OM(5, "Vender exactamente en el punto de equilibrio:", ["no deja ganancia ni pérdida.",
                                                                 "duplica el beneficio del mes.",
                                                                 "elimina los costos fijos.",
                                                                 "garantiza el máximo ingreso."], "0.5")
    h += OM(6, "Un ejemplo de costo variable de una pollería es:", ["el alquiler del local.",
                                                                    "el permiso municipal anual.",
                                                                    "el pollo y los insumos de cada menú.",
                                                                    "el sueldo mensual del administrador."], "0.5")
    h += OM(7, "Si el margen de contribución es negativo:", ["la empresa está en su punto de equilibrio.",
                                                             "pierde dinero en cada unidad vendida.",
                                                             "gana en cada unidad adicional.",
                                                             "no afecta su resultado."], "0.5")
    h += OM(8, "El costo fijo de una bodega de barrio es:", ["la mercadería que se compra cada día.",
                                                            "la comisión por cada venta.",
                                                            "las bolsas de cada cliente.",
                                                            "el alquiler mensual del local."], "0.5")
    h += VF(9, "El ingreso total se obtiene multiplicando el precio por la cantidad vendida.")
    h += VF(10, "El costo fijo aumenta cuando la empresa vende más unidades.")
    h += VF(11, "El registro de boletas permite calcular ingresos y costos con orden.")
    h += VF(12, "Con el mismo precio, un costo variable unitario más bajo reduce el punto de equilibrio.")
    h += AP(13, "Completa: El costo " + LINEA() + " se calcula dividiendo el costo total entre la cantidad producida.", "1")
    h += AP(14, "Completa: Cuando el ingreso total es menor que el costo total, la empresa obtiene una " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Costo fijo ( )", "A. Costo total dividido entre la cantidad."),
        ("Costo variable ( )", "B. Precio menos costo variable unitario."),
        ("Costo medio ( )", "C. Alquiler, permiso y sueldo administrativo."),
        ("Ingreso total ( )", "D. Materia prima, insumos y comisiones."),
        ("Margen de contribución ( )", "E. Precio multiplicado por la cantidad vendida."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mes</th><th>Piezas vendidas</th><th>Ingreso total (S/)</th><th>Costo total (S/)</th></tr>\n'
              '        <tr><td>Enero</td><td>80</td><td>1 600</td><td>1 760</td></tr>'
              '<tr><td>Febrero</td><td>100</td><td>2 000</td><td>2 000</td></tr>'
              '<tr><td>Marzo</td><td>130</td><td>2 600</td><td>2 360</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las ventas del taller de cerámica de Chulucanas y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿En qué mes hubo pérdida y de cuánto? (0.5) (b) ¿En qué mes la tabla muestra el punto de equilibrio? (0.5) (c) ¿Cuánto aumenta el beneficio por cada pieza adicional vendida? Justifica. (1)</p>\n')
    h += AP(17, "Una agroexportadora de mango tiene costos fijos de S/24 000 por cosecha; cada caja se vende a S/22 y cuesta S/10. (a) Calcula el margen de contribución. (0.5) (b) Calcula el punto de equilibrio en cajas. (1) (c) Si cosecha y vende 2 200 cajas, calcula el ingreso total, el costo total y el beneficio. (1.5)", "3")
    h += AP(18, "Un emprendimiento familiar vende filtros artesanales de agua: instaló su taller con S/150 de costo fijo; cada filtro cuesta S/20 y se vende a S/35. (a) Calcula el punto de equilibrio en unidades. (1) (b) Si vende 15 filtros, calcula su beneficio. (1) (c) Si un préstamo sube el costo fijo a S/300, calcula el nuevo punto de equilibrio. (1)", "3")
    h += AP(19, "¿Por qué «vender más» no es lo mismo que «ganar más»?", "1")
    h += AP(20, "Un negocio no registra sus ventas con boletas. ¿Qué problemas traerá para calcular ingresos, costos y beneficios?", "1")
    return h


SOL_C = [
    ("A", "Costo total = costo fijo + costo variable (CT = CF + CV)."),
    ("B", "Costo medio = 2 500 ÷ 250 = S/10 por unidad."),
    ("C", "Beneficio = ingreso total − costo total."),
    ("D", "Pérdida: el costo total supera al ingreso total; las demás describen situaciones de beneficio o equilibrio."),
    ("A", "En el punto de equilibrio IT = CT: el beneficio es exactamente cero."),
    ("C", "El pollo y los insumos cambian con cada menú; alquiler, permiso y sueldo administrativo son fijos."),
    ("B", "Margen negativo: el precio no cubre el costo variable unitario; cada venta aumenta la pérdida."),
    ("D", "El alquiler mensual no cambia con las ventas; mercadería, comisiones y bolsas son variables."),
    ("V", "IT = P × Q: definición del ingreso total."),
    ("F", "El costo fijo no cambia con las ventas. Corrección: se mantiene igual aunque se venda más o menos."),
    ("V", "El registro ordenado es la base para medir ingresos y costos del periodo."),
    ("V", "Un costo variable unitario menor aumenta el margen de contribución y reduce el punto de equilibrio."),
    ("medio", "Costo medio = costo total ÷ cantidad producida."),
    ("pérdida", "Pérdida: resultado negativo del periodo."),
    ("1-C; 2-D; 3-A; 4-E; 5-B", "Costo fijo (C), costo variable (D), costo medio (A), ingreso total (E), margen de contribución (B). Cada letra se usa una sola vez."),
    ("(a) enero: pérdida de S/160; (b) febrero, con 100 piezas; (c) S/8 por pieza: el margen de contribución (20 − 12)",
     "(a) Enero: 1 600 − 1 760 = −160. (b) Febrero: IT = CT = 2 000, el punto de equilibrio de 100 piezas. (c) Cada pieza aporta el margen S/8; el costo fijo ya está cubierto."),
    ("Respuesta esperada",
     "(a) Margen = 22 − 10 = S/12. (b) PE = 24 000 ÷ 12 = 2 000 cajas. (c) IT = 22 × 2 200 = S/48 400; CT = 24 000 + 10 × 2 200 = S/46 000; B = S/2 400."),
    ("Respuesta esperada",
     "(a) Margen = 35 − 20 = S/15; PE = 150 ÷ 15 = 10 filtros. (b) IT = 525; CT = 150 + 300 = 450; B = S/75. (c) Nuevo PE = 300 ÷ 15 = 20 filtros: el préstamo eleva el costo fijo y obliga a vender el doble para no perder."),
    ("Respuesta esperada",
     "Vender más solo aumenta el beneficio si el margen de contribución es positivo y los costos totales quedan cubiertos; vender por debajo del costo variable unitario suma pérdida en cada unidad. El objetivo real es superar el punto de equilibrio con margen, no acumular ventas a cualquier precio."),
    ("Respuesta esperada",
     "Sin registro no se conoce el ingreso total real ni el costo total, no se puede calcular el beneficio ni el punto de equilibrio, y las decisiones sobre precios o gastos se toman a ciegas. Además, la empresa incumple la exigencia de entregar comprobantes por cada venta. Se admite cualquier respuesta equivalente."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 04 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: el resultado económico de la empresa.</strong> Dos flujos (costos e ingresos) se comparan para obtener el beneficio o la pérdida; el margen de contribución permite calcular el punto de equilibrio. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m04c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="260" y="14" width="260" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">RESULTADO ECONÓMICO</text>
        <line x1="330" y1="56" x2="230" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m04c)"/>
        <line x1="450" y1="56" x2="550" y2="92" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m04c)"/>
        <rect x="40" y="94" width="300" height="180" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="190" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">COSTOS</text>
        <text x="190" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">1. Fijos: alquiler, permiso, sueldo administrativo</text>
        <text x="190" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">2. Variables: insumos, materia prima, empaques</text>
        <text x="190" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">3. Total: CT = CF + CV</text>
        <text x="190" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">4. Medio: CMe = CT ÷ Q</text>
        <text x="190" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">Clasificar bien los costos es la mitad del cálculo</text>
        <rect x="440" y="94" width="300" height="180" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="590" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">INGRESOS</text>
        <text x="590" y="138" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">1. Total: IT = P × Q</text>
        <text x="590" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">2. Medio: el precio de cada unidad</text>
        <text x="590" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">3. Marginal: la venta de una unidad más</text>
        <text x="590" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">4. Registro: boleta de cada venta</text>
        <text x="590" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">El ingreso lo decide el mercado</text>
        <line x1="190" y1="274" x2="330" y2="316" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m04c)"/>
        <line x1="590" y1="274" x2="450" y2="316" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m04c)"/>
        <rect x="220" y="318" width="340" height="54" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="390" y="338" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">BENEFICIO O PÉRDIDA</text>
        <text x="390" y="356" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">B = IT − CT · PE = CF ÷ (P − costo variable unitario)</text>
        <text x="390" y="390" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">positivo: beneficio · negativo: pérdida · cero: punto de equilibrio</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El gráfico del punto de equilibrio, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) ejes: cantidad vendida y soles por mes; (2) línea horizontal del costo fijo (S/300); (3) línea del costo total (parte de S/300 y crece con cada unidad) y línea del ingreso total (parte del origen); (4) marcar el cruce: el punto de equilibrio del puesto de emolientes (375 vasos, S/600). Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Gráfico del punto de equilibrio para la pizarra">
        <defs>
          <marker id="m04d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="290" x2="655" y2="290" stroke="#20242c" stroke-width="1.6" marker-end="url(#m04d)"/>
        <line x1="70" y1="290" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m04d)"/>
        <text x="86" y="62" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: ejes (cantidad, soles)</text>
        <line x1="70" y1="210" x2="640" y2="210" stroke="#1f3a5f" stroke-width="2"/>
        <text x="90" y="204" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">paso 2: costo fijo S/300</text>
        <line x1="70" y1="210" x2="640" y2="70" stroke="#7a1e1e" stroke-width="2"/>
        <text x="330" y="120" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">paso 3: costo total (CF + CV)</text>
        <line x1="70" y1="290" x2="640" y2="16" stroke="#3c6e3c" stroke-width="2"/>
        <text x="540" y="52" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">paso 3: ingreso total (P × Q)</text>
        <line x1="426" y1="130" x2="426" y2="290" stroke="#8a5a13" stroke-width="1.2" stroke-dasharray="5,4"/>
        <circle cx="426" cy="130" r="5" fill="#8a5a13"/>
        <text x="440" y="122" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">paso 4: cruce = punto de equilibrio (375 vasos; S/600)</text>
        <text x="240" y="245" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">antes del cruce: pérdida</text>
        <text x="490" y="170" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">después: beneficio</text>
        <text x="80" y="316" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Leer en voz alta: «el punto de equilibrio no es el máximo beneficio, es el mínimo para no perder».</text>
        <text x="80" y="334" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Cómo sabes si tu negocio gana o solo recibe dinero?" Concluir: recibir dinero no es lo mismo que ganar.<br>'
         '☐ Conectar: en 1.º, ingresos y gastos del hogar; en temas anteriores, la empresa y el empresario. Hoy: las cuentas de la empresa.<br>'
         '☐ Anunciar el tema: costos, ingresos, beneficio y punto de equilibrio.'),
        ("Bloque 1<br>(12 min)",
         '☐ Costos fijos y variables con ejemplos del distrito: alquiler frente a insumos.<br>'
         '☐ Fórmulas en la pizarra: CT = CF + CV y CMe = CT ÷ Q.<br>'
         '☐ Ejercicio rápido: clasificar seis costos de una cevichería piurana.'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar el gráfico del punto de equilibrio (Figura 2 de este documento): CF, CT e IT.<br>'
         '☐ Marcar el cruce: puesto de emolientes, 375 vasos y S/600.<br>'
         '☐ Tres resultados posibles: beneficio, pérdida y equilibrio con la tabla de ventas mensuales.'),
        ("Bloque 3<br>(12 min)",
         '☐ Margen de contribución: P − costo variable unitario; PE = CF ÷ margen.<br>'
         '☐ Práctica guiada: ¿qué pasa con el PE si sube el alquiler? ¿Y si baja el precio?<br>'
         '☐ Verificar: cada estudiante recalcula el punto de equilibrio cambiando un dato.'),
        ("Bloque 4<br>(9 min)",
         '☐ Piura: taller de Chulucanas, pollería y agroexportadora de mango con la misma fórmula.<br>'
         '☐ Importancia del registro: boleta y anotación de cada venta y costo del mes.<br>'
         '☐ Resolver dudas sobre fórmulas y unidades (soles por unidad, unidades por mes).'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Costos de la empresa (versión corta)",
         ["Tipo", "Qué es", "Ejemplo"],
         [22, 40, 38],
         [
             ("Fijo", "No cambia con la producción", "Alquiler del local"),
             ("Variable", "Cambia con la producción", "Insumos de cada unidad"),
             ("Total", "CF + CV", "S/300 + S/400 = S/700"),
             ("Medio", "CT ÷ Q", "S/700 ÷ 500 = S/1.40"),
         ]),
        ("Tabla 3. Medidas clave (versión corta)",
         ["Medida", "Fórmula", "Ejemplo (emolientes)"],
         [30, 36, 34],
         [
             ("Ingreso total", "P × Q", "S/1.60 × 500 = S/800"),
             ("Beneficio", "IT − CT", "S/800 − S/700 = S/100"),
             ("Margen de contribución", "P − cvu", "S/1.60 − S/0.80 = S/0.80"),
             ("Punto de equilibrio", "CF ÷ margen", "S/300 ÷ S/0.80 = 375 vasos"),
         ]),
        ("Tabla 4. Tres resultados (versión corta)",
         ["Resultado", "Condición", "Ejemplo"],
         [30, 35, 35],
         [
             ("Beneficio", "IT mayor que CT", "+S/100 con 500 vasos"),
             ("Punto de equilibrio", "IT igual a CT", "S/600 = S/600 con 375 vasos"),
             ("Pérdida", "IT menor que CT", "−S/60 con 300 vasos"),
         ]),
        ("Tabla 5. Empresas de Piura (versión corta)",
         ["Empresa", "Costo fijo típico", "Costo variable típico"],
         [30, 35, 35],
         [
             ("Puesto de emolientes", "Espacio y permiso", "Vaso e insumos"),
             ("Taller de Chulucanas", "Alquiler y horno", "Arcilla y empaques"),
             ("Pollería", "Alquiler y sueldos", "Pollo y gas de cada menú"),
             ("Agroexportadora", "Almacén y administrativos", "Cajas y transporte"),
         ]),
    ]
    errores = [
        "Confundir el costo fijo con el variable. Corrección: preguntar siempre «¿cambia si produzco más?».",
        "Creer que el punto de equilibrio es el máximo beneficio. Corrección: es el nivel donde el beneficio es cero.",
        "Calcular el ingreso sumando precios en lugar de multiplicar precio por cantidad. Corrección: IT = P × Q.",
        "Obtener el costo medio dividiendo solo el costo fijo. Corrección: el costo medio usa el costo total (CT ÷ Q).",
        "Pensar que vender siempre es ganar. Corrección: si el precio no cubre el costo variable unitario, cada venta añade pérdida.",
    ]
    preguntas = [
        "¿Qué costos fijos y variables tiene el negocio de tu familia o de un vecino?",
        "¿Qué pasa con el punto de equilibrio si sube el alquiler del local?",
        "¿Por qué bajar el precio puede obligar a vender más para no perder?",
        "¿Qué registros necesita un negocio para conocer su beneficio real del mes?",
    ]
    cotejo = [
        "Clasificar costos fijos y variables con ejemplos piuranos.",
        "Calcular el ingreso total, el costo total y el costo medio.",
        "Determinar el beneficio o la pérdida comparando ingreso y costo.",
        "Calcular el punto de equilibrio con el margen de contribución.",
        "Explicar con un caso de Piura cómo el registro permite decidir mejor.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar primero la caja central y preguntar a la sección de qué lado van los pagos y de qué lado las ventas; completar cada caja con participación. Encerrar «el punto de equilibrio no es el máximo beneficio» en un recuadro doble: es la idea que más se confunde al calcular el resultado empresarial.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que proponga qué línea se dibuja primero y por qué (el costo fijo, porque no depende de las ventas). Cerrar preguntando cuántas unidades vende a diario un negocio conocido de la sección y si supera su propio punto de equilibrio.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
