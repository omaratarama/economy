#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 01 de 1.º de secundaria — versión REDUCIDA (acuerdo del propietario,
2026-12-04): separata de 9 apartados condensada, cuestionario de 22 preguntas
(marcar / V o F / completar) y prácticas de 20 preguntas de 1 punto sin juicio
crítico. El contenido procede de la separata y cuestionarios ya aprobados del
tema, condensados sin agregar hechos nuevos. Los apuntes de pizarra existentes
no se tocan."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ed_1ro_tpl import (ensamblar_tema, separata_body, cuestionario_body,
                        sol_cuest_rows, ejercicio_res, OM1, VF, CP)

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/1RO_SECUNDARIA"
NOMBRE = "Introducción a la Economía"
CARPETA = "01_INTRODUCCION_A_LA_ECONOMIA"

_sep_vieja = open(os.path.join(BASE, CARPETA, "separata.html"), encoding="utf-8").read()
FIG1 = re.search(r"<figure.*?</figure>", _sep_vieja, re.S).group(0)

# ------------------------------------------------------------------
# SEPARATA REDUCIDA
# ------------------------------------------------------------------
INTRO = [
    "Todas las personas toman decisiones económicas a diario: un estudiante que reparte su asignación entre útiles y pasatiempos, una familia que elige entre reparar la refrigeradora o comprar otra, o el Estado que decide entre construir carreteras o comprar libros escolares. La economía es la herramienta que permite entender por qué hay que elegir, cómo hacerlo mejor y qué consecuencias tienen esas decisiones.",
    "En este primer tema se estudia qué es la economía, de dónde viene su nombre, por qué es una ciencia social y cuáles son sus ramas y enfoques. La disciplina se consolidó de manera independiente en 1776, con la obra de Adam Smith, y estas ideas fundamentarán todos los temas siguientes del curso.",
]

PROPOSITO = [
    "Explicar qué estudia la economía, el significado de su nombre y su origen histórico.",
    "Describir por qué la escasez obliga a elegir y qué es el costo de oportunidad.",
    "Diferenciar bien y servicio, microeconomía y macroeconomía, y economía positiva y normativa.",
    "Reconocer a los agentes económicos y las tres preguntas fundamentales de toda sociedad, con ejemplos del Perú y de la región Piura.",
]

DESARROLLO = [
    ("3.1 ¿Qué estudia la economía? La escasez y la elección",
     ["La palabra economía proviene del griego oikos («casa») y nomos («norma» o «regla»): en su origen designaba la administración ordenada del hogar. Hoy es la ciencia social que estudia cómo las personas, las empresas y el Estado administran recursos limitados (dinero, tiempo, tierra, trabajo) para satisfacer necesidades ilimitadas. Gregory Mankiw la define como la ciencia que estudia cómo administra la sociedad sus recursos escasos.",
      "El punto de partida es la escasez: los recursos no alcanzan para todas las necesidades y deseos, ni en una familia ni en un país rico. La escasez no es lo mismo que la pobreza: afecta a toda sociedad y obliga a elegir. Toda elección implica una disyuntiva —renunciar a otras alternativas— y el valor de la mejor alternativa abandonada se llama costo de oportunidad."]),
    ("3.2 Bienes, servicios y agentes económicos",
     ["Las decisiones económicas giran en torno a los bienes y los servicios. Un bien es un objeto material, tangible, que satisface una necesidad: un cuaderno, un pan, una pelota. Un servicio es una actividad intangible que se consume mientras se presta: una clase, una consulta médica, un viaje en bus. El bien se puede guardar para usarlo después; el servicio no se puede almacenar.",
      "En la economía participan tres agentes: las familias, que consumen y ofrecen su trabajo; las empresas, que organizan la producción; y el Estado, que establece las reglas, cobra impuestos y brinda servicios públicos. Como los recursos no alcanzan para todo, toda sociedad debe responder además tres preguntas: ¿qué producir?, ¿cómo producir? y ¿para quién producir?"]),
    ("3.3 Las ramas y los enfoques de la economía",
     ["La economía es una ciencia social porque estudia el comportamiento humano en la sociedad, siguiendo un método: observa la realidad, plantea hipótesis y las contrasta con datos. Se divide en dos ramas. La microeconomía estudia las decisiones de las unidades individuales, como el gasto de una familia o el precio de las limas en un mercado; la macroeconomía estudia el conjunto del país, con variables como el Producto Bruto Interno (PBI), la inflación y el desempleo.",
      "Existen además dos enfoques complementarios. La economía positiva describe y explica la realidad con afirmaciones verificables («el precio del arroz aumentó en el último mes»); la economía normativa expresa juicios sobre lo que debería hacerse («el Estado debería subsidiar el arroz»). Distinguir ambos enfoques evita confundir hechos comprobables con opiniones."]),
]

