#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 01 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de pizarra y ensamblaje."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
import generar_tema11b as base
base.GRADO_CORTO = "2.º"
from generar_tema11b import practica_body, zona_docente_practica, VF
from generar_2do01 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body, CUE_A)
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos, dist_letras,
                      DOC_SEP, DOC_CUE, DOC_PRA, DOC_APU, SUB_SEP, SUB_CUE, SUB_PRA, SUB_APU)

TIPOS_POND = (
    [("Opción múltiple", "0.5")] * 8
    + [("Verdadero o falso con justificación", "0.5")] * 4
    + [("Completar", "1")] * 2
    + [("Relacionar columnas", "2"),
       ("Interpretación de tabla", "2"),
       ("Ejercicio aplicado (línea del tiempo del dinero)", "3"),
       ("Análisis de caso", "3"),
       ("Razonamiento (evolución del intercambio)", "1"),
       ("Razonamiento (actividades económicas)", "1")]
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

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 01 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El trueque es:", ["vender a crédito en la bodega.",
                                  "el intercambio directo de un bien por otro, sin dinero.",
                                  "pagar con tarjeta de débito.",
                                  "ahorrar en una alcancía."], "0.5")
    h += OM(2, "La «doble coincidencia de necesidades» significa que:", ["dos personas deben desear lo que la otra ofrece, al mismo tiempo.",
                                                                        "el dinero coincide con el precio del mercado.",
                                                                        "dos mercados abren al mismo tiempo.",
                                                                        "la oferta iguala a la demanda."], "0.5")
    h += OM(3, "Las primeras monedas acuñadas se atribuyen a:", ["Lidia, aproximadamente en el siglo VII a. C.",
                                                                "la colonia peruana.",
                                                                "los Estados Unidos del siglo XX.",
                                                                "la China del siglo XXI."], "0.5")
    h += OM(4, "El Banco Central de Reserva del Perú (BCRP):", ["imprime los libros de historia del país.",
                                                               "vende mango al exterior.",
                                                               "fija las rentas de los maestros.",
                                                               "emite la moneda y los billetes nacionales y custodia su valor."], "0.5")
    h += OM(5, "El orden cronológico correcto de las formas del dinero es:", ["moneda → trueque → billete.",
                                                                             "trueque → dinero mercancía → moneda → billete → dinero electrónico.",
                                                                             "billete → moneda → trueque.",
                                                                             "dinero electrónico → moneda → billete."], "0.5")
    h += OM(6, "La revolución agrícola consistió en:", ["usar máquinas en las fábricas.",
                                                       "crear los primeros bancos.",
                                                       "vender por internet.",
                                                       "dejar la recolección y comenzar a sembrar y domesticar animales."], "0.5")
    h += OM(7, "El ayni y la minka fueron:", ["impuestos de la colonia.",
                                             "monedas de cobre.",
                                             "instituciones de trabajo colectivo y recíproco andino.",
                                             "tiendas estatales."], "0.5")
    h += OM(8, "Son actividades de servicios:", ["la pesca artesanal y la minería.",
                                                "la fabricación de cemento y ladrillos.",
                                                "la educación, la banca y el turismo.",
                                                "la extracción de cobre."], "0.5")
    h += VF(9, "Las monedas de metal aparecieron antes que los billetes de papel.")
    h += VF(10, "En el Perú prehispánico el Estado acuñó monedas de plata para el comercio.")
    h += VF(11, "La revolución industrial eliminó a la agricultura de la economía peruana.")
    h += VF(12, "La agroexportación de mango es una actividad económica actual del norte del Perú.")
    h += AP(13, "Completa: Intercambiar un bien por otro bien sin usar dinero se llama " + LINEA() + ".", "1")
    h += AP(14, "Completa: La entidad que emite la moneda y los billetes del Perú es el " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Trueque ( )</td><td>A. Intercambio directo de bien por bien.</td></tr>'
           '<tr><td>2. Moneda ( )</td><td>B. Metal acuñado con valor oficial.</td></tr>'
           '<tr><td>3. Billete ( )</td><td>C. Papel impreso con valor oficial.</td></tr>'
           '<tr><td>4. Dinero bancario ( )</td><td>D. Depósitos y transferencias en entidades financieras.</td></tr>'
           '<tr><td>5. Dinero electrónico ( )</td><td>E. Pagos con billetera móvil o transferencia digital.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Época</th><th>Actividad típica de Piura</th><th>Producto</th><th>Forma de intercambio</th></tr>\n'
              '        <tr><td>Prehispánica</td><td>Agricultura y cerámica</td><td>Cerámica Vicús</td><td>Changas</td></tr>'
              '<tr><td>Colonial</td><td>Comercio con moneda</td><td>Plata</td><td>Moneda de plata</td></tr>'
              '<tr><td>Siglo XX</td><td>Petróleo y agricultura</td><td>Petróleo de Talara</td><td>Moneda y billete</td></tr>'
              '<tr><td>Actualidad</td><td>Agroexportación y turismo</td><td>Mango, banano</td><td>Dinero bancario y electrónico</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de etapas económicas de Piura y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué forma de intercambio corresponde a la etapa prehispánica? (0.5) (b) ¿Entre qué épocas apareció por primera vez el billete en la tabla? (0.5) (c) Explica una diferencia entre el intercambio de la época colonial y el de la actualidad. (1)</p>\n')
    h += AP(17, "Un estudiante prepara una exposición con estos hechos desordenados: (1) se crean billeteras móviles de pago; (2) se practica el trueque en pequeñas comunidades; (3) Lidia acuña las primeras monedas; (4) circula el billete de papel; (5) la sal y el cacao funcionan como dinero mercancía. (a) Ordena los hechos del 1 al 5 en orden cronológico. (1.5) (b) Escribe qué problema resolvió el paso de trueque a dinero mercancía. (1) (c) ¿Qué aporta el dinero electrónico respecto al billete? (0.5)", "3")
    h += AP(18, "Un pescador de Paita tiene pescado y quiere maíz; un agricultor de la sierra piurana tiene maíz y quiere cerámica de Chulucanas; el ceramista quiere pescado. (a) Explica por qué con trueque puro el intercambio se complica. (1) (b) Muestra cómo el dinero resuelve las tres necesidades con dos ventas. (1.5) (c) ¿Qué función del dinero hace posible esta solución? (0.5)", "3")
    h += AP(19, "¿Por qué el trueque sigue apareciendo entre vecinos y en algunas ferias aunque hoy exista el dinero?", "1")
    h += AP(20, "Explica por qué cada nueva etapa de actividades económicas se suma a las anteriores y no las reemplaza.", "1")
    return h


