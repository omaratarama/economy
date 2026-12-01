#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 09 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do09 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (elasticidad e ingreso total)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (determinantes de la elasticidad)", "1"),
    ("Razonamiento (elasticidad de la oferta)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 09 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La elasticidad-precio de la demanda mide:", ["el ingreso de las familias del barrio.",
                                                             "cuánto reacciona la cantidad demandada ante un cambio del precio.",
                                                             "el precio de equilibrio del mercado.",
                                                             "los costos fijos del vendedor."], "0.5")
    h += OM(2, "Si el precio de un bien sube 10 % y la cantidad demandada baja 20 %, la demanda es:", ["inelástica.",
                                                                                                      "de elasticidad unitaria.",
                                                                                                      "nula.",
                                                                                                      "elástica: el coeficiente es 2."], "0.5")
    h += OM(3, "En el gráfico, la demanda elástica se dibuja:", ["más plana que la inelástica.",
                                                                 "más empinada que la inelástica.",
                                                                 "como una línea vertical.",
                                                                 "con pendiente positiva."], "0.5")
    h += OM(4, "Un bien de primera necesidad suele tener demanda:", ["elástica.",
                                                                     "de elasticidad unitaria.",
                                                                     "inelástica: la necesidad manda.",
                                                                     "nula."], "0.5")
    h += OM(5, "A corto plazo, la elasticidad de la oferta suele ser:", ["elástica.",
                                                                         "inelástica: la producción casi no puede cambiar.",
                                                                         "nula.",
                                                                         "unitaria."], "0.5")
    h += OM(6, "El ingreso total del vendedor se calcula:", ["sumando el precio y la cantidad.",
                                                             "restando la cantidad al precio.",
                                                             "dividiendo la cantidad entre el precio.",
                                                             "multiplicando el precio por la cantidad vendida."], "0.5")
    h += OM(7, "Con demanda inelástica, al subir el precio el ingreso total:", ["sube: la cantidad cae poco.",
                                                                                "baja de golpe.",
                                                                                "desaparece.",
                                                                                "no puede calcularse."], "0.5")
    h += OM(8, "Los sustitutos cercanos hacen que la demanda sea:", ["más inelástica.",
                                                                     "siempre unitaria.",
                                                                     "más elástica.",
                                                                     "imposible de medir."], "0.5")
    h += VF(9, "Un coeficiente de elasticidad igual a 2 indica una demanda elástica.")
    h += VF(10, "Con demanda elástica, subir el precio siempre aumenta el ingreso total.")
    h += VF(11, "El tiempo amplía la elasticidad tanto de la demanda como de la oferta.")
    h += VF(12, "El agua embotellada en la playa suele tener demanda elástica.")
    h += AP(13, "Completa: Cuando el coeficiente es menor que 1, la demanda se llama " + LINEA() + ".", "1")
    h += AP(14, "Completa: El ingreso del vendedor se calcula multiplicando el precio por la cantidad: es el ingreso " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Demanda elástica ( )", "A. Coeficiente mayor que 1: curva plana."),
        ("Demanda inelástica ( )", "B. Coeficiente menor que 1: curva empinada."),
        ("Ingreso total ( )", "C. Precio multiplicado por la cantidad vendida."),
        ("Sustitutos cercanos ( )", "D. Hacen la demanda más elástica."),
        ("Corto plazo ( )", "E. Oferta que apenas puede reaccionar."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Precio (S/ por kg)</th><th>Kilos vendidos por semana</th></tr>\n'
              '        <tr><td>2.00</td><td>600</td></tr>'
              '<tr><td>2.50</td><td>550</td></tr>'
              '<tr><td>3.00</td><td>500</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las ventas del puesto de limones del mercado central y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) Cuando el precio sube de S/2.00 a S/3.00, ¿cuánto caen las ventas: mucho o poco? (0.5) (b) ¿Cómo se llama esa demanda y por qué? (0.5) (c) ¿Qué determinante de la elasticidad explica el caso? (1)</p>\n')
    h += AP(17, "El quiosco vende un refresco a S/2.50 y vende 100 vasos por semana; si rebaja a S/2.00, vende 180. (a) Calcula el coeficiente y clasifica la demanda. (1) (b) Calcula el ingreso total en cada precio. (1) (c) ¿Qué decisión de precio recomienda la elasticidad? (1)", "3")
    h += AP(18, "La farmacia sube el precio de un medicamento de uso diario de S/8 a S/10 (+25 %) y las cajas vendidas caen de 200 a 190 (−5 %). (a) Clasifica la demanda. (1) (b) ¿Qué pasó con el ingreso total? (1) (c) ¿Qué determinante de la elasticidad lo explica? (1)", "3")
    h += AP(19, "¿Por qué los productos con sustitutos cercanos suelen tener demanda elástica?", "1")
    h += AP(20, "¿Qué producto de tu casa tiene una demanda inelástica y por qué?", "1")
    return h


SOL_A = [
    ("B", "La elasticidad compara el % de cambio de la cantidad con el % de cambio del precio."),
    ("D", "Coeficiente = 20 ÷ 10 = 2: la cantidad reacciona el doble; demanda elástica."),
    ("A", "Más reacción de la cantidad = curva más plana."),
    ("C", "Las necesidades tienen pocos sustitutos: demanda inelástica."),
    ("B", "A corto plazo la capacidad de producción está fija: el camión ya llegó."),
    ("D", "Ingreso total = P × Q."),
    ("A", "Con demanda inelástica la cantidad cae poco, así que P × Q sube."),
    ("C", "Poder cambiar de producto amplifica la reacción: demanda elástica."),
    ("V", "Mayor que 1: la cantidad reacciona más que el precio."),
    ("F", "Es al revés. Corrección: con demanda elástica, subir el precio reduce el ingreso total; rebajar lo aumenta."),
    ("V", "El tiempo permite cambiar hábitos (demanda) y ampliar producción (oferta)."),
    ("F", "Es inelástica. Corrección: la sed no negocia y hay pocos sustitutos a mediodía en la playa."),
    ("inelástica", "Coeficiente menor que 1: poca reacción."),
    ("total", "Ingreso total = precio × cantidad."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Demanda elástica (A), demanda inelástica (B), ingreso total (C), sustitutos cercanos (D), corto plazo (E). Cada letra se usa una sola vez."),
    ("(a) bajan poco (600 → 550 → 500); (b) inelástica: el coeficiente es menor que 1; (c) es el ingrediente del ceviche: una necesidad con pocos sustitutos",
     "(a) Un alza de 50 % solo reduce las ventas en unos 17 %. (b) La cantidad apenas reacciona. (c) La necesidad y los pocos sustitutos explican la demanda inelástica."),
    ("Respuesta esperada",
     "(a) 80 ÷ 20 = 4: demanda elástica. (b) IT con S/2.50: 2.50 × 100 = S/250; IT con S/2.00: 2.00 × 180 = S/360. (c) Rebajar con promociones: la demanda elástica premia el precio menor con más compradores."),
    ("Respuesta esperada",
     "(a) 5 ÷ 25 = 0.2: demanda inelástica. (b) IT antes: 8 × 200 = S/1,600; después: 10 × 190 = S/1,900: sube S/300. (c) Es una necesidad de uso diario con pocos sustitutos: la cantidad apenas cae."),
    ("Respuesta esperada",
     "Porque el comprador que encuentra reemplazos cerca responde de inmediato al alza: cambia de marca, de bebida o de puesto. Cuanto más fácil es el reemplazo, mayor es el % de cambio de la cantidad y más elástica la demanda."),
    ("Respuesta esperada",
     "Por ejemplo, el gas para cocinar, el pan del desayuno o un medicamento: son necesidades con pocos sustitutos, así que aunque suban de precio, la familia sigue comprándolos casi en la misma cantidad."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 09 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El coeficiente de elasticidad se calcula:", ["sumando los dos porcentajes.",
                                                             "multiplicando los dos porcentajes.",
                                                             "dividiendo el % de cambio de la cantidad entre el % de cambio del precio.",
                                                             "restando el precio del ingreso."], "0.5")
    h += OM(2, "Un coeficiente de 0.5 indica una demanda:", ["inelástica.",
                                                             "elástica.",
                                                             "de elasticidad unitaria.",
                                                             "nula."], "0.5")
    h += OM(3, "La demanda de un producto de lujo suele ser:", ["inelástica.",
                                                                "nula.",
                                                                "de elasticidad unitaria.",
                                                                "elástica: el comprador puede prescindir de él."], "0.5")
    h += OM(4, "En el largo plazo, la oferta es:", ["más inelástica.",
                                                    "más elástica: hay tiempo para ampliar la producción.",
                                                    "imposible de cambiar.",
                                                    "siempre unitaria."], "0.5")
    h += OM(5, "Con demanda elástica, rebajar el precio:", ["reduce siempre el ingreso total.",
                                                            "no cambia nada.",
                                                            "aumenta el ingreso total si llegan muchos compradores nuevos.",
                                                            "elimina la demanda."], "0.5")
    h += OM(6, "Un producto que ocupa una parte pequeña del presupuesto suele tener demanda:", ["más inelástica.",
                                                                                                "más elástica.",
                                                                                                "de elasticidad unitaria.",
                                                                                                "nula."], "0.5")
    h += OM(7, "Si sube el precio internacional del mango, la oferta peruana responde:", ["de inmediato, con más cajas la misma semana.",
                                                                                          "sin posibilidad alguna de cambio.",
                                                                                          "rebajando los precios locales.",
                                                                                          "solo en las próximas temporadas: la oferta de la cosecha actual es inelástica."], "0.5")
    h += OM(8, "Los impuestos recaudan con más facilidad sobre productos con demanda:", ["elástica.",
                                                                                         "inelástica: el consumo casi no cae.",
                                                                                         "nula.",
                                                                                         "unitaria forzosa."], "0.5")
    h += VF(9, "Una curva de demanda empinada representa una demanda elástica.")
    h += VF(10, "El tiempo amplía la elasticidad de la demanda.")
    h += VF(11, "Con demanda inelástica, rebajar el precio aumenta el ingreso total.")
    h += VF(12, "La oferta de una cosecha ya cosechada es inelástica.")
    h += AP(13, "Completa: Cuando el comprador puede elegir otra marca, la demanda es más " + LINEA() + ".", "1")
    h += AP(14, "Completa: El coeficiente se calcula dividiendo el % de cambio de la cantidad entre el % de cambio del " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Coeficiente menor que 1 ( )", "A. Demanda elástica."),
        ("Curva plana ( )", "B. Demanda inelástica."),
        ("P × Q ( )", "C. Ingreso total."),
        ("Sustitutos abundantes ( )", "D. Hacen la demanda más elástica."),
        ("El camión ya llegó ( )", "E. Oferta del corto plazo."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Precio (S/ por galón)</th><th>Galones vendidos</th></tr>\n'
              '        <tr><td>1</td><td>16.00</td><td>1200</td></tr>'
              '<tr><td>2</td><td>17.60</td><td>1140</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las ventas de una estación de gasolina de Piura y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) El precio subió 10 %: ¿cuánto bajaron las ventas en porcentaje? (0.5) (b) ¿Cómo es esa demanda y por qué? (0.5) (c) Calcula el ingreso total de cada semana e indica qué decisión sugiere. (1)</p>\n')
    h += AP(17, "El quiosco de helados de Máncora vende 300 vasos a S/3.00; cuando rebaja a S/2.70 (−10 %), vende 360 (+20 %). (a) Calcula el coeficiente y clasifica la demanda. (1) (b) Calcula el ingreso total en cada precio. (1) (c) ¿Qué estrategia recomienda? (1)", "3")
    h += AP(18, "El celular de última generación se rebaja y las ventas se duplican; el gas doméstico sube de precio y casi ninguna familia cambia su consumo. (a) Clasifica la demanda de cada producto. (1) (b) ¿Qué determinante explica cada caso? (1) (c) ¿Qué decisión tomaría el vendedor en cada mercado? (1)", "3")
    h += AP(19, "¿Por qué la oferta agrícola del largo plazo es más elástica que la de esta cosecha?", "1")
    h += AP(20, "¿Cómo usaría el cálculo del ingreso total el puesto de frutas del mercado?", "1")
    return h


SOL_B = [
    ("C", "Coeficiente = % de cambio de la cantidad ÷ % de cambio del precio."),
    ("A", "Menor que 1: la cantidad apenas reacciona; demanda inelástica."),
    ("D", "El lujo se puede prescindir: al subir el precio, muchos compradores se retiran."),
    ("B", "Con tiempo se siembra, se amplía y se contrata: la oferta reacciona más."),
    ("C", "La rebaja atrae tantos compradores que P × Q crece: elasticidad trabajando a favor."),
    ("A", "Un gasto pequeño casi no se nota aunque suba: demanda más inelástica."),
    ("D", "La plantación ya está: la respuesta requiere temporadas (largo plazo)."),
    ("B", "El consumo de un bien inelástico casi no cae, así que la recaudación es estable."),
    ("F", "Es al revés. Corrección: la curva empinada es inelástica; la plana, elástica."),
    ("V", "Con el tiempo aparecen sustitutos y cambian los hábitos."),
    ("F", "Es al revés. Corrección: con demanda inelástica, subir el precio aumenta el ingreso total; rebajar lo reduce."),
    ("V", "El camión ya llegó: no hay más cajas aunque el precio suba."),
    ("elástica", "Más opciones del comprador = más reacción de la cantidad."),
    ("precio", "Denominador del coeficiente de elasticidad-precio."),
    ("1-B; 2-A; 3-C; 4-D; 5-E", "Coeficiente menor que 1 (B), curva plana (A), P × Q (C), sustitutos abundantes (D), el camión ya llegó (E). Cada letra se usa una sola vez."),
    ("(a) −5 % (de 1200 a 1140); (b) inelástica: coeficiente 0.5; (c) IT: 16.00 × 1200 = S/19,200 y 17.60 × 1140 = S/20,064: el alza suma ingreso",
     "(a) Baja 60 galones sobre 1200. (b) La demanda de gasolina a corto plazo apenas reacciona. (c) Con demanda inelástica, el alza moderada aumenta el ingreso total."),
    ("Respuesta esperada",
     "(a) 20 ÷ 10 = 2: demanda elástica. (b) IT con S/3.00: 3.00 × 300 = S/900; IT con S/2.70: 2.70 × 360 = S/972. (c) Promocionar y rebajar: la demanda elástica premia el precio menor."),
    ("Respuesta esperada",
     "(a) El celular tiene demanda elástica; el gas, inelástica. (b) El celular es prescindible y tiene sustitutos (marcas, modelos); el gas es una necesidad de la cocina con pocos reemplazos. (c) En celulares, promociones y rebajas para ganar volumen; en gas, cuidar el margen porque el consumo no se mueve."),
    ("Respuesta esperada",
     "Porque el largo plazo permite ampliar plantaciones, locales e inventarios, contratar y comprar insumos. La capacidad de producción casi fija del corto plazo se vuelve flexible: la misma alza de precio produce una reacción de cantidad mucho mayor."),
    ("Respuesta esperada",
     "Puede calcular P × Q con precio alto y con rebaja, y comparar: si la demanda de su fruta es elástica, la rebaja suma compradores e ingreso; si es inelástica, conviene sostener el precio. Cada decisión queda medida, no adivinada."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 09 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La demanda de elasticidad unitaria tiene un coeficiente:", ["mayor que 1.",
                                                                            "menor que 1.",
                                                                            "igual a cero.",
                                                                            "igual a 1."], "0.5")
    h += OM(2, "Si el precio sube 10 % y la cantidad demandada baja 10 %, la demanda es:", ["elástica.",
                                                                                           "de elasticidad unitaria.",
                                                                                           "inelástica.",
                                                                                           "nula."], "0.5")
    h += OM(3, "La demanda de agua embotellada en una playa a mediodía es:", ["muy elástica.",
                                                                              "de elasticidad unitaria.",
                                                                              "inelástica: la sed no negocia.",
                                                                              "imposible de clasificar."], "0.5")
    h += OM(4, "La oferta del largo plazo es:", ["más elástica que la del corto plazo.",
                                                 "más inelástica que la del corto plazo.",
                                                 "cero.",
                                                 "siempre unitaria."], "0.5")
    h += OM(5, "Con demanda inelástica, subir el precio:", ["reduce el ingreso total de golpe.",
                                                            "no afecta en nada al mercado.",
                                                            "elimina la demanda.",
                                                            "aumenta el ingreso total: la cantidad cae poco."], "0.5")
    h += OM(6, "Las promociones y los descuentos se usan sobre todo en productos con demanda:", ["inelástica.",
                                                                                                "elástica.",
                                                                                                "nula.",
                                                                                                "de elasticidad unitaria."], "0.5")
    h += OM(7, "La elasticidad-precio de la demanda mide la reacción de la cantidad ante el cambio de:", ["el ingreso de la empresa.",
                                                                                                          "el número de vendedores.",
                                                                                                          "el precio del propio bien.",
                                                                                                          "la temperatura del local."], "0.5")
    h += OM(8, "Un medicamento de uso diario suele tener demanda:", ["inelástica.",
                                                                     "elástica.",
                                                                     "de elasticidad unitaria.",
                                                                     "nula."], "0.5")
    h += VF(9, "El coeficiente de elasticidad se calcula con cambios porcentuales.")
    h += VF(10, "Los sustitutos cercanos hacen la demanda más elástica.")
    h += VF(11, "Con demanda elástica, subir el precio aumenta el ingreso total.")
    h += VF(12, "La elasticidad de la oferta no depende del tiempo.")
    h += AP(13, "Completa: El ingreso total se calcula multiplicando el precio por la cantidad " + LINEA() + ".", "1")
    h += AP(14, "Completa: La plantación que responde al precio internacional solo en las próximas temporadas muestra la elasticidad de la oferta a " + LINEA() + " plazo.", "1")
    rel = rel_tabla([
        ("Demanda elástica ( )", "A. Coeficiente igual a 1."),
        ("Demanda inelástica ( )", "B. Coeficiente mayor que 1."),
        ("Elasticidad unitaria ( )", "C. Coeficiente menor que 1."),
        ("Ingreso total ( )", "D. Precio × cantidad vendida."),
        ("Largo plazo ( )", "E. Oferta más elástica."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Precio (S/ por botella)</th><th>Botellas vendidas por día</th></tr>\n'
              '        <tr><td>1.00</td><td>200</td></tr>'
              '<tr><td>1.50</td><td>190</td></tr>'
              '<tr><td>2.00</td><td>180</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la venta de agua embotellada en la playa y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) El precio se duplica de S/1.00 a S/2.00: ¿cuánto caen las ventas? (0.5) (b) Clasifica la demanda y explica. (0.5) (c) Calcula el ingreso total en S/1.00 y en S/2.00. (1)</p>\n')
    h += AP(17, "El puesto de gorros de la sierra vende 80 gorros a S/15; al rebajar a S/12 (−20 %), vende 110 (+37.5 %). (a) Calcula el coeficiente y clasifica la demanda. (1) (b) Calcula el ingreso total en cada precio. (1) (c) ¿Qué decisión de precio recomienda la elasticidad? (1)", "3")
    h += AP(18, "La cooperativa de mango de Piura observa que el precio internacional subió con fuerza este año. (a) ¿Por qué no puede responder con más cajas esta misma cosecha? (1) (b) ¿Qué hará con el precio alto en el largo plazo? (1) (c) ¿Cómo se llama la elasticidad de la oferta en cada plazo? (1)", "3")
    h += AP(19, "¿Por qué los impuestos se colocan con más facilidad sobre productos de demanda inelástica?", "1")
    h += AP(20, "¿Qué pasaría con la demanda de una marca de gaseosa si aparece un sustituto más barato con el mismo sabor?", "1")
    return h


SOL_C = [
    ("D", "Elasticidad unitaria: precio y cantidad varían en la misma proporción."),
    ("B", "Igual reacción de ambas variables: coeficiente 1."),
    ("C", "La sed no negocia y hay pocos sustitutos a mediodía: demanda inelástica."),
    ("A", "Con tiempo se amplía la producción: oferta más elástica."),
    ("D", "La cantidad apenas cae, así que P × Q sube."),
    ("B", "La rebaja bien hecha suma muchos compradores: es la estrategia del bien elástico."),
    ("C", "La elasticidad-precio mide la reacción ante cambios del precio del propio bien."),
    ("A", "Necesidad de uso diario con pocos sustitutos: demanda inelástica."),
    ("V", "El coeficiente compara % de cambio de cantidad y % de cambio de precio."),
    ("V", "Poder elegir otro producto amplifica la reacción del comprador."),
    ("F", "Es al revés. Corrección: con demanda elástica, subir el precio reduce el ingreso total; rebajar lo aumenta."),
    ("F", "El tiempo es central. Corrección: la oferta es inelástica a corto plazo y más elástica a largo plazo."),
    ("vendida", "Ingreso total = precio × cantidad vendida."),
    ("largo", "Oferta elástica del largo plazo."),
    ("1-B; 2-C; 3-A; 4-D; 5-E", "Demanda elástica (B), demanda inelástica (C), elasticidad unitaria (A), ingreso total (D), largo plazo (E). Cada letra se usa una sola vez."),
    ("(a) caen poco: de 200 a 180 botellas (−10 %); (b) inelástica: el precio sube 100 % y la cantidad baja solo 10 %; (c) IT: 1.00 × 200 = S/200 y 2.00 × 180 = S/360",
     "(a) Solo 20 botellas menos. (b) La sed y los pocos sustitutos explican la poca reacción. (c) El alza duplica el ingreso total del puesto."),
    ("Respuesta esperada",
     "(a) 37.5 ÷ 20 = 1.875, aproximadamente 1.9: demanda elástica. (b) IT con S/15: 15 × 80 = S/1,200; IT con S/12: 12 × 110 = S/1,320. (c) Rebajar: la demanda elástica premia el precio menor con más compradores y más ingreso."),
    ("Respuesta esperada",
     "(a) Porque la plantación y la cosecha de este año ya están: la capacidad de producción no cambia de una semana a otra. (b) Ampliará plantaciones, mejorará riego o contratará jornales para las próximas temporadas. (c) Corto plazo: oferta inelástica; largo plazo: oferta más elástica."),
    ("Respuesta esperada",
     "Porque el consumo de un bien inelástico casi no cae aunque se grabe: la recaudación es estable y la producción no se desploma. Sobre bienes elásticos, el impuesto hunde las ventas y recauda poco."),
    ("Respuesta esperada",
     "Muchos compradores cambiarían a la nueva marca: la cantidad demandada de la gaseosa original caería con fuerza. Con más sustitutos, la demanda de cada marca se vuelve más elástica; por eso las marcas compiten con precio, sabor y promociones."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 09 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: elasticidad de oferta y demanda.</strong> Del coeficiente a la clasificación, los determinantes y la regla del ingreso total, con los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m09c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="300" y="14" width="180" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">ELASTICIDAD</text>
        <line x1="390" y1="56" x2="390" y2="76" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m09c)"/>
        <rect x="170" y="78" width="440" height="62" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">COEFICIENTE = % Δ CANTIDAD ÷ % Δ PRECIO</text>
        <text x="390" y="120" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">elástica &gt; 1 · unitaria = 1 · inelástica &lt; 1</text>
        <line x1="390" y1="140" x2="210" y2="168" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m09c)"/>
        <line x1="390" y1="140" x2="570" y2="168" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m09c)"/>
        <rect x="40" y="170" width="340" height="120" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="210" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">DETERMINANTES (DEMANDA)</text>
        <text x="210" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">sustitutos cercanos → elástica</text>
        <text x="210" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">necesidad y gasto pequeño → inelástica</text>
        <text x="210" y="250" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">el tiempo amplía la reacción</text>
        <text x="210" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">curva plana vs curva empinada</text>
        <rect x="400" y="170" width="340" height="120" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="570" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">OFERTA E INGRESO TOTAL</text>
        <text x="570" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">corto plazo: inelástica (el camión ya llegó)</text>
        <text x="570" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">largo plazo: elástica (se amplía la producción)</text>
        <text x="570" y="250" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">IT = P × Q</text>
        <text x="570" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">inelástica: alzar suma · elástica: rebajar suma</text>
        <line x1="210" y1="290" x2="330" y2="322" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m09c)"/>
        <line x1="570" y1="290" x2="450" y2="322" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m09c)"/>
        <rect x="210" y="324" width="360" height="52" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="344" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="362" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">limón tras las lluvias · agua de playa · helados de Máncora · mango</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Curvas elástica e inelástica, dibujadas paso a paso.</strong> Cómo dibujarlas en la pizarra: (1) ejes; (2) curva empinada del medicamento (poca reacción); (3) curva plana del refresco (mucha reacción); (4) comparar los saltos de cantidad ante el mismo alza. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Curvas elástica e inelástica para la pizarra">
        <defs>
          <marker id="m09d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="280" x2="640" y2="280" stroke="#20242c" stroke-width="1.6" marker-end="url(#m09d)"/>
        <line x1="70" y1="280" x2="70" y2="55" stroke="#20242c" stroke-width="1.6" marker-end="url(#m09d)"/>
        <text x="86" y="66" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: ejes (precio, cantidad)</text>
        <circle cx="160" cy="90" r="5" fill="#7a1e1e"/>
        <circle cx="220" cy="130" r="5" fill="#7a1e1e"/>
        <line x1="160" y1="90" x2="220" y2="130" stroke="#7a1e1e" stroke-width="2.2"/>
        <text x="232" y="122" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">paso 2: empinada (medicamento)</text>
        <circle cx="340" cy="100" r="5" fill="#3c6e3c"/>
        <circle cx="560" cy="210" r="5" fill="#3c6e3c"/>
        <line x1="340" y1="100" x2="560" y2="210" stroke="#3c6e3c" stroke-width="2.2"/>
        <text x="572" y="220" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">paso 3: plana (refresco)</text>
        <text x="390" y="255" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 4: mismo alza de precio, salto de cantidad distinto</text>
        <text x="80" y="302" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Leer en voz alta: «al medicamento, casi nadie lo deja; al refresco, media clase cambia de marca».</text>
        <text x="80" y="320" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué producto puede subir de precio sin que la gente deje de comprarlo?"<br>'
         '☐ Conectar: el tema 08 mostró el equilibrio; hoy se estudia cuánto reacciona la cantidad.<br>'
         '☐ Anunciar el tema: elasticidad, determinantes e ingreso total.'),
        ("Bloque 1<br>(12 min)",
         '☐ Elasticidad como sensibilidad: comparar porcentajes, no precios.<br>'
         '☐ Coeficiente = % Δ cantidad ÷ % Δ precio, con el ejemplo del quiosco (Tabla 3 de este documento).<br>'
         '☐ Verificar: cada estudiante calcula el coeficiente de un caso dictado.'),
        ("Bloque 2<br>(13 min)",
         '☐ Clasificación: elástica (> 1), unitaria (= 1), inelástica (< 1).<br>'
         '☐ Dibujar la curva plana y la empinada (Figura 2 de este documento).<br>'
         '☐ Primer check: ¿qué forma tiene la demanda del pan del desayuno?'),
        ("Bloque 3<br>(12 min)",
         '☐ Determinantes: sustitutos, necesidad o lujo, proporción del gasto, tiempo.<br>'
         '☐ Clasificación guiada: cinco casos dictados (gas, celular, sal, jugos, gasolina a años).<br>'
         '☐ Verificar: cada estudiante nombra el determinante de un caso propio.'),
        ("Bloque 4<br>(9 min)",
         '☐ Elasticidad de la oferta: corto plazo inelástico, largo plazo elástico.<br>'
         '☐ Regla del ingreso total: IT = P × Q; inelástica: alzar suma; elástica: rebajar suma.<br>'
         '☐ Piura: limón tras las lluvias, agua de playa, helados de Máncora, mango.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.6) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. El coeficiente de elasticidad (versión corta)",
         ["Coeficiente", "Nombre", "Forma de la curva"],
         [26, 38, 36],
         [
             ("Mayor que 1", "Demanda elástica", "Plana: mucha reacción"),
             ("Igual a 1", "Elasticidad unitaria", "Referencia: igual proporción"),
             ("Menor que 1", "Demanda inelástica", "Empinada: poca reacción"),
         ]),
        ("Tabla 3. Refresco de quiosco (versión corta)",
         ["Precio (S/ por vaso)", "Vasos por semana", "Ingreso total (S/)"],
         [34, 33, 33],
         [
             ("2.50", "100", "250"),
             ("2.00", "180", "360"),
             ("1.50", "300", "450"),
         ]),
        ("Tabla 4. Determinantes de la elasticidad (versión corta)",
         ["Determinante", "Si predomina", "Efecto"],
         [28, 38, 34],
         [
             ("Sustitutos", "Muchos reemplazos cerca", "Demanda más elástica"),
             ("Necesidad", "El bien es esencial", "Demanda más inelástica"),
             ("Proporción del gasto", "Gasto pequeño en el bolsillo", "Demanda más inelástica"),
             ("Tiempo", "Pasan los meses y los años", "Demanda más elástica"),
         ]),
        ("Tabla 5. Regla del ingreso total (versión corta)",
         ["Demanda", "Si el precio sube", "Estrategia del vendedor"],
         [26, 36, 38],
         [
             ("Elástica", "El ingreso total baja", "Rebajar con promociones"),
             ("Inelástica", "El ingreso total sube", "Sostener o cuidar el alza"),
             ("Recuerda", "IT = P × Q", "Medir antes de decidir"),
         ]),
    ]
    errores = [
        "Confundir elástico con inelástico. Corrección: elástico es coeficiente mayor que 1 (mucha reacción); inelástico, menor que 1.",
        "Calcular el coeficiente con soles en vez de porcentajes. Corrección: se comparan % de cambio de cantidad y % de cambio de precio.",
        "Creer que rebajar siempre suma ingreso. Corrección: solo suma si la demanda es elástica; con demanda inelástica reduce el ingreso total.",
        "Olvidar el tiempo como determinante. Corrección: la demanda y la oferta se vuelven más elásticas con el tiempo.",
        "Decir que la oferta reacciona de inmediato. Corrección: a corto plazo la capacidad de producción está fija; reacciona en el largo plazo.",
    ]
    preguntas = [
        "¿Qué producto de tu barrio puede subir de precio sin perder compradores?",
        "¿Por qué las gaseosas compiten con promociones y el gas doméstico no?",
        "¿Qué tardará más en reaccionar: la oferta de limones de esta semana o la de plantaciones de mango?",
        "¿Cómo te ayuda el ingreso total a decidir el precio de un puesto escolar?",
    ]
    cotejo = [
        "Calcular un coeficiente de elasticidad con porcentajes.",
        "Clasificar una demanda como elástica, unitaria o inelástica.",
        "Nombrar los determinantes de la elasticidad con casos del barrio.",
        "Explicar por qué la oferta es inelástica a corto plazo.",
        "Aplicar la regla del ingreso total para decidir un precio.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: partir del ejemplo del quiosco y pedir a la sección que calcule el coeficiente antes de mostrar la clasificación; completar la tabla de determinantes con casos propuestos por los estudiantes. Encerrar «inelástica: alzar suma; elástica: rebajar suma» en un recuadro doble: es la regla que más se olvida.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que dibuje primero la curva del medicamento y la del refresco antes de explicar las formas. Cerrar preguntando qué producto del barrio dibujarían plano y cuál empinado, y por qué.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