CUADRO1 = ("Cuadro comparativo 1. Microeconomía y macroeconomía",
           ["Criterio", "Microeconomía", "Macroeconomía"], [20, 40, 40],
           [("¿Qué analiza?", "Las decisiones de unidades individuales: una familia, una empresa, un mercado específico.", "El conjunto de la economía de un país y sus variables agregadas."),
            ("¿Qué variables usa?", "Precio de un producto, cantidad vendida, costo de producción de una empresa.", "PBI, inflación, desempleo, tipo de cambio."),
            ("Ejemplos", "La decisión de gasto semanal de una familia; el precio de las limas en un mercado de Piura.", "El crecimiento del PBI del Perú; el aumento generalizado de los precios.")])

CUADRO2 = ("Cuadro comparativo 2. Bien y servicio",
           ["Criterio", "Bien", "Servicio"], [20, 40, 40],
           [("Definición", "Objeto material capaz de satisfacer una necesidad.", "Actividad intangible que satisface una necesidad al prestarse."),
            ("¿Se puede guardar?", "Sí, por lo general: se usa la próxima semana.", "No: se consume mientras se realiza."),
            ("Ejemplos", "Un pan, una pelota, un cuaderno, una moto.", "Una clase, una consulta médica, un viaje en bus.")])

PERU_PIURA = [
    "Las ideas del tema se observan en la economía peruana. El presupuesto público, que administra el Ministerio de Economía y Finanzas (MEF), es una gran disyuntiva: cada sol destinado a educación, salud o carreteras es un sol que no va a otro sector. La estructura productiva del país, exportadora de minerales y de productos agrícolas de alto valor como arándanos y espárragos, muestra decisiones de qué producir; y las instituciones como el INEI y el Banco Central de Reserva (BCRP) publican los datos que permiten distinguir lo que ocurre (economía positiva) de lo que se recomienda (economía normativa).",
    "En la región Piura, un productor de mango o de banano orgánico del valle del Chira que destina su parcela a la exportación está respondiendo «qué producir», porque la misma tierra y el mismo agua no pueden usarse para otro cultivo a la vez: su costo de oportunidad es la venta local que abandona. Ejemplos similares aparecen en la pesca del puerto de Paita, en la actividad petrolera de Talara y en los servicios turísticos de Máncora.",
]

