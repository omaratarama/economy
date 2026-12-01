#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 05 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do05 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (elementos y clasificación del mercado)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (precio e información)", "1"),
    ("Razonamiento (comprador informado)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 05 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "Desde la economía, el mercado es:", ["el conjunto de compradores y vendedores que intercambian un bien o servicio.",
                                                     "un edificio administrado por el municipio.",
                                                     "un depósito de mercadería del Estado.",
                                                     "un impuesto que se cobra en la feria."], "0.5")
    h += OM(2, "El oferente es:", ["quien compara precios antes de comprar.",
                                   "quien solicita un crédito.",
                                   "quien reclama en INDECOPI.",
                                   "quien ofrece un bien o servicio a la venta."], "0.5")
    h += OM(3, "La contratación de un cosechador de mango es una operación del mercado de:", ["factores de producción: el trabajo.",
                                                                                              "bienes de lujo.",
                                                                                              "servicios de entretenimiento.",
                                                                                              "acciones internacionales."], "0.5")
    h += OM(4, "La expresión monetaria del valor de un bien o servicio es:", ["la marca.",
                                                                              "el comprobante.",
                                                                              "el precio.",
                                                                              "la garantía."], "0.5")
    h += OM(5, "Muchos vendedores con producto parecido y precios casi iguales describen:", ["un monopolio.",
                                                                                             "la competencia perfecta.",
                                                                                             "un oligopolio.",
                                                                                             "un mercado de factores."], "0.5")
    h += OM(6, "Que pocas empresas grandes compartan el mercado de telefonía móvil es un:", ["monopolio.",
                                                                                             "mercado local.",
                                                                                             "mercado financiero.",
                                                                                             "oligopolio."], "0.5")
    h += OM(7, "Un ejemplo de operación del mercado financiero es:", ["un depósito a plazo fijo en un banco.",
                                                                      "la compra de pan en la panadería.",
                                                                      "el corte de pelo en la peluquería.",
                                                                      "la venta de limón en el mercado."], "0.5")
    h += OM(8, "Un ejemplo de mercado virtual es:", ["la feria dominical del distrito.",
                                                     "el mercado central de la ciudad.",
                                                     "la venta de filigrana de Catacaos por internet.",
                                                     "el almacén de la agroexportadora."], "0.5")
    h += VF(9, "Los demandantes entregan dinero y los oferentes entregan bienes y servicios.")
    h += VF(10, "Un monopolio se caracteriza por tener muchos vendedores pequeños.")
    h += VF(11, "La venta de mango piurano a otros continentes pertenece al mercado internacional.")
    h += VF(12, "En la competencia monopolística todos los productos son idénticos.")
    h += AP(13, "Completa: Quien desea comprar y tiene capacidad de pago es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: El mercado donde se contrata el trabajo se llama mercado de " + LINEA() + " de producción.", "1")
    rel = rel_tabla([
        ("Demandante ( )", "A. Lo que se intercambia en el mercado."),
        ("Oferente ( )", "B. Quien vende el bien o servicio."),
        ("Bien o servicio ( )", "C. Sueldos, alquileres e intereses."),
        ("Precio ( )", "D. Quien compra y puede pagar."),
        ("Mercado de factores ( )", "E. Expresión monetaria del valor."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Punto de venta</th><th>Vendedores cercanos</th><th>Precio (S/ por kg)</th></tr>\n'
              '        <tr><td>Mercado central</td><td>Más de 20 puestos</td><td>4.50</td></tr>'
              '<tr><td>Feria dominical</td><td>12 puestos</td><td>4.80</td></tr>'
              '<tr><td>Minimarket</td><td>2 tiendas</td><td>5.50</td></tr>'
              '<tr><td>Venta virtual</td><td>Pedido a domicilio</td><td>6.00</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los precios del limón en Piura y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿En qué punto el precio es menor? (0.5) (b) ¿Qué relación notas entre el número de vendedores cercanos y el precio? (0.5) (c) ¿A qué tipo de competencia se acerca el mercado central y por qué? (1)</p>\n')
    h += AP(17, "Rosa organiza un stand de jugos en la feria dominical. (a) Identifica los cuatro elementos del mercado presentes en su stand. (1) (b) ¿A qué tipo de competencia corresponde la feria si hay muchos stands con jugos parecidos? (1) (c) ¿Qué se espera que pase con su precio si aparecen muchos stands más vendiendo el mismo jugo? (1)", "3")
    h += AP(18, "En un distrito hay tres empresas de internet que promocionan planes parecidos con mucha publicidad. (a) ¿A qué estructura de mercado corresponde? (1) (b) ¿Por qué esas empresas gastan tanto en publicidad? (1) (c) ¿Qué gana la familia que compara los planes antes de contratar? (1)", "3")
    h += AP(19, "¿Por qué se dice que el precio coordina las decisiones de compradores y vendedores?", "1")
    h += AP(20, "¿Qué diferencia hay entre «ir al mercado» y «el mercado» como concepto económico?", "1")
    return h


SOL_A = [
    ("B", "El mercado es el conjunto de compradores y vendedores que intercambian; el edificio es solo uno de sus espacios."),
    ("D", "El oferente vende el bien o servicio; las demás opciones describen al comprador o a un tercero."),
    ("A", "El trabajo se contrata en el mercado de factores de producción."),
    ("C", "El precio es la expresión monetaria del valor de cada unidad."),
    ("B", "Competencia perfecta: muchos vendedores, producto parecido, precios comparables."),
    ("D", "Oligopolio: pocas empresas grandes con publicidad intensa."),
    ("A", "Los depósitos y créditos pertenecen al mercado financiero."),
    ("C", "La venta por internet es mercado virtual; las demás son lugares físicos o internos de una empresa."),
    ("V", "Los dos flujos del mercado: dinero hacia los oferentes y bienes hacia los demandantes."),
    ("F", "Corrección: el monopolio tiene un solo vendedor; los mercados con muchos vendedores pequeños son competitivos."),
    ("V", "La agroexportación de mango y banano es mercado internacional."),
    ("F", "Corrección: en la competencia monopolística cada vendedor diferencia su producto."),
    ("demandante", "Quien desea comprar y puede pagar."),
    ("factores", "Mercado de factores: trabajo, tierra y capital."),
    ("1-D; 2-B; 3-A; 4-E; 5-C", "Demandante (D), oferente (B), bien o servicio (A), precio (E), mercado de factores (C). Cada letra se usa una sola vez."),
    ("(a) el mercado central, con S/4.50; (b) a menos vendedores cercanos corresponde un precio mayor; (c) a la competencia perfecta: muchos vendedores, producto igual y precios comparables",
     "(a) Primera fila de la tabla. (b) La comparación es más fácil con más vendedores y presiona los precios. (c) Los requisitos de la competencia perfecta aparecen en el mercado central."),
    ("Respuesta esperada",
     "(a) Demandante: los compradores de la feria; oferente: Rosa y los demás stands; bien o servicio: los jugos; precio: el monto por vaso. (b) Competencia cercana a la perfecta: muchos vendedores con producto parecido. (c) El precio tendería a bajar o igualarse, porque el comprador compara con facilidad."),
    ("Respuesta esperada",
     "(a) Oligopolio: pocas empresas grandes comparten el mercado. (b) Como sus productos se parecen, la publicidad busca diferenciarse y ganar clientes de las rivales. (c) Información para comparar velocidades, precios y condiciones; puede obtener un plan más conveniente."),
    ("Respuesta esperada",
     "El precio comunica: cuando sube, señala escasez y anima a los oferentes a traer más; cuando baja, invita a comprar. Así, sin que nadie ordene el mercado, compradores y vendedores ajustan sus decisiones con la información del precio."),
    ("Respuesta esperada",
     "«Ir al mercado» es ir a un lugar físico (plaza, feria); «el mercado» es el concepto económico: todo espacio o proceso donde compradores y vendedores intercambian, incluidos el teléfono, el internet y las entrevistas de trabajo."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 05 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El demandante es:", ["quien compra un bien o servicio y puede pagar.",
                                     "quien vende en la feria.",
                                     "quien regula las tarifas.",
                                     "quien emite la moneda nacional."], "0.5")
    h += OM(2, "Los elementos del mercado son:", ["el alquiler, el sueldo y el interés.",
                                                  "los demandantes, los oferentes, el bien o servicio y el precio.",
                                                  "las boletas y las facturas.",
                                                  "los bancos y las bolsas."], "0.5")
    h += OM(3, "Comprar fruta en el mercado central es una operación del mercado de:", ["factores de producción.",
                                                                                        "créditos hipotecarios.",
                                                                                        "acciones de la bolsa.",
                                                                                        "bienes y servicios."], "0.5")
    h += OM(4, "La Bolsa de Valores de Lima pertenece al mercado:", ["financiero.", "de trabajo.", "de frutas.", "municipal."], "0.5")
    h += OM(5, "El agua potable de una ciudad, atendida por un único proveedor regulado, es:", ["competencia perfecta.",
                                                                                               "competencia monopolística.",
                                                                                               "un monopolio.",
                                                                                               "un mercado virtual."], "0.5")
    h += OM(6, "Las bodegas y pollerías de una avenida, con productos diferenciados, compiten en:", ["competencia perfecta.",
                                                                                                     "competencia monopolística.",
                                                                                                     "monopolio estatal.",
                                                                                                     "mercado de factores."], "0.5")
    h += OM(7, "La venta de banano piurano a otros países pertenece al mercado:", ["internacional.",
                                                                                   "local del distrito.",
                                                                                   "de trabajo.",
                                                                                   "financiero."], "0.5")
    h += OM(8, "INDECOPI protege:", ["a las empresas que se ponen de acuerdo para subir precios.",
                                     "solo a los bancos.",
                                     "solo a los vendedores de la feria.",
                                     "la libre competencia y al consumidor."], "0.5")
    h += VF(9, "El mercado puede funcionar por internet sin un lugar físico.")
    h += VF(10, "En un oligopolio participan pocas empresas grandes.")
    h += VF(11, "El alquiler de un local comercial es una operación del mercado de bienes y servicios.")
    h += VF(12, "En la competencia perfecta los precios de los puestos suelen ser parecidos.")
    h += AP(13, "Completa: Quien ofrece un bien o servicio a la venta es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: Los depósitos y los créditos se organizan en el mercado " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Competencia perfecta ( )", "A. Un solo vendedor."),
        ("Competencia monopolística ( )", "B. Pocas empresas grandes."),
        ("Oligopolio ( )", "C. Muchos vendedores con producto diferenciado."),
        ("Monopolio ( )", "D. Compras por internet."),
        ("Mercado virtual ( )", "E. Muchos vendedores con producto parecido."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Punto de venta</th><th>Vendedores cercanos</th><th>Precio (S/)</th></tr>\n'
              '        <tr><td>Papelería del barrio</td><td>1 cerca</td><td>3.50</td></tr>'
              '<tr><td>Mercado</td><td>8 puestos</td><td>2.80</td></tr>'
              '<tr><td>Feria</td><td>4 puestos</td><td>3.00</td></tr>'
              '<tr><td>Tienda virtual</td><td>Muchas en línea</td><td>2.90 + S/2.00 de reparto</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los precios de un cuaderno en cuatro puntos de venta y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Dónde el precio base es menor? (0.5) (b) ¿Qué punto se parece más a la competencia perfecta? (0.5) (c) Si junto a la papelería del barrio abre otra papelería, ¿qué se espera del precio y por qué? (1)</p>\n')
    h += AP(17, "Los talleres de filigrana de Catacaos venden en el mercado local y, desde hace unos años, por internet. (a) Clasifica cada canal de venta por el espacio del mercado. (1) (b) Menciona los elementos del mercado presentes en la venta por internet. (1) (c) ¿Qué ventaja obtiene el artesano al tener más compradores? (1)", "3")
    h += AP(18, "Una ciudad recibe agua potable de un único proveedor bajo concesión regulada. (a) ¿A qué estructura corresponde? (1) (b) ¿Quién vigila las tarifas en ese tipo de mercado? (1) (c) ¿Por qué ese mercado no se parece al mercado de frutas? (1)", "3")
    h += AP(19, "¿Por qué los vendedores del mercado central observan los precios de los puestos vecinos?", "1")
    h += AP(20, "¿Qué elementos del mercado están presentes cuando un estudiante compra útiles escolares?", "1")
    return h


SOL_B = [
    ("C", "El demandante compra y puede pagar; emitir moneda o regular son funciones del Estado."),
    ("B", "Los cuatro elementos del tema: demandantes, oferentes, bien o servicio y precio."),
    ("D", "La fruta es un bien: mercado de bienes y servicios."),
    ("A", "La Bolsa de Valores organiza el mercado financiero bursátil."),
    ("C", "Un único proveedor regulado es un monopolio."),
    ("B", "Competencia monopolística: muchos vendedores, producto diferenciado."),
    ("A", "Vender a otros países es mercado internacional."),
    ("D", "INDECOPI protege la libre competencia y a los consumidores."),
    ("V", "El mercado virtual funciona por internet: el intercambio define al mercado."),
    ("V", "Oligopolio: pocas empresas grandes comparten el mercado."),
    ("F", "El alquiler de un local es una operación del mercado de factores (capital e inmuebles). Corrección: pertenece al mercado de factores de producción."),
    ("V", "Con muchos puestos y producto parecido, la comparación iguala los precios."),
    ("oferente", "Quien vende el bien o servicio."),
    ("financiero", "Mercado financiero: depósitos, créditos, seguros, valores."),
    ("1-E; 2-C; 3-B; 4-A; 5-D", "Competencia perfecta (E), competencia monopolística (C), oligopolio (B), monopolio (A), mercado virtual (D). Cada letra se usa una sola vez."),
    ("(a) el mercado, con S/2.80; (b) el mercado, por sus 8 puestos con producto igual; (c) se espera que baje o se iguale: más vendedores hacen que el comprador compare con facilidad",
     "(a) Primera fila del precio base menor. (b) El mercado reúne muchos vendedores con producto parecido. (c) La competencia cercana a la perfecta presiona los precios."),
    ("Respuesta esperada",
     "(a) El mercado local (feria o taller de Catacaos) y el mercado virtual e internacional (internet, compradores de otras ciudades o países). (b) Demandante: el comprador lejano; oferente: el artesano; bien: la filigrana; precio: en soles o en la moneda acordada; medio de pago: transferencia o billetera. (c) Alcance mayor, más oportunidades de venta y mejores precios si el producto se diferencia; debe cuidar el embalaje, el reparto y el comprobante."),
    ("Respuesta esperada",
     "(a) Monopolio: un solo proveedor. (b) El Estado, mediante la regulación de las tarifas de los servicios públicos. (c) En el mercado de frutas hay muchos vendedores y comparación libre; en el agua no hay competencia directa, por eso el precio se regula para proteger al usuario."),
    ("Respuesta esperada",
     "Porque el comprador compara: si un puesto cobra más que su vecino por el mismo producto, pierde clientes. Observar los precios vecinos permite ajustar el propio y mantener las ventas; así los precios se igualan en la competencia perfecta."),
    ("Respuesta esperada",
     "Demandante: el estudiante (o su familia); oferente: la librería o el puesto; bien o servicio: los útiles escolares; precio: el monto por cada artículo; además el dinero como medio de pago y la boleta como regla del registro."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 05 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "El precio es:", ["la expresión monetaria del valor de un bien o servicio.",
                                 "el nombre del vendedor del puesto.",
                                 "el impuesto municipal de la feria.",
                                 "la mercadería que queda al final del día."], "0.5")
    h += OM(2, "Un ejemplo de mercado de servicios es:", ["la compra de mango al por mayor.",
                                                          "el corte de pelo en la peluquería.",
                                                          "el depósito a plazo fijo.",
                                                          "la cosecha almacenada en el almacén."], "0.5")
    h += OM(3, "El mercado donde se pagan sueldos a cambio del trabajo es el mercado de:", ["bienes durables.",
                                                                                           "servicios municipales.",
                                                                                           "factores de producción.",
                                                                                           "monopolios regulados."], "0.5")
    h += OM(4, "Muchos vendedores que compiten con productos diferenciados describen:", ["competencia monopolística.",
                                                                                         "competencia perfecta.",
                                                                                         "un mercado bursátil.",
                                                                                         "un monopolio regulado."], "0.5")
    h += OM(5, "Que pocas empresas grandes compartan la telefonía móvil es:", ["un oligopolio.",
                                                                               "una competencia perfecta.",
                                                                               "un mercado local.",
                                                                               "un mercado virtual."], "0.5")
    h += OM(6, "Un ejemplo de mercado local de Piura es:", ["la venta de arándanos a Asia.",
                                                            "la emisión de la moneda nacional.",
                                                            "la feria dominical del distrito.",
                                                            "la bolsa de valores."], "0.5")
    h += OM(7, "La compra de pan en la panadería es una operación del mercado de:", ["factores de producción.",
                                                                                     "seguros y créditos.",
                                                                                     "tarifas reguladas.",
                                                                                     "bienes y servicios."], "0.5")
    h += OM(8, "La información de precios permite al comprador:", ["fijar las tarifas del agua.",
                                                                   "emitir billetes y monedas.",
                                                                   "acuerdo con otros compradores para presionar.",
                                                                   "comparar opciones y decidir mejor."], "0.5")
    h += VF(9, "Los oferentes entregan bienes y servicios a cambio de dinero.")
    h += VF(10, "La compra de acciones pertenece al mercado de factores de producción.")
    h += VF(11, "El mercado internacional incluye la venta de productos a otros países.")
    h += VF(12, "Un monopolio regulado puede fijar cualquier precio sin vigilancia del Estado.")
    h += AP(13, "Completa: La expresión monetaria del valor de un bien o servicio es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: El mercado donde se intercambian productos con otros países se llama mercado " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Demandante ( )", "A. Depósitos y créditos."),
        ("Oferente ( )", "B. Venta de productos al exterior."),
        ("Mercado financiero ( )", "C. Quien compra y puede pagar."),
        ("Mercado de trabajo ( )", "D. Contratación de trabajadores."),
        ("Mercado internacional ( )", "E. Quien vende el bien o servicio."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Distrito</th><th>Vendedores de queso fresco</th><th>Precio (S/ por kg)</th></tr>\n'
              '        <tr><td>Castilla</td><td>15 puestos</td><td>12.00</td></tr>'
              '<tr><td>Catacaos</td><td>8 puestos</td><td>12.50</td></tr>'
              '<tr><td>La Arena</td><td>4 puestos</td><td>13.00</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el mercado del queso fresco en tres distritos de Piura y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Dónde el precio es menor? (0.5) (b) ¿Qué relación notas entre el número de vendedores y el precio? (0.5) (c) ¿Por qué conviene que el comprador compare precios entre distritos? (1)</p>\n')
    h += AP(17, "Clasifica cada operación según lo que se intercambia y el espacio del mercado: (a) compra de chicha en la feria del distrito; (b) venta de espárragos a otro continente; (c) contratación de cosechadores para la campaña de mango; (d) crédito para ampliar un taller; (e) pedido de filigrana por internet; (f) alquiler de un puesto en el mercado central.", "3")
    h += AP(18, "Frente a frente hay dos panaderías: una vende el mismo pan de siempre y compite por precio; la otra ofrece pan artesanal distinto y compite por diferenciación. (a) ¿A qué estructuras se acercan cada una? (1) (b) ¿Qué estrategias usa cada una para atraer clientes? (1) (c) ¿Quién gana con esta competencia y por qué? (1)", "3")
    h += AP(19, "¿Qué pasaría en el mercado del limón si todos los vendedores se pusieran de acuerdo para subir el precio?", "1")
    h += AP(20, "¿Por qué se dice que el mercado es una «conversación» entre compradores y vendedores?", "1")
    return h


SOL_C = [
    ("A", "El precio es la expresión monetaria del valor de cada unidad."),
    ("B", "El corte de pelo es un servicio; el mango es un bien y el depósito pertenece al mercado financiero."),
    ("C", "El trabajo se contrata en el mercado de factores de producción."),
    ("A", "Competencia monopolística: muchos vendedores, producto diferenciado."),
    ("B", "Oligopolio: pocas empresas grandes comparten el mercado."),
    ("C", "La feria dominical es un mercado local; la venta a Asia es internacional."),
    ("D", "El pan es un bien: mercado de bienes y servicios."),
    ("D", "Comparar precios y condiciones permite decidir mejor; fijar tarifas o emitir moneda no son funciones del comprador."),
    ("V", "Los dos flujos del mercado: bienes hacia los demandantes, dinero hacia los oferentes."),
    ("F", "Corrección: las acciones se compran y venden en el mercado financiero."),
    ("V", "Mercado internacional: intercambio con otros países."),
    ("F", "Corrección: la regulación existe precisamente para vigilar las tarifas y proteger al usuario."),
    ("precio", "Expresión monetaria del valor."),
    ("internacional", "Mercado internacional: intercambio con otros países."),
    ("1-C; 2-E; 3-A; 4-D; 5-B", "Demandante (C), oferente (E), mercado financiero (A), mercado de trabajo (D), mercado internacional (B). Cada letra se usa una sola vez."),
    ("(a) Castilla, con S/12.00; (b) a más vendedores corresponde un precio menor; (c) porque la comparación revela dónde obtiene más valor por su dinero y presiona a los vendedores a ofrecer precios justos",
     "(a) Primera fila. (b) Relación inversa entre vendedores y precio en la tabla. (c) La información permite decidir mejor; se admite cualquier explicación equivalente."),
    ("Respuesta esperada",
     "(a) mercado local de bienes; (b) mercado internacional de bienes; (c) mercado de factores (trabajo); (d) mercado financiero; (e) mercado virtual; (f) mercado de factores (capital e inmuebles). Cada clasificación vale 0.5."),
    ("Respuesta esperada",
     "(a) La primera se acerca a la competencia perfecta (producto igual, competencia por precio); la segunda, a la competencia monopolística (producto diferenciado). (b) La primera ajusta su precio y su costo; la segunda innova en recetas, presentación y atención. (c) El comprador gana: recibe opciones, precios razonables y mejor calidad; las panaderías que atienden bien también ganan clientes."),
    ("Respuesta esperada",
     "El comprador perdería: pagaría más por el mismo producto sin poder comparar. Ese acuerdo contra la libre competencia es sancionado por INDECOPI; por eso se dice que la información, la comparación y las autoridades de competencia protegen el bolsillo del consumidor."),
    ("Respuesta esperada",
     "Porque en él las partes se comunican con precios, calidad y preferencias: el vendedor muestra y ajusta su oferta; el comprador compara, pregunta y decide. La «conversación» termina en precios y cantidades que cambian cada día según la escasez y la abundancia."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 05 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: el mercado y sus elementos.</strong> Los cuatro elementos del mercado alimentan tres clasificaciones (por lo que se intercambia, por la competencia y por el espacio) que terminan en los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m05c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="280" y="14" width="220" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">EL MERCADO</text>
        <line x1="390" y1="56" x2="390" y2="78" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m05c)"/>
        <rect x="190" y="80" width="400" height="66" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">ELEMENTOS</text>
        <text x="390" y="122" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">demandantes · oferentes · bien o servicio · precio · dinero y flujos opuestos</text>
        <line x1="390" y1="146" x2="230" y2="178" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m05c)"/>
        <line x1="390" y1="146" x2="390" y2="178" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m05c)"/>
        <line x1="390" y1="146" x2="550" y2="178" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m05c)"/>
        <rect x="40" y="180" width="220" height="110" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="150" y="200" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">POR LO QUE SE</text>
        <text x="150" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">INTERCAMBIA</text>
        <text x="150" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">bienes y servicios</text>
        <text x="150" y="254" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">factores de producción</text>
        <text x="150" y="270" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">financiero</text>
        <rect x="280" y="180" width="220" height="110" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="390" y="200" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">POR LA</text>
        <text x="390" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">COMPETENCIA</text>
        <text x="390" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">perfecta · monopolística</text>
        <text x="390" y="254" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">oligopolio · monopolio</text>
        <text x="390" y="270" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">(con frecuencia regulado)</text>
        <rect x="520" y="180" width="220" height="110" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="630" y="200" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">POR EL</text>
        <text x="630" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">ESPACIO</text>
        <text x="630" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">local · regional · nacional</text>
        <text x="630" y="254" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">internacional · virtual</text>
        <text x="630" y="270" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">(internet)</text>
        <line x1="150" y1="290" x2="330" y2="322" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m05c)"/>
        <line x1="390" y1="290" x2="390" y2="322" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m05c)"/>
        <line x1="630" y1="290" x2="450" y2="322" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m05c)"/>
        <rect x="200" y="324" width="380" height="52" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="344" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="362" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">mercado central · pollerías · Catacaos · agroexportación · BVL · INDECOPI protege</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El flujo del mercado, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) dos cajas, demandantes y oferentes; (2) flecha superior del dinero y flecha inferior de los bienes y servicios; (3) el precio en el centro como señal que coordina; (4) completar con un ejemplo de la sección (la compra de limón). Esquema didáctico.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Flujo del mercado para la pizarra">
        <defs>
          <marker id="m05d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="50" y="110" width="180" height="70" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="140" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">DEMANDANTES</text>
        <text x="140" y="160" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">compran y pueden pagar</text>
        <rect x="470" y="110" width="180" height="70" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="560" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">OFERENTES</text>
        <text x="560" y="160" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">venden el bien o servicio</text>
        <line x1="230" y1="120" x2="465" y2="120" stroke="#3c6e3c" stroke-width="2" marker-end="url(#m05d)"/>
        <text x="348" y="110" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">paso 2: DINERO →</text>
        <line x1="470" y1="172" x2="235" y2="172" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m05d)"/>
        <text x="352" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">← BIENES Y SERVICIOS</text>
        <rect x="290" y="212" width="120" height="40" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="350" y="237" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">PRECIO</text>
        <text x="350" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 3: el precio en el centro coordina ambas decisiones</text>
        <text x="140" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 1: dos cajas con los actores</text>
        <text x="80" y="304" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">paso 4: completar con un ejemplo de la sección (¿quién, qué, a cuánto?)</text>
        <text x="80" y="322" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema didáctico elaborado para la clase.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Dónde termina el mercado? ¿En la puerta de la plaza?" Concluir: el mercado es intercambio, no edificio.<br>'
         '☐ Conectar: en el tema anterior la empresa necesitaba vender; hoy se estudia dónde y con quién vende.<br>'
         '☐ Anunciar el tema: elementos del mercado y sus clasificaciones.'),
        ("Bloque 1<br>(12 min)",
         '☐ Elementos del mercado con la última compra de la sección: demandante, oferente, bien, precio.<br>'
         '☐ Dibujar los dos flujos: dinero y bienes y servicios en sentidos opuestos (Figura 2 de este documento).<br>'
         '☐ El precio como señal: escasez sube, abundancia baja.'),
        ("Bloque 2<br>(13 min)",
         '☐ Cuatro estructuras de competencia (Figura 2 de la separata): perfecta, monopolística, oligopolio, monopolio.<br>'
         '☐ Ejemplos peruanos: mercado central, pollerías, telefonía, agua potable regulada.<br>'
         '☐ Subrayar: la diferencia está en el número de vendedores y en la semejanza del producto.'),
        ("Bloque 3<br>(12 min)",
         '☐ Tres mercados por lo que se intercambia: bienes y servicios, factores y financiero.<br>'
         '☐ Clasificación guiada: seis operaciones dictadas al azar (pan, mozo, depósito, alquiler, corte de pelo, acciones).<br>'
         '☐ Verificar: cada estudiante clasifica una operación propia y la justifica.'),
        ("Bloque 4<br>(9 min)",
         '☐ Piura: mercado central, Catacaos por internet, agroexportación y la campaña de cosecha (mercado de trabajo).<br>'
         '☐ Cuidados al comprar en el mercado virtual: verificar al vendedor, comparar precios, guardar el comprobante.<br>'
         '☐ INDECOPI: protege la libre competencia y al consumidor; no fija precios.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Elementos del mercado (versión corta)",
         ["Elemento", "Quién o qué es", "Ejemplo"],
         [24, 40, 36],
         [
             ("Demandante", "Quien compra y puede pagar", "La familia que compra limón"),
             ("Oferente", "Quien vende", "El puesto del mercado"),
             ("Bien o servicio", "Lo que se intercambia", "Limón, corte de pelo"),
             ("Precio", "Expresión monetaria del valor", "S/4.50 el kilo"),
         ]),
        ("Tabla 3. Tipos según la competencia (versión corta)",
         ["Tipo", "Cómo se reconoce", "Ejemplo"],
         [28, 40, 32],
         [
             ("Competencia perfecta", "Muchos vendedores, producto igual", "Frutas del mercado"),
             ("Monopolística", "Muchos vendedores, producto distinto", "Pollerías"),
             ("Oligopolio", "Pocas empresas grandes", "Telefonía móvil"),
             ("Monopolio", "Un solo vendedor regulado", "Agua potable"),
         ]),
        ("Tabla 4. Tipos según lo que se intercambia (versión corta)",
         ["Mercado", "Qué se intercambia", "Qué se paga"],
         [30, 38, 32],
         [
             ("Bienes y servicios", "Productos y actividades", "Precios de cada compra"),
             ("Factores", "Trabajo, tierra, capital", "Sueldos, alquileres, intereses"),
             ("Financiero", "Dinero en el tiempo", "Intereses y rendimientos"),
         ]),
        ("Tabla 5. Tipos según el espacio (versión corta)",
         ["Espacio", "Ejemplo de Piura", "Cuidado del comprador"],
         [24, 42, 34],
         [
             ("Local", "Feria dominical", "Comparar entre puestos"),
             ("Internacional", "Mango agroexportado", "Calidad y requisitos del país destino"),
             ("Virtual", "Filigrana por internet", "Verificar al vendedor y guardar comprobante"),
         ]),
    ]
    errores = [
        "Reducir el mercado a un lugar físico. Corrección: el mercado es el intercambio; también funciona por internet y por teléfono.",
        "Intercambiar los papeles del demandante y del oferente. Corrección: quien compra demanda; quien vende ofrece.",
        "Confundir el oligopolio con el monopolio. Corrección: oligopolio son pocas empresas; monopolio es un solo vendedor.",
        "Olvidar que el trabajo se contrata en el mercado de factores. Corrección: el sueldo es el precio del trabajo.",
        "Creer que INDECOPI fija los precios. Corrección: protege la libre competencia y al consumidor; no fija precios.",
    ]
    preguntas = [
        "¿Qué elementos del mercado estuvieron presentes en la última compra de tu familia?",
        "¿Por qué los precios del mercado central son tan parecidos entre puestos?",
        "¿A qué mercado pertenece el trabajo que te gustaría tener cuando termines la escuela?",
        "¿Qué cuidados debe tener una familia al comprar por internet?",
    ]
    cotejo = [
        "Explicar qué es el mercado y nombrar sus elementos con ejemplos.",
        "Clasificar mercados según lo que se intercambia, la competencia y el espacio.",
        "Reconocer ejemplos peruanos y piuranos de cada tipo de mercado.",
        "Explicar cómo el precio coordina las decisiones de compradores y vendedores.",
        "Describir los cuidados del comprador en el mercado virtual.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar primero la caja central y pedir a la sección los cuatro elementos antes de mostrarlos; completar las tres clasificaciones con participación. Encerrar «el mercado es intercambio, no edificio» en un recuadro doble: es la idea que más cuesta separar del lugar físico.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que nombre el ejemplo concreto (¿quién, qué, a cuánto?) antes de cerrar el paso 4. Cerrar preguntando dónde comprarían un producto deseado y a qué tipo de mercado corresponde esa compra.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
