#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 06 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do06 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (lectura de la curva de demanda)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (ley de la demanda)", "1"),
    ("Razonamiento (determinantes)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 06 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La demanda es:", ["el dinero que la empresa gasta en insumos.",
                                  "la cantidad que los consumidores están dispuestos y en capacidad de comprar a los distintos precios.",
                                  "la mercadería almacenada en el local.",
                                  "el precio que fija el vendedor cada día."], "0.5")
    h += OM(2, "Según la ley de la demanda, si el precio de un bien sube y lo demás se mantiene:", ["la cantidad demandada aumenta.",
                                                                                                   "la demanda desaparece.",
                                                                                                   "el ingreso de la familia sube.",
                                                                                                   "la cantidad demandada disminuye."], "0.5")
    h += OM(3, "Un bien sustituto del té es:", ["el café.", "la azucarera.", "la tetera.", "la sal."], "0.5")
    h += OM(4, "Un bien complementario de la cocina a gas es:", ["el balón de gas para el fútbol.",
                                                                 "el gas doméstico.",
                                                                 "el abrigo de invierno.",
                                                                 "la lavadora."], "0.5")
    h += OM(5, "La curva de demanda se dibuja con pendiente:", ["positiva.", "negativa.", "horizontal.", "vertical."], "0.5")
    h += OM(6, "Si la moda impulsa un producto, su demanda:", ["desaparece del mercado.",
                                                               "baja porque el precio sube.",
                                                               "aumenta por gustos y preferencias.",
                                                               "se queda exactamente igual."], "0.5")
    h += OM(7, "Comprar más hoy porque se espera que el precio suba muestra el efecto de:", ["las expectativas.",
                                                                                             "los costos fijos.",
                                                                                             "la oferta regulada.",
                                                                                             "el impuesto municipal."], "0.5")
    h += OM(8, "La demanda de mercado es:", ["la demanda de un solo consumidor.",
                                             "el precio promedio del mercado.",
                                             "la oferta sumada a la demanda.",
                                             "la suma de las demandas individuales."], "0.5")
    h += VF(9, "Para que exista demanda real se necesita desear el bien y poder pagarlo.")
    h += VF(10, "Si el precio de un bien sube, su curva de demanda se desplaza a la derecha.")
    h += VF(11, "La margarina es un bien sustituto de la mantequilla.")
    h += VF(12, "La demanda individual no depende del ingreso del consumidor.")
    h += AP(13, "Completa: La relación inversa entre el precio y la cantidad demandada se llama ley de la " + LINEA() + ".", "1")
    h += AP(14, "Completa: El bien que se consume junto con otro se llama bien " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Ley de la demanda ( )", "A. Su demanda sube con el ingreso."),
        ("Bien sustituto ( )", "B. Relación inversa precio-cantidad."),
        ("Bien complementario ( )", "C. Anticipación del precio futuro."),
        ("Bien normal ( )", "D. Se usa en lugar de otro bien."),
        ("Expectativas ( )", "E. Se consume junto con otro bien."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Temporada</th><th>Precio (S/)</th><th>Vasos vendidos por semana</th></tr>\n'
              '        <tr><td>Verano</td><td>3.00</td><td>300</td></tr>'
              '<tr><td>Invierno</td><td>3.00</td><td>120</td></tr>'
              '<tr><td>Verano</td><td>4.00</td><td>180</td></tr>'
              '<tr><td>Invierno</td><td>4.00</td><td>60</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las ventas del quiosco de helados de Máncora y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué temporada vende más con el precio de S/3.00? (0.5) (b) ¿Qué muestra el paso de 300 a 180 vasos dentro del verano? (0.5) (c) ¿Qué determinante explica la diferencia entre temporadas? (1)</p>\n')
    h += AP(17, "Con la escala del limón de la separata (S/3.00→2 kg; S/2.50→4 kg; S/2.00→6 kg; S/1.50→8 kg; S/1.00→10 kg): (a) lee la cantidad demandada a S/2.00. (1) (b) Explica qué ley se confirma al comparar S/2.00 y S/1.50. (1) (c) ¿El paso de S/2.00 a S/1.50 es movimiento o desplazamiento? (1)", "3")
    h += AP(18, "La juguería de la avenida sube el precio de su jugo estrella de S/4 a S/5 porque el mango subió de precio. (a) ¿Qué muestra la ley de la demanda para sus ventas? (1) (b) ¿Ese cambio es movimiento o desplazamiento? (1) (c) Si además una moda de jugos naturales aumenta la preferencia por su producto, ¿qué pasa con su curva de demanda? (1)", "3")
    h += AP(19, "¿Por qué la demanda exige capacidad de pago y no solo deseo?", "1")
    h += AP(20, "¿Qué información de la vida diaria te permite predecir que la demanda de helados sube en diciembre?", "1")
    return h


SOL_A = [
    ("B", "La demanda exige deseo y capacidad de pago a los distintos precios; las demás describen costos, existencias o precio."),
    ("D", "Ley de la demanda: relación inversa entre precio y cantidad demandada."),
    ("A", "El café cumple la misma función que el té: bien sustituto."),
    ("C", "El gas doméstico se consume junto con la cocina a gas: bien complementario."),
    ("B", "La curva de demanda baja de izquierda a derecha: pendiente negativa."),
    ("C", "La moda actúa sobre los gustos y preferencias y desplaza la demanda."),
    ("A", "Las expectativas de precios mayores mueven la compra hacia el presente."),
    ("D", "Demanda de mercado: suma de las demandas individuales."),
    ("V", "Las dos condiciones de la demanda real del tema."),
    ("F", "El precio mueve a lo largo de la curva. Corrección: no desplaza la curva; los determinantes sí."),
    ("V", "Margarina y mantequilla se usan en lugar de una de la otra: sustitutos."),
    ("F", "El ingreso es un determinante central. Corrección: la demanda individual depende del ingreso y de los demás determinantes."),
    ("demanda", "Ley de la demanda: relación inversa."),
    ("complementario", "Bien complementario: se consume junto con otro."),
    ("1-B; 2-D; 3-E; 4-A; 5-C", "Ley de la demanda (B), bien sustituto (D), bien complementario (E), bien normal (A), expectativas (C). Cada letra se usa una sola vez."),
    ("(a) el verano, con 300 vasos; (b) la ley de la demanda: a precio mayor, menor cantidad demandada; (c) la estación y el número de visitantes: desplazamiento de la curva",
     "(a) Primera fila con 300. (b) Movimiento a lo largo de la curva del verano. (c) Con el mismo precio, la demanda completa es mayor en verano."),
    ("Respuesta esperada",
     "(a) 6 kg a S/2.00. (b) Al bajar el precio de S/2.00 a S/1.50, la cantidad demandada sube de 6 a 8 kg: ley de la demanda. (c) Movimiento a lo largo de la curva: cambió el precio del propio bien."),
    ("Respuesta esperada",
     "(a) A precio mayor, la cantidad demandada disminuye: se venderán menos jugos. (b) Movimiento a lo largo de la curva: cambió el precio del propio bien. (c) La curva de demanda se desplaza a la derecha: con los nuevos gustos, se vendería más a cualquier precio, compensando en parte el alza."),
    ("Respuesta esperada",
     "El deseo sin dinero no llega al mercado: solo demandan en sentido económico quienes además pueden pagar. Así, la demanda refleja decisiones reales de compra y no simples deseos; por eso los estudios de demanda consideran ingresos y precios."),
    ("Respuesta esperada",
     "En diciembre llegan el verano, las vacaciones escolares y las visitas a la playa: más calor y más consumidores con ganas de helado. Estación (gustos), número de compradores y horario turístico indican una demanda mayor."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 06 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "La cantidad demandada se refiere a:", ["la producción total del mercado.",
                                                       "el ingreso disponible del consumidor.",
                                                       "la cantidad que se compraría a un precio determinado.",
                                                       "el precio promedio de la semana."], "0.5")
    h += OM(2, "Si el precio de un bien baja y lo demás no cambia:", ["la cantidad demandada aumenta.",
                                                                     "la demanda desaparece.",
                                                                     "los gustos cambian de golpe.",
                                                                     "la curva se vuelve positiva."], "0.5")
    h += OM(3, "La demanda de fruta sube cuando sube el ingreso de la familia. La fruta es:", ["un bien inferior.",
                                                                                              "un bien normal.",
                                                                                              "un bien regulado.",
                                                                                              "un bien complementario del ingreso."], "0.5")
    h += OM(4, "Dos bienes que se consumen juntos son:", ["sustitutos.",
                                                          "inferiores.",
                                                          "idénticos.",
                                                          "complementarios."], "0.5")
    h += OM(5, "La expresión «ceteris paribus» significa:", ["«el precio manda siempre».",
                                                             "«todo lo demás se mantiene constante».",
                                                             "«la demanda manda sobre la oferta».",
                                                             "«el ingreso se duplica»."], "0.5")
    h += OM(6, "Un aumento del número de consumidores del mercado:", ["desplaza la demanda a la izquierda.",
                                                                     "no afecta la demanda.",
                                                                     "desplaza la demanda a la derecha.",
                                                                     "cambia la pendiente a positiva."], "0.5")
    h += OM(7, "La publicidad actúa principalmente sobre:", ["los gustos y preferencias.",
                                                             "los costos fijos del vendedor.",
                                                             "las tarifas reguladas.",
                                                             "la emisión de moneda."], "0.5")
    h += OM(8, "Si sube el precio del café, la demanda del té:", ["disminuye: son complementarios.",
                                                                  "no se altera jamás.",
                                                                  "desaparece del mercado.",
                                                                  "aumenta: son sustitutos."], "0.5")
    h += VF(9, "La curva de demanda tiene pendiente negativa.")
    h += VF(10, "Un bien inferior es el que se compra más cuando sube el ingreso.")
    h += VF(11, "Un cambio del precio del bien genera un movimiento a lo largo de la curva.")
    h += VF(12, "La demanda de mercado se estudia consumidor por consumidor, sin sumar.")
    h += AP(13, "Completa: La cantidad que se compraría a un precio determinado es la cantidad " + LINEA() + ".", "1")
    h += AP(14, "Completa: La suma de las demandas individuales se llama demanda de " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Cantidad demandada ( )", "A. Su demanda baja cuando sube el ingreso."),
        ("Bien sustituto ( )", "B. Suma de las demandas individuales."),
        ("Bien inferior ( )", "C. Cantidad a un precio dado."),
        ("Demanda de mercado ( )", "D. Determinante de la demanda."),
        ("Gustos y preferencias ( )", "E. Se usa en lugar de otro bien."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Época</th><th>Precio (S/)</th><th>Gorros vendidos por semana</th></tr>\n'
              '        <tr><td>Fiestas patronales</td><td>15.00</td><td>80</td></tr>'
              '<tr><td>Fiestas patronales</td><td>20.00</td><td>60</td></tr>'
              '<tr><td>Temporada normal</td><td>15.00</td><td>25</td></tr>'
              '<tr><td>Temporada normal</td><td>20.00</td><td>15</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la demanda de gorros en la sierra piurana y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) Con el mismo precio de S/15, ¿qué época vende más? (0.5) (b) ¿Qué muestra el paso de 80 a 60 dentro de las fiestas? (0.5) (c) ¿Qué determinante explica la diferencia entre épocas? (1)</p>\n')
    h += AP(17, "El café y el té se venden en el mismo puesto. Si sube el precio del café: (a) ¿qué pasa con la cantidad demandada de café? (1) (b) ¿qué pasa con la demanda del té? (1) (c) ¿Qué tipo de relación tienen estos dos bienes? (1)", "3")
    h += AP(18, "El quiosco de helados de Máncora sabe que en vacaciones escolares llega mucha más gente a la playa. (a) ¿Qué determinante de la demanda actúa? (1) (b) ¿Cómo se representa ese cambio en el gráfico? (1) (c) Si además el precio del helado sube, ¿qué pasa en la nueva curva? (1)", "3")
    h += AP(19, "¿Por qué un mismo producto puede tener demandas distintas en verano y en invierno?", "1")
    h += AP(20, "¿Cómo usaría una familia la ley de la demanda para planificar sus compras de la semana?", "1")
    return h


SOL_B = [
    ("C", "Cantidad demandada: la cantidad asociada a un precio determinado; es un punto, no toda la relación."),
    ("A", "Relación inversa: precio menor, cantidad demandada mayor."),
    ("B", "Bien normal: su demanda sube con el ingreso."),
    ("D", "Complementarios: se consumen juntos."),
    ("B", "Ceteris paribus: todo lo demás constante, condición de la ley de la demanda."),
    ("C", "Más consumidores desplazan la demanda completa a la derecha."),
    ("A", "La publicidad busca influir en los gustos y preferencias."),
    ("D", "Sustitutos: si sube el precio del café, se demanda más té."),
    ("V", "La curva de demanda baja de izquierda a derecha."),
    ("F", "Es el bien normal. Corrección: el bien inferior se compra menos cuando sube el ingreso."),
    ("V", "El precio del propio bien mueve el punto sobre la misma curva."),
    ("F", "Corrección: la demanda de mercado es la suma de las demandas individuales de todos los consumidores."),
    ("demandada", "Cantidad demandada: un punto a un precio dado."),
    ("mercado", "Demanda de mercado: suma de las demandas individuales."),
    ("1-C; 2-E; 3-A; 4-B; 5-D", "Cantidad demandada (C), bien sustituto (E), bien inferior (A), demanda de mercado (B), gustos y preferencias (D). Cada letra se usa una sola vez."),
    ("(a) las fiestas patronales, con 80 gorros; (b) la ley de la demanda: a precio mayor, menor cantidad; (c) las fiestas y la costumbre (gustos y preferencias): desplazamiento de la curva",
     "(a) Primera fila. (b) Movimiento a lo largo de la curva de fiestas. (c) Con el mismo precio, la demanda de fiestas es mayor."),
    ("Respuesta esperada",
     "(a) Disminuye: ley de la demanda (movimiento sobre la curva del café). (b) Aumenta: el té es sustituto y su curva se desplaza a la derecha. (c) Son bienes sustitutos: uno se usa en lugar del otro."),
    ("Respuesta esperada",
     "(a) El número de consumidores. (b) Un desplazamiento de la curva a la derecha: más vasos a cualquier precio. (c) Un movimiento a lo largo de la nueva curva: el precio mayor reduce la cantidad demandada, aunque desde un nivel mayor."),
    ("Respuesta esperada",
     "Porque cambian los determinantes: la estación modifica gustos y usos (calor, frío), y el número de consumidores y visitantes también varía. Con distinta demanda, la curva se ubica a la derecha en verano y a la izquierda en invierno."),
    ("Respuesta esperada",
     "Puede comprar más de lo que baja de precio y menos de lo que sube, buscar sustitutos cuando un producto encarece y aprovechar las ofertas: cada decisión sigue la relación inversa entre precio y cantidad demandada."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 06 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "Según la ley de la demanda, el precio y la cantidad demandada se relacionan:", ["directamente: suben juntos.",
                                                                                               "inversamente: uno sube y el otro baja.",
                                                                                               "sin relación alguna.",
                                                                                               "en igual proporción siempre."], "0.5")
    h += OM(2, "La demanda de mercado se obtiene:", ["promediando los precios de todos los puestos.",
                                                     "sumando las demandas de todos los consumidores.",
                                                     "multiplicando el precio por los vendedores.",
                                                     "leyendo solo al comprador típico."], "0.5")
    h += OM(3, "Un bien inferior es el que:", ["se compra menos cuando sube el ingreso.",
                                               "se compra más cuando sube el ingreso.",
                                               "nunca se demanda.",
                                               "solo lo compran las empresas."], "0.5")
    h += OM(4, "Si sube el precio del celular, la demanda de los planes de datos:", ["aumenta porque son sustitutos.",
                                                                                    "se vuelve infinita.",
                                                                                    "no cambia nada.",
                                                                                    "puede disminuir: son complementarios."], "0.5")
    h += OM(5, "Las expectativas de una subida de precios:", ["hacen que se compre más hoy.",
                                                              "eliminan la demanda de todos los bienes.",
                                                              "no tienen efecto alguno.",
                                                              "obligan al Estado a fijar precios."], "0.5")
    h += OM(6, "El desplazamiento de la curva de demanda ocurre cuando cambia:", ["el precio del propio bien.",
                                                                                  "el nombre del producto.",
                                                                                  "un determinante distinto del precio del bien.",
                                                                                  "la moneda en que se paga la boleta."], "0.5")
    h += OM(7, "El deseo del bien y la capacidad de pago son:", ["las dos condiciones de la demanda.",
                                                                 "dos determinantes del costo fijo.",
                                                                 "requisitos del crédito bancario.",
                                                                 "elementos de la oferta."], "0.5")
    h += OM(8, "Un ejemplo de bien sustituto del gas doméstico para cocinar es:", ["la cocina eléctrica.",
                                                                                   "el balón de fútbol.",
                                                                                   "el plan de datos.",
                                                                                   "el almuerzo del restaurante."], "0.5")
    h += VF(9, "La demanda exige desear el bien y poder pagarlo.")
    h += VF(10, "Si sube el precio del bien, la demanda entera aumenta.")
    h += VF(11, "El pan y la mantequilla pueden considerarse bienes complementarios.")
    h += VF(12, "La publicidad no influye en la demanda de los consumidores.")
    h += AP(13, "Completa: La expresión «todo lo demás constante» se escribe " + LINEA() + " paribus.", "1")
    h += AP(14, "Completa: El bien que se usa en lugar de otro se llama bien " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Demanda ( )", "A. Se consume junto con otro bien."),
        ("Bien normal ( )", "B. Cantidades dispuestas y en capacidad de comprar a distintos precios."),
        ("Bien sustituto ( )", "C. Su demanda sube con el ingreso."),
        ("Bien complementario ( )", "D. Cambio del precio del propio bien."),
        ("Movimiento a lo largo de la curva ( )", "E. Se usa en lugar de otro bien."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Precio (S/ por kg)</th><th>Kilos demandados por semana</th></tr>\n'
              '        <tr><td>1</td><td>3.00</td><td>200</td></tr>'
              '<tr><td>2</td><td>2.50</td><td>260</td></tr>'
              '<tr><td>3</td><td>2.00</td><td>320</td></tr>'
              '<tr><td>4</td><td>1.50</td><td>380</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la demanda de limón del mercado central y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué muestra el paso de la semana 1 a la semana 4? (0.5) (b) ¿Ese cambio es movimiento o desplazamiento? (0.5) (c) ¿Qué pasaría con la demanda si además un feriado trajera más compradores? (1)</p>\n')
    h += AP(17, "Un puesto de emolientes registró su escala de demanda: S/1.60→300 vasos; S/1.40→340; S/1.20→380; S/1.00→420. (a) ¿Es coherente con la ley de la demanda? Justifica. (1) (b) ¿Cuántos vasos adicionales se venden al pasar de S/1.60 a S/1.20? (1) (c) ¿Qué tipo de cambio es: movimiento o desplazamiento? (1)", "3")
    h += AP(18, "La familia de Rosa organiza la compra de la semana: el arroz subió de precio, el pollo también, y se anuncia que el gas subirá la próxima semana. (a) ¿Qué decisión razona la ley de la demanda sobre el arroz? (1) (b) ¿Qué decisión razonable toma la familia sobre el gas hoy? (1) (c) ¿Qué determinante de la demanda aparece en la decisión sobre el gas? (1)", "3")
    h += AP(19, "¿Por qué los negocios ofrecen descuentos y promociones?", "1")
    h += AP(20, "¿Qué pasaría con la demanda de helados de una playa si el verano fuera más frío que lo habitual?", "1")
    return h


SOL_C = [
    ("B", "Ley de la demanda: relación inversa entre precio y cantidad demandada."),
    ("C", "Demanda de mercado: suma de las demandas individuales; promediar precios no la define."),
    ("A", "Bien inferior: su demanda baja cuando sube el ingreso."),
    ("D", "Complementarios: si el precio del celular sube, se demandan menos planes de datos."),
    ("B", "Expectativas: anticipar precios mayores mueve la compra hacia el presente."),
    ("C", "Solo los determinantes desplazan la curva; el precio del bien mueve a lo largo de ella."),
    ("A", "Las dos condiciones de la demanda: deseo y capacidad de pago."),
    ("D", "La cocina eléctrica cumple la función del gas para cocinar: bien sustituto."),
    ("V", "Las dos condiciones de la demanda real."),
    ("F", "El precio mueve a lo largo de la curva. Corrección: la demanda entera no aumenta por el precio del propio bien."),
    ("V", "Se consumen juntos: son complementarios."),
    ("F", "La publicidad influye en los gustos y preferencias. Corrección: es uno de los determinantes de la demanda."),
    ("ceteris", "Ceteris paribus: todo lo demás se mantiene constante."),
    ("sustituto", "Bien sustituto: se usa en lugar de otro."),
    ("1-B; 2-C; 3-E; 4-A; 5-D", "Demanda (B), bien normal (C), bien sustituto (E), bien complementario (A), movimiento a lo largo de la curva (D). Cada letra se usa una sola vez."),
    ("(a) a menor precio, mayor cantidad demandada: de 200 a 380 kg entre las semanas 1 y 4; (b) movimiento a lo largo de la curva; (c) un desplazamiento adicional a la derecha: más compradores a cualquier precio",
     "(a) La tabla registra la relación inversa. (b) Cambió el precio del propio bien, no un determinante. (c) El número de consumidores es un determinante que desplaza la curva."),
    ("Respuesta esperada",
     "(a) Sí: a cada precio menor corresponden más vasos (300, 340, 380, 420), la relación inversa de la ley de la demanda. (b) 420 − 300 = 80 vasos adicionales. (c) Movimiento a lo largo de la curva: cambió el precio del propio bien."),
    ("Respuesta esperada",
     "(a) Comprar menos arroz o buscar sustitutos: a precio mayor, menor cantidad demandada. (b) Comprar o llenar el balón de gas hoy, antes del alza anunciada. (c) Las expectativas: la anticipación del precio futuro mueve la compra hacia el presente."),
    ("Respuesta esperada",
     "Por la ley de la demanda: un precio menor atrae más compradores y aumenta la cantidad demandada; la promoción además actúa sobre los gustos. El negocio gana volumen y los compradores, precio; cada oferta es la ley de la demanda aplicada a la venta."),
    ("Respuesta esperada",
     "Disminuiría: con menos calor, cae el gusto por el helado y llega menos gente a la playa; los dos determinantes (gustos y número de consumidores) desplazarían la curva a la izquierda: menos vasos a cualquier precio."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 06 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: la demanda.</strong> De la definición y la ley de la demanda a los determinantes y la distinción entre movimiento y desplazamiento, con los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m06c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="300" y="14" width="180" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">DEMANDA</text>
        <line x1="390" y1="56" x2="390" y2="76" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m06c)"/>
        <rect x="190" y="78" width="400" height="62" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">LEY DE LA DEMANDA</text>
        <text x="390" y="120" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">relación inversa precio-cantidad · ceteris paribus · curva con pendiente negativa</text>
        <line x1="390" y1="140" x2="210" y2="168" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m06c)"/>
        <line x1="390" y1="140" x2="570" y2="168" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m06c)"/>
        <rect x="40" y="170" width="340" height="120" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="210" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">DETERMINANTES</text>
        <text x="210" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">ingreso (normal / inferior)</text>
        <text x="210" y="226" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">sustitutos: café y té</text>
        <text x="210" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">complementarios: gas y cocina</text>
        <text x="210" y="258" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">gustos · expectativas · número de consumidores</text>
        <text x="210" y="280" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">desplazan TODA la curva</text>
        <rect x="400" y="170" width="340" height="120" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="570" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">DOS IDEAS QUE NO SE CONFUNDEN</text>
        <text x="570" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">cantidad demandada: un punto (a un precio)</text>
        <text x="570" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">demanda: toda la curva</text>
        <text x="570" y="246" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">precio cambia → movimiento a lo largo</text>
        <text x="570" y="262" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">determinante cambia → desplazamiento</text>
        <text x="570" y="280" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">el precio mueve sobre la curva</text>
        <line x1="210" y1="290" x2="330" y2="322" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m06c)"/>
        <line x1="570" y1="290" x2="450" y2="322" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m06c)"/>
        <rect x="210" y="324" width="360" height="52" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="344" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="362" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">limón del mercado · helados de Máncora · gorros de la sierra · agroexportación</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La curva de demanda, dibujada paso a paso.</strong> Cómo dibujarla en la pizarra con la escala del limón: (1) ejes: precio en soles (vertical) y kilos por semana (horizontal); (2) copiar la escala (S/3.00→2; S/2.50→4; S/2.00→6; S/1.50→8; S/1.00→10); (3) marcar los cinco puntos; (4) unirlos con una línea que baja: la ley de la demanda. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Curva de demanda para la pizarra">
        <defs>
          <marker id="m06d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="280" x2="640" y2="280" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06d)"/>
        <line x1="70" y1="280" x2="70" y2="55" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06d)"/>
        <text x="86" y="66" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: ejes (precio, kilos)</text>
        <circle cx="160" cy="80" r="5" fill="#7a1e1e"/>
        <circle cx="250" cy="115" r="5" fill="#7a1e1e"/>
        <circle cx="340" cy="150" r="5" fill="#7a1e1e"/>
        <circle cx="430" cy="185" r="5" fill="#7a1e1e"/>
        <circle cx="520" cy="220" r="5" fill="#7a1e1e"/>
        <text x="174" y="76" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/3.00 → 2</text>
        <text x="264" y="111" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/2.50 → 4</text>
        <text x="354" y="146" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/2.00 → 6</text>
        <text x="444" y="181" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/1.50 → 8</text>
        <text x="534" y="216" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/1.00 → 10</text>
        <line x1="160" y1="80" x2="520" y2="220" stroke="#7a1e1e" stroke-width="2.2"/>
        <text x="420" y="255" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 2 y 3: escala y puntos</text>
        <text x="600" y="140" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">paso 4: unir con línea descendente</text>
        <text x="80" y="302" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Leer en voz alta: «a precio bajo, más kilos; a precio alto, menos: ley de la demanda».</text>
        <text x="80" y="320" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Cuántos helados comprarías si el precio se duplicara?" Concluir: precio mayor, menos unidades.<br>'
         '☐ Conectar: en el tema anterior el precio coordinaba el mercado; hoy se estudia el lado del comprador.<br>'
         '☐ Anunciar el tema: demanda, ley de la demanda y determinantes.'),
        ("Bloque 1<br>(12 min)",
         '☐ Demanda: deseo más capacidad de pago; contraejemplo del deseo sin dinero.<br>'
         '☐ Distinguir cantidad demandada (un punto) de demanda (toda la relación).<br>'
         '☐ Leer la escala del limón en voz alta (Tabla 3 de este documento).'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar la curva paso a paso (Figura 2 de este documento): ejes, escala, puntos, línea.<br>'
         '☐ Ley de la demanda y ceteris paribus: dos razones (sustitución e ingreso).<br>'
         '☐ Primer movimiento: el precio del bien mueve el punto sobre la curva.'),
        ("Bloque 3<br>(12 min)",
         '☐ Determinantes: ingreso, sustitutos y complementarios, gustos, expectativas, número de consumidores.<br>'
         '☐ Clasificación guiada: cinco casos dictados (café sube, moda de gorros, anuncio de gas, turistas, ingreso).<br>'
         '☐ Verificar: cada estudiante clasifica un caso propio y nombra el determinante.'),
        ("Bloque 4<br>(9 min)",
         '☐ Piura: limón del mercado, helados de Máncora, gorros de la sierra piurana.<br>'
         '☐ Contraste: movimiento (precio) frente a desplazamiento (determinantes) con los dos paneles de la Figura 2 de la separata.<br>'
         '☐ Errores frecuentes: curva ascendente y confusión demanda-cantidad.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Demanda: dos condiciones (versión corta)",
         ["Condición", "Qué exige", "Contraejemplo"],
         [26, 40, 34],
         [
             ("Deseo", "Querer el bien o servicio", "Desea el teléfono más nuevo"),
             ("Capacidad de pago", "Tener con qué comprarlo", "No alcanza el bolsillo"),
             ("Ambas juntas", "Demanda real en sentido económico", "Sin capacidad de pago no hay demanda"),
         ]),
        ("Tabla 3. Escala del limón (versión corta)",
         ["Precio (S/ por kg)", "Kilos por semana", "Lectura"],
         [34, 30, 36],
         [
             ("3.00", "2", "Caro: pocos compradores"),
             ("2.00", "6", "Precio medio"),
             ("1.00", "10", "Barato: se compra más"),
         ]),
        ("Tabla 4. Determinantes de la demanda (versión corta)",
         ["Determinante", "Efecto típico", "Ejemplo de Piura"],
         [30, 36, 34],
         [
             ("Ingreso", "Más ingreso, más bienes normales", "Fruta fresca en la canasta"),
             ("Sustitutos", "Sube uno, sube la demanda del otro", "Café y té"),
             ("Complementarios", "Sube uno, baja la demanda del otro", "Gas y cocina a gas"),
             ("Gustos", "La moda desplaza la demanda", "Gorros en fiestas patronales"),
             ("Expectativas", "Anuncio de alza: comprar hoy", "Balón de gas"),
             ("Número de consumidores", "Más gente, más demanda", "Turistas en Máncora"),
         ]),
        ("Tabla 5. Movimiento vs desplazamiento (versión corta)",
         ["Cambio", "Qué se mueve", "Dibujo"],
         [34, 38, 28],
         [
             ("Cambia el precio del bien", "La cantidad demandada", "Punto sobre la misma curva"),
             ("Cambia un determinante", "La demanda entera", "Nueva curva paralela"),
             ("Regla", "El precio mueve sobre la curva; los determinantes mueven la curva", "Recordar en el cuaderno"),
         ]),
    ]
    errores = [
        "Confundir demanda con cantidad demandada. Corrección: la demanda es toda la relación; la cantidad demandada, un punto a un precio dado.",
        "Dibujar la curva con pendiente positiva. Corrección: la ley de la demanda es inversa: la curva baja de izquierda a derecha.",
        "Creer que basta el deseo. Corrección: la demanda exige además capacidad de pago.",
        "Confundir sustituto con complementario. Corrección: el sustituto se usa en lugar de; el complementario, junto con.",
        "Confundir movimiento con desplazamiento. Corrección: el precio mueve a lo largo de la curva; los determinantes desplazan la curva entera.",
    ]
    preguntas = [
        "¿Qué producto de tu barrio bajó de precio recientemente y qué pasó con los compradores?",
        "¿Qué bienes son sustitutos del pan en tu desayuno?",
        "¿Por qué la demanda de helados cambia con la estación en Máncora?",
        "¿Cómo te ayudaría la ley de la demanda a planificar las compras de la semana?",
    ]
    cotejo = [
        "Explicar qué es la demanda y sus dos condiciones.",
        "Leer una escala y una curva de demanda.",
        "Enunciar la ley de la demanda con el ejemplo del limón.",
        "Identificar los determinantes y clasificar casos de la vida diaria.",
        "Distinguir movimiento a lo largo de la curva y desplazamiento de la curva.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar primero la caja central y pedir a la sección la definición antes de mostrarla; completar los determinantes con ejemplos propuestos por los estudiantes. Encerrar «el precio mueve sobre la curva; los determinantes mueven la curva» en un recuadro doble: es la distinción que más se olvida.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que prediga la forma de la línea antes de unirla (¿sube o baja?) y que explique por qué. Cerrar preguntando qué producto del barrio cumpliría la misma ley y cómo se dibujaría su curva.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
