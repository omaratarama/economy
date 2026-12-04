#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 03 de 1.º de secundaria — versión REDUCIDA (acuerdo del propietario,
2026-12-04): separata de 9 apartados condensada, cuestionario de 22 preguntas
(marcar / V o F / completar) y prácticas de 20 preguntas de 1 punto sin juicio
crítico, sin casos ni relacionar columnas. El contenido procede de la separata
y cuestionarios ya aprobados del tema, condensados sin agregar hechos nuevos.
Los apuntes de pizarra existentes no se tocan."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ed_1ro_tpl import (ensamblar_tema, separata_body, cuestionario_body,
                        sol_cuest_rows, ejercicio_res, OM1, VF, CP)

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/1RO_SECUNDARIA"
NOMBRE = "Bienes y servicios"
CARPETA = "03_BIENES_Y_SERVICIOS"

_sep_vieja = open(os.path.join(BASE, CARPETA, "separata.html"), encoding="utf-8").read()
FIG1 = re.search(r"<figure.*?</figure>", _sep_vieja, re.S).group(0)

# ------------------------------------------------------------------
# SEPARATA REDUCIDA
# ------------------------------------------------------------------
INTRO = [
    "En el Tema 02 estudiamos las necesidades y los deseos; ahora conoceremos aquello que los atiende: los satisfactores, es decir, todo lo que sirve para cubrir una necesidad o un deseo. Cuando tienes hambre y comes un pan usas un bien; cuando acudes a la barbería para cortarte el pelo, usas un servicio. La economía llama bienes a los satisfactores materiales y servicios a los satisfactores inmateriales.",
    "Este tema es clave para todo el curso: cada vez que se estudien la producción, los mercados, los precios o el consumo se estará tratando con bienes y servicios. La actividad económica de un país se mide sumando el valor de todos los bienes y servicios finales que produce en un año, el Producto Bruto Interno (PBI). Al terminar el tema, deberías poder clasificar sin error los productos de tu casa, del colegio y del mercado.",
]

PROPOSITO = [
    "Definir los conceptos de satisfactor, bien y servicio y explicar la diferencia entre ambos.",
    "Describir las cuatro características de los servicios: intangibilidad, inseparabilidad, heterogeneidad y caducidad.",
    "Clasificar los bienes según su origen (libres o económicos), su destino (de consumo, de capital o intermedios), su durabilidad y sus relaciones (sustitutos y complementarios).",
    "Distinguir bienes públicos y privados, explicar la cadena producción-distribución-consumo y reconocer ejemplos del Perú y de la región Piura.",
]

DESARROLLO = [
    ("3.1 Del satisfactor al bien y al servicio",
     ["Las necesidades se renuevan constantemente y, para atenderlas, recurrimos a los satisfactores: todos los medios capaces de cubrir una necesidad o un deseo. Un satisfactor puede ser un objeto físico, como el pan que calma el hambre, o una actividad, como la clase que reduce la ignorancia sobre un tema. La economía agrupa los satisfactores en dos grandes categorías: los bienes, objetos materiales tangibles que se pueden tocar, guardar y comprar, y los servicios, actividades intangibles que se consumen en el momento en que se prestan.",
      "Los servicios tienen cuatro características propias: la intangibilidad (no tienen forma física), la inseparabilidad (su producción y su consumo ocurren al mismo tiempo), la heterogeneidad (dos servicios «iguales» nunca son exactamente idénticos) y la caducidad (no se pueden almacenar). Por caducidad, un asiento vacío de un bus que ya partió es un servicio perdido para siempre. El bien, en cambio, se produce, se guarda cierto tiempo y se transfiere de un dueño a otro mediante la compra-venta."]),
    ("3.2 Clasificación de los bienes",
     ["Según su origen, los bienes se dividen en libres y económicos. Los bienes libres abundan en la naturaleza y se obtienen sin trabajo ni pago, como el aire, la luz del sol y el viento; los bienes económicos son escasos respecto de las necesidades y exigen trabajo, recursos y, normalmente, un pago, como el pan, el cuaderno o el agua entubada. Cuando un bien abundante se vuelve escaso, se convierte en bien económico: el aire de la calle es libre, pero el oxígeno embotellado para las clínicas se compra.",
      "Según su destino, los bienes económicos pueden ser de consumo, de capital o intermedios. Los de consumo satisfacen directamente al consumidor (el pan, la chompa); los de capital sirven para producir otros bienes (la amasadora, la camioneta de reparto) y los intermedios se transforman dentro del producto final (la harina, la tela, el cuero). Según su durabilidad, además, son durables (bicicleta, refrigerador), no durables (pan, lápiz) o perecibles (frutas, leche fresca, pescado fresco)."]),
    ("3.3 Relaciones entre bienes, cadena económica y precio",
     ["Los bienes se relacionan entre sí: los sustitutos se reemplazan entre sí para satisfacer la misma necesidad (arroz y fideo, bus y mototaxi) y los complementarios se usan juntos (pan y queso, impresora y tinta). Según su acceso, los bienes pueden ser públicos, como el alumbrado de la plaza, que beneficia a todos, o privados, como el cuaderno, cuyo uso corresponde al comprador. Por eso el Estado provee los bienes públicos, que el mercado por sí solo produciría en cantidad insuficiente.",
      "Todo bien o servicio recorre la cadena económica: la producción lo crea, la distribución lo lleva del productor al consumidor y el consumo es su uso final. Un bien o servicio tiene utilidad, es decir, capacidad de satisfacer una necesidad, y su valor de cambio se expresa en dinero mediante el precio. La suma del valor de todos los bienes y servicios finales producidos en el país en un año es el Producto Bruto Interno (PBI)."]),
]