SOL_A = [
    ("B", "El trueque intercambia bien por bien sin dinero; crédito, tarjeta y alcancía no lo definen."),
    ("A", "Doble coincidencia: cada participante debe desear lo que el otro ofrece, al mismo tiempo."),
    ("A", "Las primeras monedas se atribuyen a Lidia, aproximadamente en el siglo VII a. C."),
    ("D", "El BCRP emite la moneda y los billetes nacionales y custodia su valor."),
    ("B", "Orden correcto: trueque, dinero mercancía, moneda, billete, dinero electrónico."),
    ("D", "La revolución agrícola: sembrar la tierra y domesticar animales en lugar de solo recolectar."),
    ("C", "Ayni y minka fueron trabajo colectivo y recíproco; no impuestos, monedas ni tiendas."),
    ("C", "Educación, banca y turismo atienden necesidades sin producir bienes materiales."),
    ("V", "La moneda acuñada es anterior al billete de papel."),
    ("F", "No existió moneda estatal prehispánica. Corrección: el intercambio se organizó con changas y trabajo colectivo; la moneda llegó con la colonia."),
    ("F", "Las etapas se suman. Corrección: la agricultura sigue existiendo junto a la industria y los servicios."),
    ("V", "El mango agroexportable es una actividad económica actual del norte del Perú."),
    ("trueque", "Intercambio directo de bien por bien."),
    ("Banco Central de Reserva del Perú", "Se admite también la sigla BCRP."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Trueque (A), moneda (B), billete (C), dinero bancario (D), dinero electrónico (E). Cada letra se usa una sola vez."),
    ("(a) changas entre costa y sierra; (b) entre el siglo XX (moneda y billete) y la actualidad; (c) en la colonia se pagaba con moneda de plata; hoy se paga con dinero bancario y electrónico, más rápido y registrado",
     "(a) La tabla indica «Changas» para la etapa prehispánica. (b) El billete aparece en la fila del siglo XX. (c) Cualquier diferencia equivalente sobre forma de pago, velocidad o registro."),
    ("Respuesta esperada",
     "(a) Orden: (2) trueque, (5) dinero mercancía, (3) monedas de Lidia, (4) billete, (1) billeteras móviles. (b) Resolvió la doble coincidencia de necesidades: una mercancía aceptada por todos intermedia el intercambio. (c) El dinero electrónico agrega velocidad y registro; no exige billetes físicos."),
    ("Respuesta esperada",
     "(a) Con trueque puro se necesita doble coincidencia: el pescador no desea cerámica y el agricultor no desea pescado; las tres partes no pueden cruzar sus deseos por parejas. (b) El ceramista compra pescado al pescador (1); el pescador compra maíz al agricultor (2): todos quedan atendidos. (c) La función de medio de cambio aceptado por todos."),
    ("Respuesta esperada",
     "El trueque sigue siendo práctico entre conocidos que se conocen los productos y las necesidades; en ferias locales permite mover excedentes sin efectivo. Es la forma más antigua del intercambio y reaparece como ayuda mutua o venta directa, aunque el dinero sea la forma general del intercambio."),
    ("Respuesta esperada",
     "Los servicios necesitan de la agricultura para alimentarse y de la artesanía e industria para producir bienes; cada etapa añade actividades y especialización, pero ninguna borra la anterior: en Piura conviven chacra, taller, mercado, refinería y hoteles."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 01 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El dinero mercancía fue:", ["el nombre del primer billete peruano.",
                                           "una mercancía aceptada por todos que intermedia el intercambio, como la sal o el cacao.",
                                           "una cuenta de ahorros antigua.",
                                           "el impuesto colonial."], "0.5")
    h += OM(2, "En la colonia, el comercio del virreinato peruano circulaba sobre todo con:", ["billetes del BCRP.", "cheques de viajero.", "moneda de plata.", "billeteras móviles."], "0.5")
    h += OM(3, "El petróleo de Talara se convirtió en actividad importante de Piura en:", ["la etapa prehispánica.", "el período del trueque.", "la etapa de recolección.", "la época republicana."], "0.5")
    h += OM(4, "Un ejemplo de artesanía histórica de Piura es:", ["la cerámica Vicús.", "el billete de un sol.", "el depósito bancario.", "la aplicación de pagos."], "0.5")
    h += OM(5, "La doble coincidencia de necesidades es el problema central del:", ["banco.", "trueque.", "billete.", "interés."], "0.5")
    h += OM(6, "La especialización en oficios como la cerámica y el tejido apareció con:", ["la recolección.", "la caza.", "la artesanía.", "la banca electrónica."], "0.5")
    h += OM(7, "El dinero bancario incluye:", ["los depósitos y transferencias en entidades financieras.", "solo las monedas antiguas.", "el trueque de la feria.", "la sal y las conchas."], "0.5")
    h += OM(8, "De la lista, la actividad de servicios es:", ["la pesca artesanal.", "la minería del cobre.", "la fabricación de ladrillos.", "el transporte y el turismo."], "0.5")
    h += VF(9, "El trueque desapareció por completo del Perú.")
    h += VF(10, "La moneda facilitó fijar precios y comparar valores entre productos distintos.")
    h += VF(11, "La cerámica de Chulucanas es un ejemplo actual de artesanía piurana.")
    h += VF(12, "El BCRP fue creado antes de la llegada de los españoles al Perú.")
    h += AP(13, "Completa: El dinero registrado en depósitos y transferencias se llama dinero " + LINEA() + ".", "1")
    h += AP(14, "Completa: En el mundo andino, el " + LINEA() + " fue una forma de trabajo colectivo y recíproco.", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Dinero mercancía ( )</td><td>A. Sal y cacao intermedios del intercambio.</td></tr>'
           '<tr><td>2. Colonia ( )</td><td>B. Circulación de moneda de plata.</td></tr>'
           '<tr><td>3. Revolución industrial ( )</td><td>C. Máquinas y fábricas.</td></tr>'
           '<tr><td>4. Actualidad ( )</td><td>D. Pagos con billetera móvil.</td></tr>'
           '<tr><td>5. Vicús ( )</td><td>E. Cerámica prehispánica de Piura.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Generación</th><th>Forma de pago habitual</th><th>Actividad económica</th></tr>\n'
              '        <tr><td>Bisabuelos (hace 80 años)</td><td>Monedas y canjes en la chacra</td><td>Agricultura</td></tr>'
              '<tr><td>Abuelos (hace 50 años)</td><td>Billetes y monedas</td><td>Agricultura y comercio</td></tr>'
              '<tr><td>Padres (hace 20 años)</td><td>Efectivo y depósitos</td><td>Comercio y servicios</td></tr>'
              '<tr><td>Hoy</td><td>Transferencias y billeteras móviles</td><td>Servicios y agroexportación</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa cómo cambió el pago en una familia de Piura y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué forma de pago usaban los bisabuelos además de las monedas? (0.5) (b) ¿En qué generación aparece el depósito bancario? (0.5) (c) Explica una relación entre la forma de pago de cada época y la actividad económica correspondiente. (1)</p>\n')
    h += AP(17, "Ordena la línea del tiempo con estos seis hitos: (1) changas entre costa y sierra; (2) billete del sol; (3) cerámica Vicús y changas prehispánicas; (4) billeteras móviles; (5) moneda de plata colonial; (6) fábricas industriales. (a) Escribe el orden cronológico correcto. (1.5) (b) Indica qué hito pertenece a la etapa de industria. (0.5) (c) Escribe el problema del trueque que resolvió la moneda. (1)", "3")
    h += AP(18, "Una artesana de Catacaos vendía filigrana solo en efectivo en la feria; ahora recibe transferencias de clientes de otras ciudades. (a) Identifica las dos formas de dinero que usa. (1) (b) Menciona una ventaja y un cuidado nuevo que exige el pago electrónico. (1) (c) ¿A qué etapa de actividades económicas pertenece su taller? (0.5) ¿Y la agencia donde recibe la transferencia? (0.5)", "3")
    h += AP(19, "¿Por qué una moneda nacional uniforme facilita el comercio entre regiones que antes solo practicaban el trueque?", "1")
    h += AP(20, "¿Qué actividad económica de tu familia pertenece a una etapa antigua y cuál a una moderna? Explica con la clasificación del tema.", "1")
    return h


SOL_B = [
    ("B", "El dinero mercancía es una mercancía aceptada por todos que intermedia el intercambio; billete, cuenta e impuesto no lo definen."),
    ("C", "En la colonia circuló la moneda de plata; el BCRP, los cheques modernos y las billeteras no existían."),
    ("D", "Talara se volvió actividad petrolera en la época republicana."),
    ("A", "La cerámica Vicús es la artesanía histórica de Piura."),
    ("B", "La doble coincidencia de necesidades es el límite central del trueque."),
    ("C", "La artesanía surge con la especialización en oficios cuando la agricultura produce excedentes."),
    ("A", "El dinero bancario son depósitos y transferencias en entidades financieras."),
    ("D", "Transporte y turismo atienden necesidades sin producir bienes materiales."),
    ("F", "Reaparece en ferias, canjes y ayuda mutua. Corrección: el trueque sigue apareciendo entre vecinos aunque el dinero sea la forma general."),
    ("V", "La unidad de cuenta permite fijar precios y comparar valores."),
    ("V", "Chulucanas mantiene viva la artesanía de la cerámica."),
    ("F", "El BCRP se creó en 1922. Corrección: fue creado en el siglo XX, siglos después de la llegada de los españoles (1532)."),
    ("bancario", "Dinero bancario: depósitos y transferencias."),
    ("ayni", "Se admite también minka."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Dinero mercancía (A), colonia (B), revolución industrial (C), actualidad (D), Vicús (E). Cada letra se usa una sola vez."),
    ("(a) canjes en la chacra (trueque); (b) en la generación de los padres; (c) a medida que la actividad pasa de la agricultura a los servicios, el pago pasa de canjes y efectivo a depósitos y transferencias",
     "(a) La tabla indica canjes además de monedas. (b) La fila de los padres menciona depósitos. (c) Cualquier relación equivalente entre forma de pago y actividad."),
    ("Respuesta esperada",
     "(a) Orden: (3) Vicús y changas prehispánicas, (1) changas costa–sierra, (5) moneda de plata colonial, (2) billete del sol, (6) fábricas industriales, (4) billeteras móviles. (b) El hito (6), las fábricas. (c) Resolvió la negociación producto por producto y la doble coincidencia: con moneda todos pueden comprar y vender."),
    ("Respuesta esperada",
     "(a) Efectivo (monedas y billetes) en la feria y dinero bancario-electrónico (transferencia). (b) Ventaja: alcance a más clientes y registro del pago; cuidado: verificar el destinatario, guardar el comprobante y no compartir datos. (c) El taller es artesanía; la agencia es servicio financiero."),
    ("Respuesta esperada",
     "Con una moneda común, cualquier productor vende a cualquier comprador sin negociar equivalencias producto por producto; los precios en soles permiten comparar y el comercio entre regiones crece, superando los límites del trueque."),
    ("Respuesta esperada",
     "Ejemplo: la venta en el mercado es comercio (etapa antigua); el pago con billetera móvil o el trabajo en una agencia bancaria pertenece a la etapa moderna de servicios. Se admite cualquier par de ejemplos propios correctamente clasificados."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 01 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "Que el dinero sirva como reserva de valor significa:", ["que el dinero pierde valor con el tiempo.",
                                                                       "que permite guardar valor para el futuro.",
                                                                       "que el precio siempre sube.",
                                                                       "que se transforma en trueque."], "0.5")
    h += OM(2, "La primera ciudad española del Perú, fundada en 1532 en la actual región de Piura, fue:", ["Cusco.", "Trujillo.", "Arequipa.", "San Miguel de Piura."], "0.5")
    h += OM(3, "La revolución industrial introdujo:", ["máquinas y fábricas.", "el trueque regional.", "la recolección de frutos.", "la caza de animales."], "0.5")
    h += OM(4, "En las changas andinas se intercambiaban productos:", ["de fábricas modernas.", "de una sola chacra.", "de distintos pisos ecológicos.", "con garantía escrita."], "0.5")
    h += OM(5, "El comercio consiste en:", ["extraer minerales del subsuelo.", "poner en contacto a productores y compradores.", "fabricar maquinaria pesada.", "sembrar maíz en la chacra."], "0.5")
    h += OM(6, "Un ejemplo de servicio en Piura es:", ["el hotel de Máncora.", "el mango agroexportado.", "la cerámica de Chulucanas.", "el petróleo de Talara."], "0.5")
    h += OM(7, "El dinero electrónico se caracteriza por:", ["ser la primera forma de dinero.", "exigir billetes físicos.", "permitir pagos con billeteras móviles y transferencias.", "ser una variante del trueque."], "0.5")
    h += OM(8, "De estas actividades, la industrial es:", ["la venta en la feria dominical.", "la pesca artesanal.", "el turismo rural.", "la fabricación de ladrillos."], "0.5")
    h += VF(9, "El dinero facilita la comparación de valores mediante los precios.")
    h += VF(10, "La cerámica Vicús pertenece a la etapa colonial.")
    h += VF(11, "La agroexportación de mango es una actividad económica actual de Piura.")
    h += VF(12, "Cada nueva etapa de actividades económicas reemplaza por completo a las anteriores.")
    h += AP(13, "Completa: El dinero es aceptado por todos como medio de cambio, unidad de cuenta y " + LINEA() + " de valor.", "1")
    h += AP(14, "Completa: La etapa caracterizada por el uso de máquinas y fábricas es la revolución " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Trueque ( )</td><td>A. Intercambio directo de bien por bien.</td></tr>'
           '<tr><td>2. Moneda ( )</td><td>B. Metal acuñado con valor oficial.</td></tr>'
           '<tr><td>3. Dinero bancario ( )</td><td>C. Depósitos y transferencias.</td></tr>'
           '<tr><td>4. Agroexportación ( )</td><td>D. Venta agrícola al exterior.</td></tr>'
           '<tr><td>5. Servicios ( )</td><td>E. Turismo, banca y educación.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Punto de venta</th><th>Producto</th><th>Formas de pago aceptadas</th></tr>\n'
              '        <tr><td>Puesto del mercado</td><td>Frutas y verduras</td><td>Efectivo</td></tr>'
              '<tr><td>Feria dominical</td><td>Canjes de semillas</td><td>Efectivo o canje</td></tr>'
              '<tr><td>Tienda con RUC</td><td>Útiles escolares</td><td>Efectivo, tarjeta y transferencia</td></tr>'
              '<tr><td>Artesano que vende por internet</td><td>Filigrana de Catacaos</td><td>Transferencia y billetera móvil</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las formas de pago en cuatro puntos de venta de Piura y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué punto de venta aún acepta trueque y en qué consiste ese pago? (0.5) (b) ¿Qué puntos usan dinero bancario o electrónico? (0.5) (c) Ordena los cuatro puntos según la línea del tiempo del dinero, del pago más antiguo al más reciente. (1)</p>\n')
    h += AP(17, "Para una exposición, un estudiante debe ordenar estos hechos: (1) refinería de Talara en operación; (2) cerámica Vicús; (3) billete del sol; (4) changas entre costa y sierra; (5) moneda de plata colonial; (6) agroexportación de mango. (a) Ordena cronológicamente. (1.5) (b) ¿Qué hechos pertenecen a Piura? (0.5) (c) ¿Qué problema del trueque resolvió la moneda de plata? (1)", "3")
    h += AP(18, "En un mercado de Piura, una vendedora de jugos cobra en efectivo, acepta transferencia y a veces fi a sus clientes fieles. (a) Identifica cada forma de pago y clasifícala según la línea del dinero. (1) (b) ¿Qué cuidado debe tener con el fiado y con la transferencia? (1) (c) ¿A qué etapa de actividades económicas pertenece su puesto y qué etapa representa el banco que recibe su transferencia? (1)", "3")
    h += AP(19, "¿Por qué el trueque fue suficiente en comunidades pequeñas pero insuficiente para el comercio de una ciudad?", "1")
    h += AP(20, "¿Qué le enseña la historia del dinero sobre la importancia de registrar los pagos de hoy?", "1")
    return h


SOL_C = [
    ("B", "La reserva de valor permite guardar valor para el futuro; las otras opciones no describen la función."),
    ("D", "San Miguel de Piura, fundada en 1532, es considerada la primera ciudad española del Perú."),
    ("A", "La revolución industrial introdujo máquinas y fábricas."),
    ("C", "Las changas intercambian productos de costa y sierra, es decir, de distintos pisos ecológicos."),
    ("B", "El comercio conecta productores y compradores; extraer, fabricar y sembrar son otras actividades."),
    ("A", "El hotel es un servicio; mango, cerámica y petróleo son bienes producidos."),
    ("C", "El dinero electrónico opera con billeteras móviles y transferencias."),
    ("D", "La fabricación de ladrillos es producción a gran escala; feria, pesca y turismo no son industria."),
    ("V", "La unidad de cuenta fija precios y permite comparar valores."),
    ("F", "Vicús es prehispánico. Corrección: la cerámica Vicús pertenece a la etapa prehispánica, siglos antes de la colonia."),
    ("V", "El mango agroexportable es una actividad económica actual de la región."),
    ("F", "Las etapas se suman. Corrección: la agricultura, la artesanía y el comercio siguen existiendo junto a la industria y los servicios."),
    ("reserva", "Reserva de valor: guardar valor para el futuro."),
    ("industrial", "Revolución industrial: máquinas y fábricas."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Trueque (A), moneda (B), dinero bancario (C), agroexportación (D), servicios (E). Cada letra se usa una sola vez."),
    ("(a) la feria dominical: acepta canje de semillas, es decir, trueque; (b) la tienda con RUC y el artesano por internet; (c) feria (canje) → puesto del mercado (efectivo) → tienda con RUC (tarjeta y transferencia) → artesano por internet (billetera móvil)",
     "(a) El canje de la feria es trueque. (b) Ambos aceptan transferencia o billetera móvil, formas del dinero bancario y electrónico. (c) Orden según la forma de pago más antigua a la más reciente; se admite orden equivalente bien justificado."),
    ("Respuesta esperada",
     "(a) Orden: (2) cerámica Vicús, (4) changas, (5) moneda de plata colonial, (3) billete del sol, (1) refinería de Talara, (6) agroexportación de mango. (b) Todos los hitos excepto el billete y la moneda general son de Piura; se admite cualquier selección bien justificada centrada en Vicús, changas, Talara y mango. (c) La moneda eliminó la negociación producto por producto y la exigencia de desear lo que el otro ofrece."),
    ("Respuesta esperada",
     "(a) Efectivo (billetes y monedas), transferencia (dinero bancario-electrónico) y fiado (crédito informal, no es dinero). (b) Fiado: registrar cada deuda con fecha para no romper el presupuesto; transferencia: verificar el destinatario y guardar el comprobante. (c) El puesto de jugos es comercio; el banco es un servicio financiero."),
    ("Respuesta esperada",
     "En una comunidad pequeña, pocos productos y conocidos facilitan coincidir en deseos; en una ciudad, la enorme variedad de productos y personas hace casi imposible que dos partes deseen exactamente lo que la otra ofrece, y por eso el dinero es indispensable."),
    ("Respuesta esperada",
     "Cada forma del dinero mejoró el registro del intercambio: la moneda fijó valores, el billete contó montos y el dinero bancario-electrónico deja comprobante. Registrar los pagos de hoy (boleta, comprobante de transferencia) sigue esa misma lógica histórica: proteger la decisión económica."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 01 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: la historia del intercambio.</strong> Dos caminos paralelos: las formas del dinero (del trueque al dinero electrónico) y la evolución de las actividades económicas (de la agricultura a los servicios). Ambos terminan en el Perú y en Piura de hoy. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m01c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="270" y="14" width="240" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">HISTORIA DEL INTERCAMBIO</text>
        <line x1="330" y1="56" x2="230" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m01c)"/>
        <line x1="450" y1="56" x2="550" y2="92" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m01c)"/>
        <rect x="40" y="94" width="300" height="180" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="190" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">FORMAS DEL DINERO</text>
        <text x="190" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">1. Trueque: bien por bien (límite: doble coincidencia)</text>
        <text x="190" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">2. Dinero mercancía: sal, cacao, conchas</text>
        <text x="190" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">3. Moneda acuñada: Lidia (s. VII a. C.), plata colonial</text>
        <text x="190" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">4. Billete: papel con valor oficial (sol)</text>
        <text x="190" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">5. Bancario y electrónico: depósitos, billeteras</text>
        <text x="190" y="248" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">Funciones: cambio · unidad de cuenta · reserva</text>
        <rect x="440" y="94" width="300" height="180" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="590" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">ACTIVIDADES ECONÓMICAS</text>
        <text x="590" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">1. Recolección y caza</text>
        <text x="590" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">2. Agricultura: siembra y domesticación</text>
        <text x="590" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">3. Artesanía: oficios especializados</text>
        <text x="590" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">4. Comercio → 5. Industria: máquinas y fábricas</text>
        <text x="590" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">6. Servicios: banca, turismo, telecomunicaciones</text>
        <text x="590" y="248" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">Cada etapa se suma a las anteriores</text>
        <line x1="190" y1="274" x2="330" y2="316" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m01c)"/>
        <line x1="590" y1="274" x2="450" y2="316" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m01c)"/>
        <rect x="220" y="318" width="340" height="54" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="338" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="356" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Vicús · Catacaos · mercado · Talara · agroexportación · banca</text>
        <text x="390" y="390" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">BCRP (1922) emite la moneda nacional y custodia su valor</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La línea del tiempo del dinero, dibujada paso a paso.</strong> Cómo dibujarla en la pizarra: (1) eje horizontal del tiempo con cinco marcas; (2) colocar los hitos: trueque, dinero mercancía, moneda, billete, dinero electrónico; (3) flechas entre hitos con el problema que resuelve cada paso; (4) leer la lección: la función del dinero no cambia, cambia su forma. Esquema didáctico.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Línea del tiempo del dinero para la pizarra">
        <defs>
          <marker id="m01d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="50" y1="200" x2="660" y2="200" stroke="#20242c" stroke-width="1.8" marker-end="url(#m01d)"/>
        <text x="60" y="230" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 1: eje del tiempo</text>
        <rect x="70" y="150" width="100" height="36" rx="6" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="120" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">Trueque</text>
        <rect x="210" y="150" width="100" height="36" rx="6" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="260" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">Dinero</text>
        <text x="260" y="180" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">mercancía</text>
        <rect x="350" y="150" width="100" height="36" rx="6" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="400" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">Moneda</text>
        <rect x="490" y="150" width="100" height="36" rx="6" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="540" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#5b3d86">Billete</text>
        <rect x="580" y="70" width="110" height="44" rx="6" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="635" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">Dinero</text>
        <text x="635" y="103" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">electrónico</text>
        <line x1="170" y1="168" x2="206" y2="168" stroke="#20242c" stroke-width="1.4" marker-end="url(#m01d)"/>
        <line x1="310" y1="168" x2="346" y2="168" stroke="#20242c" stroke-width="1.4" marker-end="url(#m01d)"/>
        <line x1="450" y1="168" x2="486" y2="168" stroke="#20242c" stroke-width="1.4" marker-end="url(#m01d)"/>
        <line x1="590" y1="186" x2="630" y2="118" stroke="#20242c" stroke-width="1.4" marker-end="url(#m01d)"/>
        <text x="190" y="145" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">resuelve la doble coincidencia</text>
        <text x="330" y="145" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">valor verificado</text>
        <text x="470" y="145" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">transporta montos</text>
        <text x="560" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">velocidad + registro</text>
        <text x="640" y="230" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 2 y 3: hitos y flechas</text>
        <text x="80" y="286" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#3c6e3c">paso 4: leer la lección — la función del dinero no cambia (cambiar, medir, guardar); cambia su forma</text>
        <text x="80" y="306" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema didáctico; fechas aproximadas de referencia general.</text>
      </svg>
    </figure>'''


def apuntes_body():
    b = ['  <section class="parte parte-primera" id="apuntes">\n']
    b.append('    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente lleva a la pizarra durante la clase del Tema 01: la secuencia sugerida con apuntes por checks, el mapa conceptual del tema, los gráficos esenciales para dibujar en la pizarra y las tablas cortas comparativas. No sustituye a la separata: el estudiante estudia con separata.html, practica con cuestionario.html y se evalúa con practica_A.html, practica_B.html o practica_C.html.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>1. Secuencia de la clase y apuntes por checks</h3>\n')
    b.append('    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al cerrar el bloque. Los tiempos son orientativos y se ajustan al ritmo de la sección.</p>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 1. Guion de la clase por bloques (apuntes por checks)</caption>\n')
    b.append('      <tr><th style="width:16%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:11%;">Marca al cerrar</th></tr>\n')
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Cómo comprarías tu desayuno si el dinero no existiera?" Concluir: sin dinero todo se vuelve trueque y el intercambio se complica.<br>'
         '☐ Conectar con 1.º: el intercambio y el dinero estudiados como herramientas actuales; hoy se añade su historia.<br>'
         '☐ Anunciar el tema: del trueque al dinero electrónico y la evolución de las actividades económicas.'),
        ("Bloque 1<br>(12 min)",
         '☐ Definir el trueque con ejemplos: maíz por pescado, sal por papas.<br>'
         '☐ Límites en la pizarra: doble coincidencia de necesidades, división del valor, perecibilidad.<br>'
         '☐ Precisión: el ayni y la minka fueron trabajo colectivo, no trueque de bienes.'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar la línea del dinero (separata, Figura 1): mercancía → moneda → billete → bancario → electrónico.<br>'
         '☐ Hitos clave: monedas de Lidia (s. VII a. C.), moneda de plata colonial, BCRP creado en 1922.<br>'
         '☐ Funciones del dinero: medio de cambio, unidad de cuenta y reserva de valor.'),
        ("Bloque 3<br>(12 min)",
         '☐ Evolución de las actividades: recolección → agricultura → artesanía → comercio → industria → servicios.<br>'
         '☐ Subrayar: cada etapa se suma; la agricultura sigue viva junto a los servicios.<br>'
         '☐ Aplicar: clasificar cinco negocios del distrito según la etapa a la que pertenecen.'),
        ("Bloque 4<br>(9 min)",
         '☐ Aplicar a Piura: Vicús, San Miguel de Piura (1532), Catacaos, Talara y la agroexportación de mango.<br>'
         '☐ Comparar el mercado de ayer y de hoy con la Tabla 5 de este documento.<br>'
         '☐ Reforzar hábitos: pedir boleta y registrar cada pago electrónico.'),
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
    b.append('    <p>Uso en pizarra: dibujar primero la caja central y preguntar a la sección cuáles son las dos historias paralelas (la del dinero y la de las actividades); completar cada columna con participación. Encerrar «cada etapa se suma a las anteriores» en un recuadro doble: es la idea que más se olvida al contar la historia económica.</p>\n')
    b.append('    <h3>3. Gráficos esenciales para la pizarra</h3>\n')
    b.append(figura2_apu())
    b.append('\n')
    b.append('    <p>Indicación de dibujo: pedir a la sección que proponga el problema que resuelve cada flecha antes de escribirlo (doble coincidencia, verificación del valor, transporte de montos, velocidad y registro). Cerrar preguntando qué forma de pago usa cada familia del aula y dónde se ubica en la línea del tiempo.</p>\n')
    b.append('    <h3>4. Tablas cortas para copiar en la pizarra</h3>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 2. Formas del dinero (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Forma</th><th style="width:36%;">Qué es</th><th style="width:36%;">Ejemplo</th></tr>\n')
    b.append('<tr><td>Trueque</td><td>Intercambio de bien por bien</td><td>Sal por papas</td></tr>\n')
    b.append('<tr><td>Dinero mercancía</td><td>Mercancía aceptada por todos</td><td>Sal, cacao, conchas</td></tr>\n')
    b.append('<tr><td>Moneda</td><td>Metal acuñado con valor oficial</td><td>Real de a ocho</td></tr>\n')
    b.append('<tr><td>Billete</td><td>Papel con valor oficial</td><td>Billete del sol</td></tr>\n')
    b.append('<tr><td>Bancario y electrónico</td><td>Depósitos, transferencias, billeteras</td><td>Pago con transferencia</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 3. Límites del trueque (versión corta)</caption>\n')
    b.append('<tr><th style="width:40%;">Límite</th><th style="width:60%;">Consecuencia</th></tr>\n')
    b.append('<tr><td>Doble coincidencia de necesidades</td><td>Nadie puede comprar si el otro no desea su producto</td></tr>\n')
    b.append('<tr><td>Bienes indivisibles</td><td>No se puede pagar media vaca con sal</td></tr>\n')
    b.append('<tr><td>Valor negociado</td><td>Cada intercambio discute su equivalencia</td></tr>\n')
    b.append('<tr><td>Perecibilidad</td><td>El producto se daña si el cambio demora</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 4. Etapas de las actividades económicas (versión corta)</caption>\n')
    b.append('<tr><th style="width:22%;">Etapa</th><th style="width:40%;">Actividad</th><th style="width:38%;">Ejemplo de Piura</th></tr>\n')
    b.append('<tr><td>Agricultura</td><td>Cultivar y criar</td><td>Chacra de mango</td></tr>\n')
    b.append('<tr><td>Artesanía</td><td>Oficios manuales</td><td>Filigrana de Catacaos</td></tr>\n')
    b.append('<tr><td>Comercio</td><td>Vender y comprar</td><td>Mercado y ferias</td></tr>\n')
    b.append('<tr><td>Industria</td><td>Máquinas y fábricas</td><td>Refinería de Talara</td></tr>\n')
    b.append('<tr><td>Servicios</td><td>Atender sin producir bienes</td><td>Hotel y banco</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 5. Piura: ayer y hoy (versión corta)</caption>\n')
    b.append('<tr><th style="width:26%;">Aspecto</th><th style="width:37%;">Ayer</th><th style="width:37%;">Hoy</th></tr>\n')
    b.append('<tr><td>Producción</td><td>Cerámica Vicús, sal, algodón, petróleo</td><td>Mango y banano agroexportables</td></tr>\n')
    b.append('<tr><td>Intercambio</td><td>Changas y trueque</td><td>Moneda, billete, transferencias</td></tr>\n')
    b.append('<tr><td>Registro</td><td>Memoria y confianza</td><td>Boleta y comprobante digital</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>5. Errores frecuentes y preguntas para la clase</h3>\n')
    b.append('    <p>Checks de puntos que el docente debe corregir o enfatizar durante la explicación:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Confundir el ayni con el trueque. Corrección: el ayni fue trabajo colectivo; el trueque intercambia bienes.</li>\n')
    b.append('      <li>☐ Creer que el billete existió antes que la moneda. Corrección: la moneda acuñada es anterior al billete.</li>\n')
    b.append('      <li>☐ Decir que la industria eliminó a la agricultura. Corrección: las etapas se suman; ninguna desaparece.</li>\n')
    b.append('      <li>☐ Tratar el dinero electrónico como «otro dinero». Corrección: es una forma nueva del mismo dinero nacional.</li>\n')
    b.append('      <li>☐ Omitir la doble coincidencia al explicar el trueque. Corrección: es el límite central que justificó el dinero.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <p>Preguntas para promover el razonamiento (usar una o dos por clase):</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ ¿Qué producto de la región habría servido como dinero mercancía y por qué?</li>\n')
    b.append('      <li>☐ ¿Por qué el trueque sigue apareciendo en ferias y entre vecinos si ya existe el dinero?</li>\n')
    b.append('      <li>☐ ¿Qué cambio del dinero facilitó vender mango piurano a otros países?</li>\n')
    b.append('      <li>☐ ¿Qué actividad económica de tu familia pertenece a una etapa antigua y cuál a una moderna?</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>\n')
    b.append('    <p>Al terminar la clase, el estudiante debe poder:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Ordenar cronológicamente las formas del intercambio y del dinero.</li>\n')
    b.append('      <li>☐ Explicar los límites del trueque con la doble coincidencia de necesidades.</li>\n')
    b.append('      <li>☐ Nombrar las tres funciones del dinero con ejemplos.</li>\n')
    b.append('      <li>☐ Clasificar actividades económicas por etapa y reconocer ejemplos piuranos.</li>\n')
    b.append('      <li>☐ Ubicar a Piura en cada etapa: Vicús, Catacaos, Talara y la agroexportación.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# Ensamblaje y verificación rápida
# ------------------------------------------------------------------
def main():
    errores = []
    dist_cue = dist_letras([x[5] for x in CUE_A])
    if dist_cue != {"A": 3, "B": 4, "C": 4, "D": 3}:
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

    # comprobaciones internas
    import re
    cue = cuerpos["cuestionario.html"]
    if len(re.findall(r'<ul class="alternativas">', cue)) != 14:
        errores.append("cuestionario: listas OM != 14")
    msc = re.search(r'id="sol-cuest".*?</table>', cue, re.S)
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

    from ed_share import escribir
    resumen = escribir(CARPETA, cuerpos)
    for k, v in resumen.items():
        print(f"{k}: {v} bytes")
    print("Tema 01 de 2.º generado.")


if __name__ == "__main__":
    main()
