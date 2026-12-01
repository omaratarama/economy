#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 02 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de pizarra y ensamblaje."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
import generar_tema11b as base
base.GRADO_CORTO = "2.º"
from generar_tema11b import practica_body, zona_docente_practica, VF
from generar_2do02 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body, CUE_A)
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos, dist_letras,
                      DOC_SEP, DOC_CUE, DOC_PRA, DOC_APU, SUB_SEP, SUB_CUE, SUB_PRA, SUB_APU)

TIPOS_POND = (
    [("Opción múltiple", "0.5")] * 8
    + [("Verdadero o falso con justificación", "0.5")] * 4
    + [("Completar", "1")] * 2
    + [("Relacionar columnas", "2"),
       ("Interpretación de tabla", "2"),
       ("Ejercicio aplicado (valor agregado)", "3"),
       ("Análisis de caso", "3"),
       ("Razonamiento (productividad)", "1"),
       ("Razonamiento (sectores económicos)", "1")]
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
# PRÁCTICA A — Tema 02 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La producción consiste en:", ["guardar dinero en una cuenta.",
                                             "combinar factores para transformar recursos en bienes y servicios.",
                                             "comprar dólares.",
                                             "pedir fiado en la bodega."], "0.5")
    h += OM(2, "La recompensa del factor tierra es:", ["el salario.", "el interés.", "la renta.", "el beneficio."], "0.5")
    h += OM(3, "El valor agregado de una etapa se calcula:", ["sumando todos los sueldos.",
                                                             "multiplicando precio por cantidad.",
                                                             "sumando los impuestos.",
                                                             "restando al precio de venta el valor de los insumos comprados."], "0.5")
    h += OM(4, "La pesca de anchoveta pertenece al sector:", ["primario.", "secundario.", "terciario.", "financiero."], "0.5")
    h += OM(5, "En una panadería, el horno es:", ["capital.", "trabajo.", "tierra.", "un insumo."], "0.5")
    h += OM(6, "Si una planta compra jugo de mango en pulpa por S/4 y vende botellas por S/7, su valor agregado es:", ["S/11.", "S/3.", "S/4.", "S/7."], "0.5")
    h += OM(7, "La productividad de un panadero que hace 150 panes en 6 horas es:", ["9 panes por hora.", "150 panes por hora.", "24 panes por hora.", "25 panes por hora."], "0.5")
    h += OM(8, "El Producto Bruto Interno (PBI) mide:", ["solo las exportaciones.", "el valor de todo lo producido en el país durante un periodo.", "la deuda del Estado.", "el número de empresas."], "0.5")
    h += VF(9, "El salario es la recompensa del trabajo.")
    h += VF(10, "La harina en una panadería es un factor productivo fijo, igual que el horno.")
    h += VF(11, "En el Perú, los servicios concentran más de la mitad de la producción.")
    h += VF(12, "La productividad puede aumentar con capacitación y mejores máquinas.")
    h += AP(13, "Completa: El precio de venta de una etapa menos el valor de los insumos comprados se llama valor " + LINEA() + ".", "1")
    h += AP(14, "Completa: La recompensa del empresario por asumir riesgo es el " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Tierra ( )</td><td>A. Renta</td></tr>'
           '<tr><td>2. Trabajo ( )</td><td>B. Salario</td></tr>'
           '<tr><td>3. Capital ( )</td><td>C. Interés</td></tr>'
           '<tr><td>4. Organización ( )</td><td>D. Beneficio o pérdida</td></tr>'
           '<tr><td>5. Sector secundario ( )</td><td>E. Manufactura y construcción</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Horas de trabajo</th><th>Vasijas producidas</th></tr>\n'
              '        <tr><td>1</td><td>20</td><td>60</td></tr>'
              '<tr><td>2</td><td>20</td><td>60</td></tr>'
              '<tr><td>3</td><td>20</td><td>80</td></tr>'
              '<tr><td>4</td><td>20</td><td>80</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la producción de un taller de cerámica de Chulucanas y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Calcula la productividad de la semana 1 en vasijas por hora. (0.5) (b) ¿En qué semana cambió la productividad y a cuánto subió? (1) (c) Menciona una posible causa del cambio y una medida para sostenerlo. (0.5)</p>\n')
    h += AP(17, "En una cadena de banano orgánico: el productor vende a S/3; la empacadora compra a S/3 y vende a S/5; el exportador compra a S/5 y vende a S/9. (a) Calcula el valor agregado de cada etapa. (1.5) (b) Comprueba que el precio final es la suma de los valores agregados. (1) (c) ¿Qué factores aporta la empacadora? (0.5)", "3")
    h += AP(18, "La familia Ríos abre un pequeño taller de mermeladas en Castilla: alquila un local, compra fruta y frascos, contrata a una vecina y administra el negocio. (a) Identifica los factores productivos del taller. (1.5) (b) Indica la recompensa de cada factor. (1) (c) ¿Cuál es el insumo principal y a qué sector pertenece el taller? (0.5)", "3")
    h += AP(19, "¿Por qué la productividad es clave para que los salarios puedan crecer?", "1")
    h += AP(20, "¿Por qué los sectores primario, secundario y terciario son complementarios y no rivales?", "1")
    return h