CUADRO1 = ("Cuadro comparativo 1. Bien y servicio",
           ["Criterio", "Bien", "Servicio"], [20, 40, 40],
           [("Naturaleza", "Objeto material tangible.", "Actividad o trabajo intangible."),
            ("Almacenamiento", "Se puede guardar y usar o vender después.", "No se almacena; se consume al prestarse."),
            ("Ejemplos", "Pan, cuaderno, bicicleta, casa.", "Clase, consulta médica, transporte en bus.")])

CUADRO2 = ("Cuadro comparativo 2. Bien libre y bien económico",
           ["Criterio", "Bien libre", "Bien económico"], [20, 40, 40],
           [("Disponibilidad", "Abundante frente a las necesidades.", "Escaso frente a las necesidades."),
            ("Forma de obtenerlo", "Directamente de la naturaleza, sin esfuerzo ni pago.", "Exige trabajo, recursos y, normalmente, un precio."),
            ("Ejemplos", "Aire, luz del sol, viento.", "Pan, cuaderno, agua entubada, oxígeno medicinal.")])

PERU_PIURA = [
    "La vida económica peruana se organiza alrededor de bienes y servicios. Los mercaditos y bodegas venden sobre todo bienes de consumo no durables, mientras que los centros comerciales combinan bienes durables con servicios como restaurantes, bancos y cines; el Estado financia servicios públicos de educación, salud, alumbrado y agua. El Perú exporta bienes (minerales, productos agrícolas como el mango, pesca y textiles) y también servicios, sobre todo turísticos, y el valor de todos los bienes y servicios finales producidos en un año constituye su PBI.",
    "La región Piura ofrece ejemplos de todas las clasificaciones del tema. El mango del valle del San Lorenzo y el limón de Chulucanas son bienes de consumo, no durables y perecibles, que exigen cadena de frío para llegar lejos; la filigrana de plata de Catacaos y la cerámica de Chulucanas son bienes durables que combinan materias primas (bienes intermedios) con el trabajo especializado del artesano. Los servicios tienen gran peso regional: el transporte en mototaxi, la banca en las cajas municipales y el turismo en Catacaos, Colán y Máncora; y el agua entubada, en una región seca, es el ejemplo claro de servicio económico que exige captación, tratamiento y redes.",
]