EJERCICIOS = [
    ejercicio_res(1, "La decisión de Ana y su costo de oportunidad",
                  "Ana tiene S/10 y evalúa tres alternativas: comprar 2 cuadernos, comprar 1 carpeta de dibujo o ahorrar el dinero (datos hipotéticos). Decide comprar los 2 cuadernos. ¿Qué gastó, qué dejó de lado y cuál es su costo de oportunidad?",
                  ["Identificar los datos: el recurso disponible es S/10 y hay tres alternativas excluyentes.",
                   "Identificar la elección: Ana gastó la totalidad del recurso en los 2 cuadernos.",
                   "Aplicar el concepto: el costo de oportunidad es la mejor alternativa abandonada, no todas las que se pierden."],
                  "Gastó S/10; su costo de oportunidad es la carpeta de dibujo, si era la opción más valiosa entre las abandonadas."),
    ejercicio_res(2, "Economía positiva o economía normativa",
                  "Clasifica estos enunciados: (a) «El precio del pan subió la semana pasada»; (b) «El gobierno debería congelar el precio del pan»; (c) «En mi distrito se abrieron tres bodegas este mes».",
                  ["Recordar la regla: la economía positiva describe hechos verificables; la normativa expresa juicios sobre lo que debería hacerse.",
                   "Evaluar (a) y (c): ambos afirman hechos que se pueden comprobar con datos: son positivos.",
                   "Evaluar (b): usa el verbo «debería» y propone una acción: expresa un juicio de valor: es normativo."],
                  "(a) y (c) son economía positiva; (b) es economía normativa."),
]

SINTESIS = [
    "La economía es la ciencia social que estudia cómo se administran recursos limitados para satisfacer necesidades ilimitadas.",
    "La escasez es una condición universal: obliga a elegir y toda elección tiene un costo de oportunidad: la mejor alternativa abandonada.",
    "Un bien es tangible y se almacena; un servicio es intangible y se consume mientras se presta.",
    "La microeconomía estudia unidades individuales; la macroeconomía, el conjunto del país (PBI, inflación, desempleo).",
    "La economía positiva describe lo que es con datos; la normativa opina sobre lo que debería ser. Los agentes económicos son las familias, las empresas y el Estado.",
]

GLOSARIO = [
    ("Economía", "Ciencia social que estudia cómo se administran recursos limitados para satisfacer necesidades ilimitadas."),
    ("Escasez", "Condición en la que los recursos no alcanzan para todas las necesidades y deseos; afecta a toda sociedad."),
    ("Bien", "Objeto material, tangible, capaz de satisfacer una necesidad (un cuaderno, un pan)."),
    ("Servicio", "Actividad intangible que se consume mientras se presta (una clase, una consulta médica)."),
    ("Agente económico", "Unidad que toma decisiones económicas: las familias, las empresas y el Estado."),
    ("Microeconomía", "Rama que estudia las decisiones de familias, empresas y mercados específicos."),
    ("Macroeconomía", "Rama que estudia el conjunto de un país: PBI, inflación, desempleo."),
    ("Economía positiva", "Enfoque que describe y explica la realidad económica con afirmaciones verificables."),
    ("Economía normativa", "Enfoque que expresa juicios de valor sobre lo que debería hacerse."),
    ("Costo de oportunidad", "Valor de la mejor alternativa que se abandona al tomar una decisión."),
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
    ("La economía es principalmente la ciencia social que estudia:",
     "el origen de las lenguas y de las culturas antiguas.",
     "cómo las sociedades administran recursos limitados ante necesidades ilimitadas.",
     "la manera en que los gobiernos redactan sus leyes y constituciones.",
     "el movimiento de los astros y su supuesto efecto sobre las cosechas.", "B"),
    ("La palabra economía proviene del griego y significa:",
     "«riqueza de las naciones».",
     "«ciencia del dinero y del comercio».",
     "«orden del Estado y sus leyes».",
     "«administración de la casa».", "D"),
    ("Un bien es:",
     "una persona que trabaja y recibe ingresos por su labor.",
     "un objeto material capaz de satisfacer una necesidad.",
     "una institución que regula los precios del mercado.",
     "una actividad que se consume mientras se está prestando.", "B"),
    ("Un servicio se diferencia de un bien principalmente porque:",
     "siempre cuesta más dinero que cualquier producto físico.",
     "no necesita de ninguna persona que lo produzca.",
     "puede guardarse en un almacén para venderlo después.",
     "es intangible y se consume mientras se presta.", "D"),
    ("¿Qué situación pertenece al campo de la macroeconomía?",
     "El precio de las limas en un mercado local de Piura.",
     "La decisión de gasto mensual de una familia concreta.",
     "La producción diaria de una panadería del centro de la ciudad.",
     "La variación del PBI del Perú en un periodo determinado.", "D"),
    ("La microeconomía se encarga de estudiar:",
     "las decisiones de familias y empresas, y los mercados específicos.",
     "el comportamiento promedio de todos los países del mundo.",
     "únicamente las tasas de interés que fija el Banco Central.",
     "la evolución del dinero desde las civilizaciones antiguas.", "A"),
    ("Una afirmación de economía positiva es la que:",
     "recomienda qué debe hacer el gobierno para reducir precios.",
     "expresa un juicio personal sobre lo que es justo o injusto.",
     "describe la realidad económica tal como se puede verificar.",
     "propone recetas morales para administrar el dinero.", "C"),
    ("Adam Smith es reconocido en la historia de la economía porque:",
     "publicó en 1776 la obra que funda la economía como ciencia independiente.",
     "inventó la primera moneda acuñada en el mundo antiguo.",
     "fundó el Banco Central de Reserva del Perú en el siglo XX.",
     "creó la primera bolsa de valores de América Latina.", "A"),
    ("El principio «las personas enfrentan disyuntivas» significa que:",
     "todas las decisiones humanas son gratuitas e inmediatas.",
     "al elegir una opción, se renuncia necesariamente a otras.",
     "el dinero puede comprar cualquier cosa sin ningún sacrificio.",
     "las personas siempre obtienen todo lo que desean sin límite.", "B"),
    ("Los agentes económicos son:",
     "los registros donde se anotan los gastos de una familia.",
     "los impuestos que el gobierno cobra cada año.",
     "las familias, las empresas y el Estado.",
     "las máquinas que producen bienes dentro de una fábrica.", "C"),
]