SOL_A = [
    ("C", "La producción combina factores para transformar recursos en bienes y servicios."),
    ("C", "La renta recompensa a la tierra; el salario al trabajo, el interés al capital y el beneficio a la organización."),
    ("D", "Valor agregado = precio de venta − valor de los insumos comprados."),
    ("A", "La pesca obtiene recursos de la naturaleza: sector primario."),
    ("A", "El horno es capital: máquina e instalación productiva."),
    ("B", "7 − 4 = S/3 de valor agregado."),
    ("D", "150 ÷ 6 = 25 panes por hora."),
    ("B", "El PBI mide el valor de todo lo producido en el país en un periodo."),
    ("V", "El trabajo se recompensa con salario."),
    ("F", "La harina se transforma en el producto. Corrección: la harina es un insumo; el horno es capital."),
    ("V", "Los servicios concentran más de la mitad de la producción peruana."),
    ("V", "Capacitación, tecnología y mejor organización aumentan la productividad."),
    ("agregado", "Valor agregado: precio de venta menos insumos."),
    ("beneficio", "Recompensa de la organización; también puede ser pérdida."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Tierra (A), trabajo (B), capital (C), organización (D), sector secundario (E). Cada letra se usa una sola vez."),
    ("(a) 60 ÷ 20 = 3 vasijas por hora; (b) cambia en la semana 3: 80 ÷ 20 = 4 vasijas por hora; (c) causa posible: capacitación o mejora del torno; medida: sostener la capacitación y replicar el cambio en todo el taller",
     "(a) Se divide la producción entre las horas. (b) La semana 3 produce 4 vasijas por hora frente a 3. (c) Se admite cualquier causa y medida coherentes con la sección 3.5 de la separata."),
    ("Respuesta esperada",
     "(a) Productor: 3 − 0 = S/3; empacadora: 5 − 3 = S/2; exportador: 9 − 5 = S/4. (b) 3 + 2 + 4 = S/9, el precio final. (c) Capital (instalaciones de empaque), trabajo (operarios) y organización (gerencia)."),
    ("Respuesta esperada",
     "(a) Tierra: local alquilado; trabajo: la vecina contratada; capital: ollas, frascos y dinero invertido; organización: la familia Ríos. (b) Renta (propietario), salario (vecina), interés (capital), beneficio (familia). (c) La fruta y los frascos son insumos; el taller pertenece al sector secundario por transformar la fruta."),
    ("Respuesta esperada",
     "Con mayor productividad, el mismo tiempo de trabajo produce más valor; la empresa puede pagar salarios mayores sin subir precios, porque cada hora genera más. Si la productividad no crece, subir salarios solo traslada costos a los precios."),
    ("Respuesta esperada",
     "El primario entrega la materia prima, el secundario la transforma y el terciario distribuye, financia y atiende; si uno falla, los demás lo sienten. Son eslabones de la misma cadena económica del país."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 02 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El factor productivo llamado capital incluye:", ["el suelo y el agua.",
                                                                "las máquinas, herramientas y el dinero invertido.",
                                                                "el esfuerzo del trabajador.",
                                                                "las decisiones del dueño."], "0.5")
    h += OM(2, "La construcción de una casa pertenece al sector:", ["primario.", "terciario.", "financiero.", "secundario."], "0.5")
    h += OM(3, "El valor agregado de la cadena productiva:", ["se pierde en cada etapa.", "se suma hasta formar el precio final.", "es siempre cero.", "es un impuesto del Estado."], "0.5")
    h += OM(4, "Un insumo es, por ejemplo:", ["la harina que se convierte en pan.", "el horno de la panadería.", "el salario del panadero.", "la renta del local."], "0.5")
    h += OM(5, "El PBI del Perú lo miden y difunden:", ["las bodegas del barrio.", "las ferias dominicales.", "el INEI y el BCRP.", "los vendedores ambulantes."], "0.5")
    h += OM(6, "La productividad sube cuando:", ["se trabaja más horas sin producir más.", "sube el precio del producto.", "baja la producción.", "se produce más con la misma cantidad de factores."], "0.5")
    h += OM(7, "En la cadena del mango, la etapa de transformación en pulpa pertenece a:", ["el sector secundario.", "el sector primario.", "el sector terciario.", "ningún sector."], "0.5")
    h += OM(8, "La recompensa de la organización por asumir el riesgo del negocio es:", ["la renta.", "el interés.", "el beneficio o la pérdida.", "el salario."], "0.5")
    h += VF(9, "El interés es la recompensa del capital.")
    h += VF(10, "La minería pertenece al sector primario.")
    h += VF(11, "El valor agregado se calcula sumando el precio de venta al valor de los insumos.")
    h += VF(12, "Un hotel de Máncora es un ejemplo de actividad del sector terciario.")
    h += AP(13, "Completa: El factor formado por el suelo, el agua y los recursos naturales es la " + LINEA() + ".", "1")
    h += AP(14, "Completa: La producción dividida entre la cantidad de factor usada se llama " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Salario ( )</td><td>A. Recompensa del trabajo.</td></tr>'
           '<tr><td>2. Renta ( )</td><td>B. Recompensa de la tierra.</td></tr>'
           '<tr><td>3. Interés ( )</td><td>C. Recompensa del capital.</td></tr>'
           '<tr><td>4. Cadena productiva ( )</td><td>D. Etapas que transforman un recurso.</td></tr>'
           '<tr><td>5. Sector terciario ( )</td><td>E. Banca, comercio y turismo.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Etapa</th><th>Actor</th><th>Compra en S/</th><th>Vende en S/</th><th>Valor agregado en S/</th></tr>\n'
              '        <tr><td>1</td><td>Artesano</td><td>—</td><td>6</td><td>6</td></tr>'
              '<tr><td>2</td><td>Tienda de Catacaos</td><td>6</td><td>9</td><td>3</td></tr>'
              '<tr><td>3</td><td>Exportador</td><td>9</td><td>12</td><td>3</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la cadena de la filigrana de Catacaos y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Cuál es el valor agregado del artesano y qué factores aporta? (1) (b) Comprueba la suma de valores agregados con el precio final. (0.5) (c) ¿A qué sector pertenece la tienda y por qué? (0.5)</p>\n')
    h += AP(17, "Un taller de ladrillos produce 400 ladrillos con 8 horas de trabajo de dos operarios. Con un mezclador mecánico produce 600 ladrillos con las mismas 8 horas de dos operarios. (a) Calcula la productividad inicial por hora. (1) (b) Calcula la productividad con el mezclador. (1) (c) ¿Qué porcentaje aumentó y qué papel cumplió la tecnología? (1)", "3")
    h += AP(18, "La familia Zambrano vende empanadas en el mercado de Piura: compra harina, carne y cebolla; usa su horno; trabaja la pareja y su hijo mayor; alquila el puesto. (a) Clasifica factores e insumos. (1.5) (b) ¿Qué recompensas existen en el negocio? (1) (c) Si las ventas crecen y contratan ayuda adicional, ¿qué factor crece? (0.5)", "3")
    h += AP(19, "¿Por qué el precio final de un producto exportado paga el trabajo de todas las etapas de la cadena?", "1")
    h += AP(20, "¿Por qué decir que «solo la minería importa» sería ignorar la estructura económica del Perú?", "1")
    return h


SOL_B = [
    ("B", "El capital comprende máquinas, herramientas, instalaciones y dinero invertido."),
    ("D", "La construcción transforma materiales: sector secundario."),
    ("B", "Cada etapa agrega valor y la suma forma el precio final."),
    ("A", "La harina se transforma en el producto final: es insumo."),
    ("C", "El INEI y el BCRP miden y difunden el PBI."),
    ("D", "Productividad es producir más con la misma cantidad de factores."),
    ("A", "Transformar el mango en pulpa es manufactura: sector secundario."),
    ("C", "La organización se recompensa con beneficio; también puede asumir pérdida."),
    ("V", "El interés recompensa al capital."),
    ("V", "La minería obtiene recursos de la naturaleza: sector primario."),
    ("F", "Se resta, no se suma. Corrección: valor agregado = precio de venta − valor de los insumos."),
    ("V", "El hotel presta un servicio: sector terciario."),
    ("tierra", "Factor con suelo, agua y recursos naturales."),
    ("productividad", "Producción por unidad de factor usada."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Salario (A), renta (B), interés (C), cadena productiva (D), sector terciario (E). Cada letra se usa una sola vez."),
    ("(a) S/6: vende S/6 sin comprar insumos de otra etapa; aporta trabajo, capital (herramientas) y organización; (b) 6 + 3 + 3 = S/12, el precio final; (c) la tienda es comercio, sector terciario, porque vende sin transformar",
     "(a) El artesano inicia la cadena: su valor agregado es su precio de venta. (b) La suma coincide con el precio final. (c) Cualquier justificación equivalente con la definición del sector."),
    ("Respuesta esperada",
     "(a) 400 ÷ 8 = 50 ladrillos por hora. (b) 600 ÷ 8 = 75 ladrillos por hora. (c) El aumento es (75 − 50) ÷ 50 = 50 %; la tecnología (mezclador) permitió producir más con los mismos factores y horas."),
    ("Respuesta esperada",
     "(a) Insumos: harina, carne, cebolla; capital: horno; trabajo: la pareja y el hijo; tierra: el puesto alquilado (renta); organización: las decisiones de la familia. (b) Renta al propietario del puesto, salario si el hijo recibe pago fijo, interés del capital invertido y beneficio para la familia. (c) Crece el factor trabajo."),
    ("Respuesta esperada",
     "El precio final suma los valores agregados de todas las etapas; al comprar el producto, el consumidor paga también la cosecha, la transformación, el empaque y el transporte. Cada eslabón recibe su parte del precio."),
    ("Respuesta esperada",
     "La minería es importante, pero los servicios concentran más de la mitad de la producción y el agro, la manufactura y la construcción aportan el resto; ignorarlos sería olvidar cómo se estructura realmente la economía peruana y de dónde vienen la mayoría del empleo y del consumo."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 02 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La recompensa de la tierra se llama:", ["salario.", "interés.", "beneficio.", "renta."], "0.5")
    h += OM(2, "Un restaurante de ceviche de Piura pertenece al sector:", ["primario.", "terciario.", "secundario.", "extractivo."], "0.5")
    h += OM(3, "Si un ceramista compra pigmentos por S/8 y vende vasijas por S/35, su valor agregado es:", ["S/43.", "S/8.", "S/27.", "S/35."], "0.5")
    h += OM(4, "El sector que transforma recursos en productos se llama:", ["primario.", "terciario.", "financiero.", "secundario."], "0.5")
    h += OM(5, "La productividad de un taller que produce 80 vasijas con 20 horas de trabajo es:", ["4 vasijas por hora.", "80 vasijas por hora.", "1600 vasijas por hora.", "0.25 vasijas por hora."], "0.5")
    h += OM(6, "El PBI suma:", ["solo los impuestos.", "el valor de los bienes y servicios finales producidos en el país.", "solo las exportaciones.", "las deudas de las familias."], "0.5")
    h += OM(7, "En una pollería, la recompensa del cocinero es:", ["el salario.", "la renta.", "el interés.", "el beneficio."], "0.5")
    h += OM(8, "La tecnología aumenta la productividad porque:", ["elimina el trabajo humano por completo.", "permite producir más o mejor con los mismos factores.", "sube el precio de venta.", "reduce la calidad."], "0.5")
    h += VF(9, "El valor agregado de toda la cadena coincide con el precio final del producto.")
    h += VF(10, "La agricultura pertenece al sector secundario.")
    h += VF(11, "Producir más con los mismos factores significa mayor productividad.")
    h += VF(12, "El beneficio garantizado existe: el empresario siempre gana.")
    h += AP(13, "Completa: La agricultura, la pesca y la minería pertenecen al sector " + LINEA() + ".", "1")
    h += AP(14, "Completa: El bien que se compra para transformarse dentro de la producción es el " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Producción ( )</td><td>A. Transformar recursos en bienes y servicios.</td></tr>'
           '<tr><td>2. Valor agregado ( )</td><td>B. Precio de venta menos insumos.</td></tr>'
           '<tr><td>3. Insumo ( )</td><td>C. Bien que se transforma en el producto.</td></tr>'
           '<tr><td>4. Productividad ( )</td><td>D. Producción por unidad de factor.</td></tr>'
           '<tr><td>5. PBI ( )</td><td>E. Valor de todo lo producido en el país.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Horas</th><th>Panes producidos</th><th>Panes por hora</th></tr>\n'
              '        <tr><td>1</td><td>10</td><td>180</td><td>18</td></tr>'
              '<tr><td>2</td><td>10</td><td>180</td><td>18</td></tr>'
              '<tr><td>3</td><td>10</td><td>210</td><td>21</td></tr>'
              '<tr><td>4</td><td>10</td><td>230</td><td>23</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la producción de una panadería de Castilla y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Comprueba la productividad de la semana 3. (0.5) (b) ¿Cuánto subió la productividad de la semana 1 a la 4? (1) (c) ¿Qué medida del Cuadro comparativo 4 explica mejor ese aumento? (0.5)</p>\n')
    h += AP(17, "En la cadena de la cerámica de Chulucanas: el artesano vende vasijas a S/20; la tienda compra a S/20 y vende a S/28; el comprador extranjero paga S/35 por vasijas seleccionadas. (a) Calcula el valor agregado de cada etapa. (1.5) (b) ¿El precio final coincide con la suma? Comprueba. (1) (c) ¿Qué sector pertenece a cada etapa? (0.5)", "3")
    h += AP(18, "Un joven de Máncora alquila un bote, contrata a un guía y ofrece paseos en lancha a los turistas. (a) Identifica factores e insumos de su negocio. (1) (b) ¿Qué recompensas existen? (1) (c) ¿A qué sector pertenece y por qué este servicio se apoya en las otras etapas de la cadena local? (1)", "3")
    h += AP(19, "¿Por qué el valor agregado de la planta procesadora puede ser mayor que el del agricultor?", "1")
    h += AP(20, "¿Por qué medir el PBI por valor agregado evita contar el mismo producto dos veces?", "1")
    return h


SOL_C = [
    ("D", "La renta recompensa a la tierra."),
    ("C", "El restaurante presta un servicio: sector terciario."),
    ("C", "35 − 8 = S/27 de valor agregado."),
    ("D", "El sector secundario transforma: manufactura y construcción."),
    ("A", "80 ÷ 20 = 4 vasijas por hora."),
    ("B", "El PBI mide el valor de los bienes y servicios finales producidos en el país."),
    ("A", "El cocinero aporta trabajo: se recompensa con salario."),
    ("B", "La tecnología permite producir más o mejor con los mismos factores."),
    ("V", "El precio final es la suma de los valores agregados de todas las etapas."),
    ("F", "Es primario. Corrección: la agricultura obtiene recursos de la naturaleza: sector primario."),
    ("V", "Mayor producción con los mismos factores es exactamente mayor productividad."),
    ("F", "El beneficio no está garantizado. Corrección: el empresario asume riesgo; puede ganar beneficio o perder."),
    ("primario", "Sector que obtiene recursos de la naturaleza."),
    ("insumo", "Bien que se transforma dentro de la producción."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Producción (A), valor agregado (B), insumo (C), productividad (D), PBI (E). Cada letra se usa una sola vez."),
    ("(a) 210 ÷ 10 = 21 panes por hora; (b) de 18 a 23 panes por hora: +5, un aumento de 5/18 ≈ 27.8 %; (c) la medida más probable es mejores máquinas o capacitación (se admite cualquier medida del cuadro bien justificada)",
     "(a) Se divide la producción entre las horas. (b) 23 − 18 = 5 panes por hora más; el porcentaje es 5 ÷ 18 ≈ 27.8 %. (c) Cualquier medida coherente del Cuadro comparativo 4."),
    ("Respuesta esperada",
     "(a) Artesano: 20 − 0 = S/20; tienda: 28 − 20 = S/8; selección para el comprador extranjero: 35 − 28 = S/7. (b) 20 + 8 + 7 = S/35, el precio final coincide. (c) El artesano transforma arcilla (secundario); la tienda vende (terciario); la selección final es también un servicio (terciario)."),
    ("Respuesta esperada",
     "(a) Tierra: el mar y el muelle; capital: el bote y los equipos; trabajo: el guía contratado; organización: el dueño. (b) Renta por el uso del muelle si paga derecho, salario al guía, interés del capital y beneficio al dueño. (c) Sector terciario (turismo); se apoya en la pesca y la agricultura que abastecen la comida, en la manufactura que produjo el bote y en el comercio local."),
    ("Respuesta esperada",
     "La planta transforma el producto: agrega maquinaria, personal calificado, control de calidad y empaque; cuanto más transformación y logística aporta una etapa, mayor es su valor agregado. El agricultor aporta el valor inicial de la cosecha."),
    ("Respuesta esperada",
     "Cada etapa solo suma su propia contribución (precio de venta menos insumos comprados); así el mango no se cuenta una vez en la chacra, otra en la planta y otra en la exportación. El PBI suma cada aporte una sola vez, y el total coincide con el precio de los productos finales."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 02 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: de los factores al PBI.</strong> La producción combina cuatro factores (con sus recompensas), se organiza en tres sectores y se mide con el valor agregado a lo largo de la cadena productiva; la productividad indica cuán eficientemente se producen los recursos. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual de producción y factores productivos">
        <defs>
          <marker id="m22c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="290" y="14" width="200" height="42" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13.5" font-weight="bold" fill="#3c6e3c">PRODUCCIÓN</text>
        <line x1="390" y1="56" x2="390" y2="90" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m22c)"/>
        <rect x="230" y="92" width="320" height="58" rx="10" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="390" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">FACTORES PRODUCTIVOS</text>
        <text x="390" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">tierra → renta · trabajo → salario · capital → interés · organización → beneficio</text>
        <line x1="310" y1="150" x2="220" y2="188" stroke="#7a1e1e" stroke-width="1.8" marker-end="url(#m22c)"/>
        <line x1="470" y1="150" x2="560" y2="188" stroke="#5b3d86" stroke-width="1.8" marker-end="url(#m22c)"/>
        <rect x="40" y="190" width="300" height="86" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="190" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">SECTORES ECONÓMICOS</text>
        <text x="190" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">primario: agro, pesca, minería</text>
        <text x="190" y="246" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">secundario: manufactura y construcción</text>
        <text x="190" y="262" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">terciario: comercio, banca, turismo, salud</text>
        <rect x="440" y="190" width="300" height="86" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="590" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">CADENA PRODUCTIVA</text>
        <text x="590" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">cada etapa agrega valor:</text>
        <text x="590" y="246" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">valor agregado = venta − insumos</text>
        <text x="590" y="262" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">precio final = suma de los valores agregados</text>
        <line x1="190" y1="276" x2="330" y2="316" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m22c)"/>
        <line x1="590" y1="276" x2="450" y2="316" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m22c)"/>
        <rect x="220" y="318" width="340" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="338" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PBI y PRODUCTIVIDAD</text>
        <text x="390" y="356" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">productividad = producción ÷ factor usado (sube con capacitación y tecnología)</text>
        <text x="390" y="390" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">El INEI y el BCRP miden el PBI del Perú cada periodo</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La cadena productiva, dibujada paso a paso.</strong> Cómo dibujarla en la pizarra: (1) ejes: soles (vertical) y etapas (horizontal); (2) barras del precio acumulado en cada etapa: 2, 4, 7 y 10; (3) marcar el valor agregado de cada etapa como el salto de una barra a la siguiente; (4) leer: el precio final es la suma de los saltos. Datos de estudio.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Cadena productiva para la pizarra">
        <defs>
          <marker id="m22d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="270" x2="640" y2="270" stroke="#20242c" stroke-width="1.6" marker-end="url(#m22d)"/>
        <line x1="70" y1="270" x2="70" y2="40" stroke="#20242c" stroke-width="1.6" marker-end="url(#m22d)"/>
        <text x="62" y="46" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 1: ejes</text>
        <text x="340" y="304" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" fill="#20242c">Precio acumulado en cada etapa de la cadena del mango (datos de estudio)</text>
        <rect x="100" y="230" width="52" height="40" fill="#3c6e3c"/>
        <rect x="180" y="190" width="52" height="80" fill="#1f3a5f"/>
        <rect x="260" y="130" width="52" height="140" fill="#7a1e1e"/>
        <rect x="340" y="70" width="52" height="200" fill="#5b3d86"/>
        <text x="126" y="223" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">2</text>
        <text x="206" y="183" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">4</text>
        <text x="286" y="123" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">7</text>
        <text x="366" y="63" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">10</text>
        <text x="126" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">paso 2:</text>
        <text x="126" y="302" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">chacra</text>
        <text x="206" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">empaque</text>
        <text x="286" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">planta</text>
        <text x="366" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">exporta</text>
        <line x1="152" y1="230" x2="176" y2="196" stroke="#4a5361" stroke-width="1.2" marker-end="url(#m22d)"/>
        <line x1="232" y1="190" x2="256" y2="136" stroke="#4a5361" stroke-width="1.2" marker-end="url(#m22d)"/>
        <line x1="312" y1="130" x2="336" y2="76" stroke="#4a5361" stroke-width="1.2" marker-end="url(#m22d)"/>
        <text x="190" y="112" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">paso 3: cada salto = valor agregado (+2, +3, +3)</text>
        <text x="90" y="322" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#3c6e3c">paso 4: leer — el precio final S/10 es la suma de los saltos (2 + 2 + 3 + 3)</text>
      </svg>
    </figure>'''


def apuntes_body():
    b = ['  <section class="parte parte-primera" id="apuntes">\n']
    b.append('    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente lleva a la pizarra durante la clase del Tema 02: la secuencia sugerida con apuntes por checks, el mapa conceptual del tema, los gráficos esenciales para dibujar en la pizarra y las tablas cortas comparativas. No sustituye a la separata: el estudiante estudia con separata.html, practica con cuestionario.html y se evalúa con practica_A.html, practica_B.html o practica_C.html.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>1. Secuencia de la clase y apuntes por checks</h3>\n')
    b.append('    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al cerrar el bloque. Los tiempos son orientativos y se ajustan al ritmo de la sección.</p>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 1. Guion de la clase por bloques (apuntes por checks)</caption>\n')
    b.append('      <tr><th style="width:16%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:11%;">Marca al cerrar</th></tr>\n')
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿De dónde sale el pan que comiste hoy?" Concluir: detrás de cada producto hay un proceso productivo.<br>'
         '☐ Conectar con 1.º: ya conocemos los factores de producción; hoy los combinamos y medimos.<br>'
         '☐ Anunciar el tema: producción, valor agregado, sectores y productividad.'),
        ("Bloque 1<br>(12 min)",
         '☐ Factores en la pizarra con su recompensa: tierra-renta, trabajo-salario, capital-interés, organización-beneficio.<br>'
         '☐ Diferenciar factor e insumo: el horno permanece, la harina se transforma.<br>'
         '☐ Ejemplo aplicado: identificar factores en la panadería del distrito.'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar la cadena del mango (separata, Figura 1): chacra → empaque → planta → exportación.<br>'
         '☐ Calcular el valor agregado de cada etapa: venta − insumos.<br>'
         '☐ Comprobar en pizarra: la suma de valores agregados = precio final.'),
        ("Bloque 3<br>(12 min)",
         '☐ Sectores económicos: primario, secundario y terciario con ejemplos peruanos.<br>'
         '☐ Dibujar la composición del PBI (separata, Figura 2): los servicios concentran más de la mitad.<br>'
         '☐ Subrayar: los tres sectores son complementarios, no rivales.'),
        ("Bloque 4<br>(9 min)",
         '☐ Productividad: calcular panes por hora antes y después de una mejora.<br>'
         '☐ Medidas para subir la productividad: capacitación, máquinas, organización, tecnología.<br>'
         '☐ Aplicar a Piura: mango de Tambogrande, cerámica de Chulucanas, pesca de Paita, turismo de Máncora.'),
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
    b.append('    <p>Uso en pizarra: dibujar la caja central y pedir a la sección los cuatro factores con sus recompensas antes de mostrar las ramas; completar sectores y cadena con ejemplos de la región. Encerrar «precio final = suma de los valores agregados» en un recuadro doble: es la identidad que más se olvida al calcular.</p>\n')
    b.append('    <h3>3. Gráficos esenciales para la pizarra</h3>\n')
    b.append(figura2_apu())
    b.append('\n')
    b.append('    <p>Indicación de dibujo: pedir a la sección que calcule cada salto (valor agregado) antes de dibujar la barra siguiente; preguntar qué pasaría si una etapa desaparece (la cadena se rompe y el valor se redistribuye). Cerrar con el cálculo de productividad del horno mejorado.</p>\n')
    b.append('    <h3>4. Tablas cortas para copiar en la pizarra</h3>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 2. Factores y recompensas (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Factor</th><th style="width:36%;">Qué incluye</th><th style="width:36%;">Recompensa</th></tr>\n')
    b.append('<tr><td>Tierra</td><td>Suelo, agua, recursos naturales</td><td>Renta</td></tr>\n')
    b.append('<tr><td>Trabajo</td><td>Esfuerzo físico e intelectual</td><td>Salario</td></tr>\n')
    b.append('<tr><td>Capital</td><td>Máquinas, herramientas, dinero</td><td>Interés</td></tr>\n')
    b.append('<tr><td>Organización</td><td>Decisiones y riesgo</td><td>Beneficio o pérdida</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 3. Sectores económicos (versión corta)</caption>\n')
    b.append('<tr><th style="width:24%;">Sector</th><th style="width:38%;">Actividades</th><th style="width:38%;">Ejemplo de Piura</th></tr>\n')
    b.append('<tr><td>Primario</td><td>Agro, pesca, minería</td><td>Mango, pesca de Paita</td></tr>\n')
    b.append('<tr><td>Secundario</td><td>Manufactura, construcción</td><td>Pulpa de mango, ladrilleras</td></tr>\n')
    b.append('<tr><td>Terciario</td><td>Comercio, banca, turismo</td><td>Hoteles de Máncora</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 4. Cadena del mango (versión corta)</caption>\n')
    b.append('<tr><th style="width:24%;">Etapa</th><th style="width:40%;">Qué agrega</th><th style="width:36%;">Valor agregado (S/)</th></tr>\n')
    b.append('<tr><td>Chacra</td><td>Cosecha</td><td>2</td></tr>\n')
    b.append('<tr><td>Empaque</td><td>Selección y cajas</td><td>2</td></tr>\n')
    b.append('<tr><td>Planta</td><td>Pulpa o jugo</td><td>3</td></tr>\n')
    b.append('<tr><td>Exportación</td><td>Logística y venta</td><td>3</td></tr>\n')
    b.append('<tr><td colspan="2">Precio final</td><td>10</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 5. Cómo subir la productividad (versión corta)</caption>\n')
    b.append('<tr><th style="width:26%;">Medida</th><th style="width:74%;">Efecto</th></tr>\n')
    b.append('<tr><td>Capacitación</td><td>Mejor uso del tiempo y menos errores</td></tr>\n')
    b.append('<tr><td>Mejores máquinas</td><td>Más producción por hora</td></tr>\n')
    b.append('<tr><td>Organización</td><td>Menos esperas y desperdicio</td></tr>\n')
    b.append('<tr><td>Tecnología</td><td>Nuevos métodos y calidad</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>5. Errores frecuentes y preguntas para la clase</h3>\n')
    b.append('    <p>Checks de puntos que el docente debe corregir o enfatizar durante la explicación:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Confundir renta con salario. Corrección: renta recompensa la tierra; salario, el trabajo.</li>\n')
    b.append('      <li>☐ Asignar la minería al sector secundario. Corrección: la minería es primaria; la fundición, secundaria.</li>\n')
    b.append('      <li>☐ Sumar al calcular el valor agregado. Corrección: venta − insumos.</li>\n')
    b.append('      <li>☐ Creer que productividad es trabajar más horas. Corrección: producir más con los mismos factores.</li>\n')
    b.append('      <li>☐ Confundir insumo con capital. Corrección: el insumo se transforma; el capital permanece.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <p>Preguntas para promover el razonamiento (usar una o dos por clase):</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ ¿Qué factores productivos usa el puesto de comida de tu mercado y cuál es su recompensa?</li>\n')
    b.append('      <li>☐ ¿Por qué el jugo de mango cuesta más que el mango fresco?</li>\n')
    b.append('      <li>☐ ¿Qué le pasaría a la cadena del mango si fallara la etapa de empaque?</li>\n')
    b.append('      <li>☐ ¿Cómo subiría la productividad del taller de cerámica de tu distrito?</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>\n')
    b.append('    <p>Al terminar la clase, el estudiante debe poder:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Nombrar los cuatro factores productivos y la recompensa de cada uno.</li>\n')
    b.append('      <li>☐ Diferenciar factor productivo e insumo con ejemplos.</li>\n')
    b.append('      <li>☐ Calcular el valor agregado de una etapa y comprobar el precio final de la cadena.</li>\n')
    b.append('      <li>☐ Clasificar actividades en los tres sectores económicos con ejemplos piuranos.</li>\n')
    b.append('      <li>☐ Calcular la productividad simple y proponer medidas para aumentarla.</li>\n')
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
    print("Tema 02 de 2.º generado.")


if __name__ == "__main__":
    main()