EJERCICIOS = [
    ejercicio_res(1, "Clasificar bienes y servicios con dos criterios",
                  "Clasifica estos elementos: (a) un cuaderno; (b) la clase de historia de hoy; (c) la harina de una panadería; (d) el horno de la panadería; (e) el aire de la calle; (f) el oxígeno medicinal de una clínica (datos ilustrativos).",
                  ["Preguntar por cada elemento si es un objeto o una actividad, y si es escaso y exige esfuerzo para obtenerlo.",
                   "Aplicar el criterio del origen: el aire de la calle es un bien libre; el oxígeno envasado de la clínica es un bien económico, aunque ambos satisfagan necesidades.",
                   "Aplicar el criterio del destino: el cuaderno es de consumo, la clase es un servicio, la harina se transforma en pan (intermedio) y el horno produce panes durante años (capital)."],
                  "(a) bien de consumo; (b) servicio; (c) bien intermedio; (d) bien de capital; (e) bien libre; (f) bien económico."),
    ejercicio_res(2, "La cadena económica del mango de Sullana",
                  "Un productor de mango de Sullana cosecha la fruta, la transporta en camioneta al mercado mayorista; un intermediario la revende a una bodega del barrio y la familia la compra para consumirla. ¿Qué etapas de la cadena económica reconoces y qué tipo de bien es el mango al final?",
                  ["Identificar la producción: el cultivo y la cosecha crean el bien, combinando tierra, trabajo y capital.",
                   "Identificar la distribución: el transporte, la venta mayorista y la reventa en la bodega son servicios que acercan el mango al consumidor.",
                   "Identificar el consumo: la familia compra el mango en la bodega y lo come; cada etapa añade trabajo y costo, lo que explica el precio final."],
                  "Las etapas son producción, distribución y consumo; para la familia, el mango es un bien de consumo, no durable y perecible."),
]

SINTESIS = [
    "Los satisfactores atienden necesidades y deseos: los materiales son bienes y los inmateriales, servicios.",
    "Un bien es un objeto material tangible; un servicio es una actividad intangible que se consume mientras se presta (intangibilidad, inseparabilidad, heterogeneidad y caducidad).",
    "Según su origen, los bienes son libres (abundantes, sin esfuerzo) o económicos (escasos, con costo y precio); según su destino, de consumo, de capital o intermedios.",
    "Según su durabilidad son durables, no durables y perecibles; se relacionan como sustitutos o complementarios y pueden ser públicos o privados.",
    "Bienes y servicios recorren la cadena producción, distribución y consumo; su valor de cambio se expresa como precio y su suma anual es el PBI.",
]

GLOSARIO = [
    ("Satisfactor", "Todo medio, material o inmaterial, capaz de atender una necesidad o un deseo."),
    ("Bien", "Objeto material y tangible que satisface una necesidad directa o indirectamente."),
    ("Servicio", "Actividad intangible que se presta para satisfacer una necesidad y se consume mientras se realiza."),
    ("Utilidad", "Capacidad de un bien o servicio para satisfacer una necesidad."),
    ("Bien libre", "Bien abundante en la naturaleza que se obtiene sin trabajo ni pago."),
    ("Bien económico", "Bien escaso respecto de las necesidades; su obtención exige trabajo y recursos."),
    ("Bien de capital", "Bien que sirve para producir otros bienes o servicios, como una máquina."),
    ("Bien intermedio", "Bien que se transforma o se integra dentro de otro bien durante la producción."),
    ("Bien complementario", "Bien que se usa junto con otro para satisfacer una necesidad."),
    ("PBI", "Producto Bruto Interno: valor de todos los bienes y servicios finales producidos en un país en un periodo."),
]

BIBLIO = [
    "Mankiw, N. G. (2020). Principios de economía (8.ª ed.). Cengage Learning.",
    "Parkin, M. (2018). Economía. Pearson Educación.",
    "Samuelson, P. A., y Nordhaus, W. D. (2010). Economía con aplicaciones a Latinoamérica (19.ª ed.). McGraw-Hill Interamericana.",
]