FILAS_B = [
    ("La escasez afecta únicamente a las familias de menores recursos.", "F"),
    ("La economía estudia cómo se satisfacen necesidades con recursos limitados.", "V"),
    ("Los servicios son bienes tangibles que se pueden guardar en un almacén.", "F"),
    ("Ante la escasez, elegir una alternativa implica renunciar a otras.", "V"),
    ("La economía se consolidó como ciencia independiente con la obra de Adam Smith en 1776.", "V"),
    ("Las preguntas «qué, cómo y para quién producir» solo se responden en los países ricos.", "F"),
]

JUST_B = {
    1: ("F", "La escasez afecta a toda sociedad y a todos los agentes, porque los recursos son limitados en cualquier país."),
    2: ("V", "Es el núcleo de la definición de economía estudiada en la separata."),
    3: ("F", "Los servicios son intangibles y se consumen mientras se prestan; no se almacenan."),
    4: ("V", "Es el principio de las disyuntivas: elegir implica renunciar."),
    5: ("V", "Con la obra de 1776 la economía se independiza como disciplina."),
    6: ("F", "Las tres preguntas se plantean en toda sociedad, rica o pobre, porque la escasez es universal."),
}

ITEMS_C = [
    "La palabra economía se forma con las raíces griegas oikos, que significa «casa», y nomos, que significa [L].",
    "Los [L] son objetos materiales que satisfacen necesidades, como un cuaderno o un pan.",
    "Las [L] son actividades intangibles que satisfacen necesidades mientras se prestan.",
    "La [L] es la rama de la economía que estudia el conjunto de la economía de un país.",
    "Al tomar una decisión, la mejor alternativa que se abandona se llama [L].",
    "La economía [L] describe la realidad como es, mientras que la economía [L] señala cómo debería ser.",
]