# ------------------------------------------------------------------
# CUESTIONARIO (22 preguntas: A 10 marcar, B 6 V o F, C 6 completar)
# ------------------------------------------------------------------
CUE_A = [
    ("La economía llama bien a:",
     "toda actividad que se consume mientras se presta.",
     "todo objeto material tangible capaz de satisfacer una necesidad.",
     "cualquier cantidad de dinero que se guarda en un banco.",
     "todo aquello que se obtiene sin esfuerzo ni pago.", "B"),
    ("¿Cuál de las siguientes NO es una característica de los servicios?",
     "La intangibilidad: no tienen forma física.",
     "La inseparabilidad entre producción y consumo.",
     "La capacidad de almacenarse para venderlos más tarde.",
     "La heterogeneidad: varían según quién los presta.", "C"),
    ("El arroz y el fideo, usados como base del almuerzo, son un ejemplo de:",
     "bienes sustitutos.",
     "bienes complementarios.",
     "bienes de capital.",
     "bienes libres.", "A"),
    ("Un servicio se diferencia principalmente de un bien porque:",
     "siempre cuesta menos dinero que cualquier producto.",
     "puede guardarse en un almacén para venderlo después.",
     "no necesita de ninguna persona para prestarse.",
     "es intangible y se consume mientras se está prestando.", "D"),
    ("La harina que una panadería convierte en pan es un bien:",
     "de consumo final.",
     "libre.",
     "de capital.",
     "intermedio.", "D"),
    ("La amasadora que una panadería usa para producir panes durante años es un bien:",
     "de consumo no durable.",
     "perecible.",
     "de capital.",
     "intermedio.", "C"),
    ("Los bienes libres se caracterizan por:",
     "abundar en la naturaleza y obtenerse sin esfuerzo ni pago.",
     "exigir siempre dinero para obtenerlos.",
     "ser escasos respecto de las necesidades.",
     "producirse únicamente en las fábricas.", "A"),
    ("El alumbrado público de una plaza es un ejemplo de:",
     "bien privado, porque ilumina a quien paga.",
     "bien de capital, porque produce electricidad.",
     "bien público, porque beneficia a todos y es difícil cobrar por persona.",
     "servicio personal, porque cada vecino lo contrata aparte.", "C"),
    ("La filigrana de plata de Catacaos es un bien:",
     "intermedio, porque se funde en otros productos.",
     "libre, porque la plata abunda en la naturaleza.",
     "perecible, porque se descompone rápidamente.",
     "de consumo durable, porque se usa y se conserva mucho tiempo.", "D"),
    ("El Producto Bruto Interno (PBI) de un país mide:",
     "solo el valor de los bienes que produce.",
     "el valor de todos los bienes y servicios finales producidos en un periodo.",
     "la cantidad de tiendas y mercados que tiene el país.",
     "solo el valor de los servicios que presta el Estado.", "B"),
]

FILAS_B = [
    ("Un servicio se puede guardar en un almacén para venderlo más tarde.", "F"),
    ("El aire de la calle es un ejemplo de bien libre.", "V"),
    ("Los bienes de capital satisfacen directamente las necesidades del consumidor final.", "F"),
    ("La tela es un bien intermedio porque se integra dentro de la chompa.", "V"),
    ("Dos cortes de pelo del mismo barbero siempre son exactamente idénticos.", "F"),
    ("Un mismo objeto puede ser bien de consumo o bien de capital según el uso que se le dé.", "V"),
]

JUST_B = {
    1: ("F", "Por caducidad, los servicios no se almacenan: se consumen mientras se prestan."),
    2: ("V", "Abunda en la naturaleza y se obtiene sin esfuerzo ni pago: es un bien libre."),
    3: ("F", "Los bienes de capital producen otros bienes; el consumo directo corresponde a los bienes de consumo."),
    4: ("V", "La tela desaparece dentro de la chompa: exactamente la definición de bien intermedio."),
    5: ("F", "La heterogeneidad implica variabilidad: dos servicios nunca son exactamente idénticos."),
    6: ("V", "El destino clasifica el bien: la computadora de la casa es de consumo y la de la empresa, de capital."),
}

ITEMS_C = [
    "Los [L] son objetos materiales tangibles que satisfacen necesidades, como un pan o un cuaderno.",
    "Los [L] son actividades intangibles que satisfacen necesidades mientras se prestan.",
    "La [L] de un bien es su capacidad de satisfacer una necesidad.",
    "El valor de [L] de un bien se expresa en dinero mediante el precio.",
    "La [L] es la etapa de la cadena económica que lleva los bienes del productor al consumidor.",
    "Un bien [L] es aquel que se transforma o se integra dentro de otro bien durante la producción.",
]