JUST_C = {
    1: ("norma / regla / ley", "Se aceptan «norma», «regla» o «ley», y equivalentes como «administración» o «gestión» del hogar."),
    2: ("bienes", "Objetos materiales tangibles que satisfacen necesidades."),
    3: ("servicios", "Actividades intangibles consumidas mientras se prestan."),
    4: ("macroeconomía", "Estudia agregados nacionales como el PBI, la inflación y el desempleo."),
    5: ("costo de oportunidad", "Valor de la mejor alternativa abandonada al decidir."),
    6: ("positiva; normativa", "La positiva describe (lo que es); la normativa opina (lo que debería ser)."),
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
    ("La economía es la ciencia social que estudia:",
     ["las decisiones políticas de los partidos y sus campañas.",
      "el movimiento de los cuerpos celestes y de las mareas.",
      "cómo administra la sociedad sus recursos escasos.",
      "la clasificación de las especies de plantas y animales."], "C",
     "Definición central de la economía; las demás opciones pertenecen a otras ciencias."),
    ("Las raíces griegas oikos y nomos significan, respectivamente:",
     ["«casa» y «norma» o «regla».",
      "«mercado» y «moneda».",
      "«trabajo» y «riqueza».",
      "«Estado» y «leyes»."], "A",
     "Oikos = casa; nomos = norma o regla: administración de la casa."),
    ("¿Cuál de las siguientes es un ejemplo de servicio?",
     ["Un cuaderno de espiral.",
      "Una naranja recién cosechada.",
      "Una computadora portátil.",
      "Una clase de refuerzo escolar."], "D",
     "La clase es una actividad intangible que se consume mientras se presta."),
    ("La escasez es:",
     ["la falta de dinero de una familia concreta.",
      "la condición en que los recursos no alcanzan para todas las necesidades.",
      "el aumento generalizado de los precios de un país.",
      "la abundancia de bienes en los grandes almacenes."], "B",
     "Definición de escasez como condición general; C describe la inflación."),
    ("¿Cuál de las siguientes cuestiones corresponde a la macroeconomía?",
     ["El precio de las limas en un mercado de Piura.",
      "El menú de productos de una panadería del barrio.",
      "El presupuesto semanal de gasto de una familia.",
      "El aumento generalizado de los precios en el país."], "D",
     "El aumento generalizado de precios es una variable agregada del país."),
    ("¿Cuál de los siguientes es un enunciado de economía positiva?",
     ["«El Estado debería subsidiar el arroz para las familias.»",
      "«Lo mejor sería que todas las personas ahorraran cada mes.»",
      "«El precio del arroz aumentó en el último mes.»",
      "«Los impuestos son demasiado altos, a mi criterio.»"], "C",
     "Afirmación verificable con datos; las demás expresan juicios o recomendaciones."),
    ("Las tres preguntas fundamentales que toda sociedad debe responder son:",
     ["¿qué producir?, ¿cómo producir? y ¿para quién producir?",
      "¿cuánto cobrar?, ¿cuándo vender? y ¿dónde comprar?",
      "¿quién manda?, ¿cuánto gana? y ¿qué se impone?",
      "¿cuánto ahorrar?, ¿en qué invertir? y ¿cómo gastar?"], "A",
     "Las tres preguntas fundamentales: qué, cómo y para quién producir."),
    ("Los agentes económicos básicos son:",
     ["los impuestos, las multas y las tasas.",
      "las familias, las empresas y el Estado.",
      "los bancos, los mercados y las tiendas.",
      "los libros, las máquinas y las herramientas."], "B",
     "Familias, empresas y Estado; el resto no son agentes económicos."),
    ("El costo de oportunidad de una decisión es:",
     ["el dinero que se paga por el producto elegido.",
      "la mejor alternativa que se abandona al elegir.",
      "el impuesto que el Estado cobra a las empresas.",
      "el precio más bajo que se encuentra en el mercado."], "B",
     "Es la definición de costo de oportunidad estudiada en la separata."),
    ("¿Cuál de los siguientes es un ejemplo de bien?",
     ["Una consulta veterinaria.",
      "Una clase de refuerzo escolar.",
      "Una mochila escolar.",
      "Un viaje en bus."], "C",
     "La mochila es un objeto material; las demás son servicios."),
]

VF_A = [
    ("La escasez obliga a las personas, a las empresas y al Estado a elegir.", "V",
     "La escasez afecta a los tres agentes y los obliga a elegir."),
    ("Un servicio se puede guardar en un almacén para venderlo más tarde.", "F",
     "Los servicios son intangibles y no se almacenan; los bienes sí, en general."),
    ("La economía normativa describe hechos verificables con datos oficiales.", "F",
     "La normativa opina sobre lo que debería ser; la descripción con datos es propia de la positiva."),
    ("Si compras un cuaderno con el dinero que pensabas usar en un lápiz, estás renunciando al lápiz.", "V",
     "Al usar el dinero en el cuaderno se renuncia al uso alternativo del lápiz."),
    ("La microeconomía estudia el conjunto de la economía de un país, como el PBI.", "F",
     "El conjunto nacional (PBI, inflación) lo estudia la macroeconomía."),
    ("Adam Smith publicó en 1776 la obra que da inicio a la economía moderna.", "V",
     "Su obra de 1776 funda la economía como ciencia independiente."),
]

CP_A = [
    ("Completa: las tres preguntas fundamentales de toda sociedad son [L] producir, [L] producir y [L] producir.",
     "qué; cómo; para quién", "Las tres preguntas fundamentales, en ese orden."),
    ("Completa: la [L] es la condición en la que los recursos son insuficientes frente a las necesidades.",
     "escasez", "Definición estudiada en la separata."),
    ("Completa: la economía [L] describe la realidad con datos verificables y la economía [L] expresa juicios sobre lo que debería ser.",
     "positiva; normativa", "La positiva describe; la normativa recomienda."),
    ("Completa: el valor de la mejor alternativa que se abandona al elegir se llama [L].",
     "costo de oportunidad", "Valor de la mejor alternativa abandonada al decidir."),
]

OM_B = [
    ("La frase «nada es gratis en esta vida» expresa la idea de que:",
     ["todos los productos tienen el mismo precio.",
      "obtener algo implica renunciar a otra cosa.",
      "el dinero se gana sin esfuerzo.",
      "el Estado regala bienes a las familias."], "B",
     "Expresa el principio de las disyuntivas: toda elección implica renunciar."),
    ("Se dice que la economía es una ciencia social porque:",
     ["usa fórmulas matemáticas muy complejas.",
      "estudia el comportamiento humano y sus relaciones en la sociedad.",
      "se estudia solo dentro de un laboratorio.",
      "sus leyes son exactas como las de la física."], "C",
     "Su objeto de estudio es el comportamiento humano en la sociedad."),
    ("¿Cuál de las siguientes es un ejemplo de bien?",
     ["Una consulta médica.",
      "Un corte de pelo.",
      "Una mochila escolar.",
      "Un viaje en bus."], "C",
     "La mochila es tangible; las demás son servicios."),
    ("El costo de oportunidad de una decisión es:",
     ["el dinero gastado en la compra.",
      "la mejor alternativa que se abandona al elegir.",
      "el tiempo que tarda la decisión.",
      "un impuesto que cobra el Estado."], "B",
     "Es el valor de la mejor alternativa abandonada."),
    ("¿Cuál de las siguientes situaciones se estudia en la microeconomía?",
     ["El precio del pescado en un mercado local.",
      "El crecimiento del PBI del Perú.",
      "La inflación del país.",
      "El tipo de cambio del dólar."], "A",
     "El precio de un producto en un mercado específico es un análisis microeconómico."),
    ("¿Cuál de los siguientes es un enunciado de economía normativa?",
     ["«El azúcar subió 5 % este mes.»",
      "«El PBI creció 3 % en el último año.»",
      "«Se abrieron dos bodegas en mi distrito.»",
      "«El Estado debería subsidiar el gas para las familias.»"], "D",
     "Usa el verbo «debería» y expresa un juicio de valor."),
    ("La obra que se considera el punto de partida de la economía moderna es:",
     ["La Odisea, de Homero.",
      "El Príncipe, de Maquiavelo.",
      "La riqueza de las naciones, de Adam Smith.",
      "El Contrato Social, de Rousseau."], "C",
     "Publicada en 1776, funda la economía como ciencia independiente."),
    ("Si un analista estudia cómo cambia la compra de limones de las familias cuando sube su precio, realiza un análisis:",
     ["macroeconómico.",
      "normativo.",
      "de política fiscal.",
      "microeconómico."], "D",
     "Analiza un mercado específico y las decisiones de las familias: microeconomía."),
    ("La escasez es:",
     ["una condición que afecta a toda sociedad.",
      "el mismo concepto que la pobreza.",
      "un problema solo de los países pobres.",
      "la falta de monedas en el mundo."], "A",
     "La escasez es universal; no debe confundirse con la pobreza."),
    ("El agente económico que establece las reglas, cobra impuestos y brinda servicios públicos es:",
     ["las familias.",
      "el Estado.",
      "las empresas.",
      "los mercados."], "B",
     "El Estado norma, recauda y provee servicios públicos."),
]