JUST_C = {
    1: ("bienes", "Objetos materiales tangibles que satisfacen necesidades."),
    2: ("servicios", "Actividades intangibles consumidas mientras se prestan."),
    3: ("utilidad", "Capacidad de un bien o servicio para satisfacer una necesidad."),
    4: ("cambio", "El valor de cambio se expresa en dinero como precio."),
    5: ("distribución", "Etapa que traslada bienes y servicios del productor al consumidor."),
    6: ("intermedio", "Se transforma o se integra dentro de otro bien (harina, tela, cuero)."),
}

OBS = ("Las prácticas calificadas A, B y C de este tema contienen 20 preguntas de 1 punto, "
       "solo con formatos de marcar la alternativa correcta, V o F y completar enunciados. "
       "Las claves de opción múltiple están balanceadas (dos o tres por letra) y las respuestas "
       "V o F se reparten en tres de cada una. Se recomienda aplicar la práctica A tras la clase, "
       "la B como reforzamiento y la C como recuperación; el cuestionario de esta página sirve "
       "de preparación previa.")

# ------------------------------------------------------------------
# PRÁCTICAS (10 marcar + 6 V o F + 4 completar, 1 punto cada una)
# ------------------------------------------------------------------
OM_A = [
    ("¿Cuál de los siguientes es un servicio?",
     ["Una bicicleta de carrera.",
      "Un cuaderno de espiral.",
      "Una clase de refuerzo escolar.",
      "Un balón de gas doméstico."], "C",
     "La clase es una actividad intangible que se consume mientras se presta."),
    ("Una característica propia de los servicios es que:",
     ["su producción y su consumo ocurren al mismo tiempo.",
      "siempre se almacenan en depósitos grandes.",
      "todos cuestan exactamente lo mismo.",
      "son siempre tangibles y medibles."], "A",
     "Es la inseparabilidad: el servicio se produce y se consume simultáneamente."),
    ("El tractor de un fundo agrícola es un bien:",
     ["libre.",
      "de capital.",
      "intermedio.",
      "perecible."], "B",
     "El tractor produce otros bienes (cosechas) durante años: bien de capital."),
    ("¿Cuál de los siguientes es un bien libre?",
     ["El oxígeno embotellado de una clínica.",
      "El agua entubada de la ciudad.",
      "El pan de una bodega.",
      "El viento que corre en el campo."], "D",
     "El viento abunda y se obtiene sin esfuerzo ni pago: bien libre."),
    ("La tela que un taller de confecciones convierte en chompas es un bien:",
     ["de consumo final.",
      "intermedio.",
      "de capital.",
      "público."], "B",
     "La tela se integra y desaparece dentro de la chompa: bien intermedio."),
    ("El orden correcto de la cadena económica es:",
     ["consumo, producción y distribución.",
      "distribución, consumo y producción.",
      "producción, distribución y consumo.",
      "consumo, distribución y producción."], "C",
     "Primero se produce, luego se distribuye hasta el consumidor y al final se consume."),
    ("¿Cuál de los siguientes es un bien perecible?",
     ["El pescado fresco de Paita.",
      "La cerámica de Chulucanas.",
      "Un televisor nuevo.",
      "Un libro de literatura."], "A",
     "El pescado fresco se descompone con rapidez: bien perecible."),
    ("Si el precio del balón de gas sube mucho y las familias usan menos la cocina, es porque son bienes:",
     ["sustitutos.",
      "libres.",
      "intermedios.",
      "complementarios."], "D",
     "Se usan juntos (la cocina necesita gas): complementarios."),
    ("El alumbrado público de una avenida es un ejemplo de:",
     ["bien privado, porque ilumina a quien paga.",
      "bien de capital, porque produce electricidad.",
      "bien público, porque beneficia a todos y es difícil cobrar por persona.",
      "servicio personal, porque cada vecino lo contrata aparte."], "C",
     "El alumbrado beneficia a todos sin poder cobrar por persona: bien público."),
    ("El Producto Bruto Interno (PBI) mide:",
     ["solo el valor de los bienes que exporta el país.",
      "el valor de todos los bienes y servicios finales producidos en un periodo.",
      "la cantidad de tiendas y mercados del país.",
      "solo el valor de los servicios del Estado."], "B",
     "El PBI suma el valor de todos los bienes y servicios finales del periodo."),
]

VF_A = [
    ("La consulta del médico es un bien porque se paga con dinero.", "F",
     "La consulta es un servicio: actividad intangible que se consume mientras se presta."),
    ("Un bien intermedio desaparece dentro del producto final, mientras que la máquina permanece.", "V",
     "Es la diferencia esencial entre bien intermedio y bien de capital."),
    ("El precio de un bien refleja únicamente cuánta publicidad recibió el producto.", "F",
     "El precio refleja la utilidad, los costos de producción y la escasez del bien."),
    ("La plancha de ropa de una casa es un bien durable, porque se usa muchas veces durante años.", "V",
     "Se usa muchas veces durante un periodo largo: bien durable."),
    ("El aire de la calle es un ejemplo de bien libre.", "V",
     "Abunda en la naturaleza y se obtiene sin esfuerzo ni pago."),
    ("Los bienes de capital satisfacen directamente las necesidades del consumidor final.", "F",
     "Los bienes de capital producen otros bienes; el consumo directo corresponde a los bienes de consumo."),
]

CP_A = [
    ("Completa: la [L] es la etapa de la cadena económica en la que se crea el bien o el servicio.",
     "producción", "Etapa en la que se crea el bien o servicio (cosecha, fabricación, clase)."),
    ("Completa: los [L] son bienes que se usan juntos para satisfacer una necesidad, como la impresora y la tinta.",
     "complementarios", "Bienes que se usan juntos; si sube el precio de uno, cae el uso del otro."),
    ("Completa: los bienes [L] abundan en la naturaleza y se obtienen sin trabajo ni pago.",
     "libres", "Definición de bien libre estudiada en la separata."),
    ("Completa: un servicio no se puede [L]: se consume mientras se presta.",
     "almacenar", "Por caducidad, si no se consume al prestarse, se pierde."),
]

OM_B = [
    ("¿Cuál de los siguientes es un bien?",
     ["El corte de pelo en la barbería.",
      "El transporte en mototaxi.",
      "La mochila escolar.",
      "La consulta médica."], "C",
     "La mochila es un objeto material tangible; las demás son servicios."),
    ("La caducidad de los servicios significa que:",
     ["tienen un precio muy alto.",
      "no se pueden almacenar: se consumen mientras se prestan.",
      "siempre son idénticos entre sí.",
      "durarán muchos años sin dañarse."], "B",
     "Por caducidad, si el servicio no se consume al prestarse, se pierde."),
    ("La mototaxi que una bodega usa para repartir pedidos es un bien:",
     ["de consumo.",
      "libre.",
      "perecible.",
      "de capital."], "D",
     "Sirve para producir el servicio de reparto durante años: bien de capital."),
    ("El cuero que el zapatero convierte en zapatos es un bien:",
     ["intermedio.",
      "de consumo final.",
      "de capital.",
      "público."], "A",
     "El cuero se transforma dentro del zapato: bien intermedio."),
    ("¿Cuál de los siguientes NO es un bien libre?",
     ["El viento.",
      "La luz del sol.",
      "El aire de la calle.",
      "El oxígeno embotellado de una clínica."], "D",
     "El oxígeno envasado exige producción y se compra: bien económico."),
    ("La etapa de la cadena económica en la que se crea el bien o el servicio se llama:",
     ["consumo.",
      "distribución.",
      "producción.",
      "intercambio."], "C",
     "La producción crea el bien o servicio; la distribución lo acerca y el consumo lo usa."),
    ("El mango piurano que la familia compra y come en la misma semana es un bien:",
     ["de consumo, no durable y perecible.",
      "de capital.",
      "intermedio.",
      "libre."], "A",
     "Satisface directamente a la familia, se agota con pocos usos y se descompone rápido."),
    ("Si el precio del arroz sube mucho y muchas familias compran más fideo, ambos bienes son:",
     ["complementarios.",
      "sustitutos.",
      "libres.",
      "públicos."], "B",
     "Satisfacen la misma necesidad y se reemplazan entre sí: sustitutos."),
    ("¿Cuál de los siguientes es un ejemplo de servicio público?",
     ["La educación en un colegio estatal.",
      "La compra de un cuaderno.",
      "La fila del pan en la bodega.",
      "El préstamo de una caja municipal."], "A",
     "El Estado presta educación y salud para toda la población; el préstamo es un servicio financiero."),
    ("El valor de cambio de un bien se expresa en dinero mediante:",
     ["la publicidad.",
      "la utilidad.",
      "el precio.",
      "la cadena de distribución."], "C",
     "El precio es la cantidad de dinero que se paga por el bien o servicio."),
]