VF_B = [
    ("Si los recursos fueran ilimitados frente a las necesidades, ya no sería necesario elegir.", "V",
     "Sin escasez no habría disyuntivas ni costo de oportunidad."),
    ("Las preguntas básicas sobre la producción se plantean en toda sociedad, rica o pobre.", "V",
     "La escasez es universal, así que las tres preguntas se plantean siempre."),
    ("La macroeconomía estudia el precio de un producto específico en un mercado.", "F",
     "Eso lo estudia la microeconomía; la macroeconomía estudia agregados del país."),
    ("Entre los agentes económicos figuran únicamente las empresas.", "F",
     "Los agentes son las familias, las empresas y el Estado."),
    ("La escasez obliga a elegir entre alternativas.", "V",
     "Es la consecuencia central de la escasez estudiada en el tema."),
    ("El servicio de una clase puede guardarse para consumirse la próxima semana.", "F",
     "El servicio se consume mientras se presta; no se almacena."),
]

CP_B = [
    ("Completa: la rama que analiza unidades como la familia o la empresa es la [L], y la que estudia el conjunto nacional es la [L].",
     "microeconomía; macroeconomía", "Micro = unidades individuales; macro = agregados del país."),
    ("Completa: una libreta y una pelota son ejemplos de [L], mientras que una consulta médica o una clase son ejemplos de [L].",
     "bienes; servicios", "El bien es tangible; el servicio, intangible."),
    ("Completa: al elegir, la mejor alternativa abandonada se llama [L].",
     "costo de oportunidad", "Definición estudiada en la separata."),
    ("Completa: la condición en que los recursos no alcanzan para todas las necesidades se llama [L].",
     "escasez", "Condición universal del tema."),
]