VF_B = [
    ("Los bienes de capital se consumen directamente, como los alimentos.", "F",
     "Los bienes de capital sirven para producir otros bienes; el consumo directo corresponde a los bienes de consumo."),
    ("El valor de uso es la utilidad directa que un bien tiene para quien lo posee.", "V",
     "Es la definición de valor de uso estudiada en la separata."),
    ("Dos clases del mismo profesor siempre son exactamente idénticas.", "F",
     "Por heterogeneidad, dos servicios nunca son exactamente idénticos."),
    ("La limpieza de la plaza la presta el municipio para todos: es un servicio público.", "V",
     "El Estado presta servicios públicos para toda la población."),
    ("Un servicio se puede guardar en un almacén para venderlo más tarde.", "F",
     "Por caducidad, el servicio se consume mientras se presta y no se almacena."),
    ("La harina es un bien intermedio porque se transforma dentro del pan.", "V",
     "Se integra y desaparece dentro del producto final: bien intermedio."),
]

CP_B = [
    ("Completa: la [L] es la capacidad de un bien o servicio para satisfacer una necesidad.",
     "utilidad", "Definición de utilidad estudiada en la separata."),
    ("Completa: un bien [L] es aquel que puede usarse muchas veces durante un periodo largo, como una bicicleta.",
     "durable", "Los durables soportan muchos usos; los no durables se agotan pronto."),
    ("Completa: la [L] es la etapa de la cadena económica que lleva los bienes y servicios del productor al consumidor.",
     "distribución", "Incluye transporte, almacenamiento y venta mayorista y minorista."),
    ("Completa: el pan y el queso que se consumen juntos en el desayuno son bienes [L].",
     "complementarios", "Se usan juntos para satisfacer la misma necesidad."),
]

OM_C = [
    ("¿Cuál de los siguientes es un bien de capital?",
     ["El pan del desayuno.",
      "El horno de una pizzería.",
      "Un cuaderno nuevo.",
      "La lechuga de la ensalada."], "B",
     "El horno produce otros bienes (pizzas) durante años: bien de capital."),
    ("La intangibilidad de los servicios significa que:",
     ["no tienen forma física: no se pueden tocar ni pesar.",
      "se pueden guardar durante años.",
      "todos cuestan lo mismo.",
      "se producen únicamente en fábricas."], "A",
     "Los servicios son actividades sin cuerpo físico; el bien es el tangible."),
    ("La harina que se convierte en pan es un bien:",
     ["de capital.",
      "libre.",
      "intermedio.",
      "público."], "C",
     "La harina desaparece dentro del pan: bien intermedio."),
    ("Un bien sustituto del transporte en bus urbano es:",
     ["el balón de gas.",
      "la impresora.",
      "el pan.",
      "el mototaxi."], "D",
     "Bus y mototaxi satisfacen la misma necesidad de traslado: sustitutos."),
    ("La etapa de la cadena económica que lleva los bienes del productor al consumidor es:",
     ["la distribución.",
      "la producción.",
      "el consumo.",
      "la utilidad."], "A",
     "La distribución traslada el bien mediante transporte y venta."),
    ("La filigrana de plata de Catacaos y la cerámica de Chulucanas se clasifican como bienes:",
     ["libres.",
      "intermedios.",
      "perecibles.",
      "de consumo durables."], "D",
     "Son objetos que se conservan y usan mucho tiempo: bienes de consumo durables."),
    ("¿Cuál de los siguientes es un bien libre?",
     ["El agua entubada de la ciudad.",
      "La luz del sol.",
      "El pan de la bodega.",
      "El oxígeno embotellado."], "B",
     "La luz del sol abunda y se obtiene sin esfuerzo ni pago."),
    ("La impresora y sus tintas son bienes:",
     ["sustitutos.",
      "libres.",
      "complementarios.",
      "públicos."], "C",
     "Se usan juntos; si se compran menos impresoras, se venden menos tintas."),
    ("La capacidad de un bien o servicio para satisfacer una necesidad se llama:",
     ["precio.",
      "caducidad.",
      "publicidad.",
      "utilidad."], "D",
     "La utilidad es la capacidad de satisfacer una necesidad."),
    ("¿Cuál de los siguientes es un ejemplo de servicio?",
     ["Una consulta en una posta médica.",
      "Un refrigerador nuevo.",
      "Una funda de celular.",
      "Una pelota de fútbol."], "A",
     "La consulta es una actividad intangible que se consume mientras se presta."),
]

VF_C = [
    ("El agua entubada es un bien libre porque el agua cae del cielo.", "F",
     "El agua entubada exige captación, tratamiento y redes: es un servicio económico que se paga."),
    ("El consumo es la etapa en la que se usa el bien o servicio para satisfacer la necesidad.", "V",
     "Es la etapa final de la cadena producción-distribución-consumo."),
    ("Un bien perecible puede guardarse años sin dañarse.", "F",
     "Los perecibles se descomponen con rapidez y exigen consumirse pronto o conservarse."),
    ("La señal de radio abierta es un bien público: el uso de un oyente no impide el de los demás.", "V",
     "Su uso por una persona no impide el de las otras: bien público."),
    ("La amasadora de una panadería es un bien de consumo final.", "F",
     "Produce otros bienes (panes) durante años: es un bien de capital."),
    ("El mismo objeto puede ser bien de consumo o bien de capital según el uso que se le dé.", "V",
     "La computadora de la casa es de consumo; la de la oficina, de capital."),
]

CP_C = [
    ("Completa: la [L] de un servicio implica que su producción y su consumo son simultáneos.",
     "inseparabilidad", "El servicio se produce y se consume al mismo tiempo y lugar."),
    ("Completa: los [L] son bienes que pueden reemplazarse entre sí para satisfacer la misma necesidad.",
     "sustitutos", "Como arroz y fideo, bus y mototaxi, té y café."),
    ("Completa: los bienes [L], como el alumbrado público, benefician a todas las personas y suele proveerlos el Estado.",
     "públicos", "El uso de uno no impide el de los demás y es difícil cobrar por persona."),
    ("Completa: el conjunto de bienes y servicios finales producidos en el país en un año se llama [L].",
     "Producto Bruto Interno (PBI)", "Indicador macroeconómico presentado en el Tema 01."),
]

PRA = {"A": {"om": OM_A, "vf": VF_A, "cp": CP_A},
       "B": {"om": OM_B, "vf": VF_B, "cp": CP_B},
       "C": {"om": OM_C, "vf": VF_C, "cp": CP_C}}


# ------------------------------------------------------------------
# ENSAMBLAJE
# ------------------------------------------------------------------
def separata():
    return separata_body(INTRO, PROPOSITO, DESARROLLO, FIG1, CUADRO1, CUADRO2,
                         PERU_PIURA, EJERCICIOS, SINTESIS, GLOSARIO, BIBLIO)


def cuestionario():
    rows = sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C)
    dists = {}
    for letra in "ABC":
        d = {L: 0 for L in "ABCD"}
        for (e, alts, k, j) in PRA[letra]["om"]:
            d[k] += 1
        dists[letra] = d
    return cuestionario_body(CUE_A, FILAS_B, ITEMS_C, rows, OBS, dists)


def practicas():
    salida = []
    for letra in "ABC":
        d = PRA[letra]
        items = []
        n = 1
        for e, alts, k, j in d["om"]:
            items.append(OM1(n, e, alts))
            n += 1
        for e, r, j in d["vf"]:
            items.append(VF(n, e))
            n += 1
        for t, r, j in d["cp"]:
            items.append(CP(n, t))
            n += 1
        sol = [(k, j) for e, alts, k, j in d["om"]]
        sol += [(r, j) for e, r, j in d["vf"]]
        sol += [(r, j) for t, r, j in d["cp"]]
        salida.append(("".join(items), sol))
    return salida


if __name__ == "__main__":
    ensamblar_tema(3, NOMBRE, CARPETA, separata, cuestionario, practicas())