OM_C = [
    ("El problema económico central de toda sociedad es que:",
     ["los deseos son limitados y los recursos abundan.",
      "el dinero no existe en los países pobres.",
      "las empresas no pueden producir nada.",
      "los recursos son limitados frente a necesidades que se multiplican."], "D",
     "Es la definición del problema económico: recursos limitados, necesidades ilimitadas."),
    ("Que una fábrica produzca más cuadernos y menos bolsas con la misma máquina ilustra la pregunta:",
     ["¿qué producir?",
      "¿para quién producir?",
      "¿cómo distribuir el ingreso?",
      "¿cuánto cobrar por cada producto?"], "A",
     "Decidir qué bienes producir con recursos limitados responde a «qué producir»."),
    ("¿Cuál de las siguientes es un ejemplo de servicio?",
     ["Una pelota nueva.",
      "Un cuaderno de matemáticas.",
      "Una mochila escolar.",
      "Una consulta en una posta médica."], "D",
     "La consulta es una actividad intangible que se consume mientras se presta."),
    ("El análisis del ingreso y del gasto de una familia pertenece a:",
     ["la macroeconomía.",
      "la microeconomía.",
      "la economía normativa.",
      "la historia económica."], "B",
     "La familia es una unidad individual: microeconomía."),
    ("¿Cuál de los siguientes es un enunciado de economía positiva?",
     ["«El gobierno debería construir más escuelas.»",
      "«Sería mejor que el gas costara menos.»",
      "«El precio del pollo subió en el último mes.»",
      "«Las familias deberían ahorrar más.»"], "C",
     "Afirmación verificable con datos; las demás son recomendaciones."),
    ("La pregunta «¿para quién producir?» se refiere a:",
     ["cómo se reparte entre las personas lo producido.",
      "qué técnicas se usan en la fábrica.",
      "cuánto se produce al año.",
      "qué productos son más baratos."], "A",
     "Se refiere a la distribución de lo producido entre los miembros de la sociedad."),
    ("Decir que la economía es una ciencia «social» significa que:",
     ["solo estudia a las personas ricas.",
      "se estudia únicamente en la universidad.",
      "sus resultados no sirven para la vida diaria.",
      "estudia las relaciones de las personas al producir, intercambiar y consumir."], "D",
     "Su objeto de estudio es el comportamiento humano en sociedad."),
    ("El agente económico que organiza la producción de bienes y servicios buscando generar valor es:",
     ["el Estado.",
      "la empresa.",
      "la familia.",
      "el banco central."], "B",
     "La empresa organiza la producción; el Estado norma y provee servicios."),
    ("El costo real de una elección está dado por:",
     ["el precio que aparece en la etiqueta.",
      "el impuesto del producto.",
      "la mejor alternativa abandonada al elegir.",
      "el dinero que sobra al final del mes."], "C",
     "El costo de oportunidad es la mejor alternativa abandonada, no solo el dinero."),
    ("¿Qué rama de la economía estudia la inflación y el desempleo de un país?",
     ["La macroeconomía.",
      "La microeconomía.",
      "La administración.",
      "La historia económica."], "A",
     "Son variables agregadas del conjunto nacional: macroeconomía."),
]

VF_C = [
    ("Las necesidades humanas son limitadas y los recursos abundan en todo el mundo.", "F",
     "Al revés: las necesidades se multiplican y los recursos son limitados."),
    ("Toda elección implica aceptar un costo de oportunidad, aunque no se pague en dinero.", "V",
     "El costo de oportunidad puede ser tiempo, descanso u otras alternativas."),
    ("Adam Smith publicó su obra económica fundamental en el año 1776.", "V",
     "La riqueza de las naciones se publicó en 1776."),
    ("La palabra economía se refiere únicamente al manejo del dinero de una persona.", "F",
     "Estudia las decisiones de personas, empresas y Estado frente a la escasez."),
    ("Los bienes son tangibles y los servicios, intangibles.", "V",
     "Es la diferencia central entre bien y servicio."),
    ("La economía positiva opina sobre lo que debería hacer el gobierno.", "F",
     "Eso es la economía normativa; la positiva describe hechos verificables."),
]

CP_C = [
    ("Completa: la economía [L] describe y explica la realidad con datos, mientras que la economía [L] recomienda lo que debería hacerse.",
     "positiva; normativa", "La positiva describe; la normativa opina."),
    ("Completa: los tres agentes económicos básicos son [L], [L] y [L].",
     "familias; empresas; Estado", "Los tres agentes económicos."),
    ("Completa: la rama que estudia el precio de las limas en un mercado es la [L].",
     "microeconomía", "Analiza mercados específicos."),
    ("Completa: oikos y nomos significan, respectivamente, [L] y [L].",
     "casa; norma o regla", "Etimología griega de la palabra economía."),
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
    ensamblar_tema(1, NOMBRE, CARPETA, separata, cuestionario, practicas())
