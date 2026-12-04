#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 02 de 1.º de secundaria — versión REDUCIDA (acuerdo del propietario,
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
NOMBRE = "Necesidades humanas y deseos"
CARPETA = "02_NECESIDADES_HUMANAS_Y_DESEOS"

_sep_vieja = open(os.path.join(BASE, CARPETA, "separata.html"), encoding="utf-8").read()
FIG1 = re.search(r"<figure.*?</figure>", _sep_vieja, re.S).group(0)

# ------------------------------------------------------------------
# SEPARATA REDUCIDA
# ------------------------------------------------------------------
INTRO = [
    "En el Tema 01 aprendiste que la economía estudia cómo se administran recursos limitados para satisfacer necesidades ilimitadas. Pero, ¿qué es exactamente una necesidad y en qué se diferencia de un deseo? Antes de producir, vender o gastar, las personas sienten carencias y deseos, y a partir de ellos organizan su vida.",
    "Este tema define la necesidad y el deseo, clasifica las necesidades según su origen, su importancia y quién las satisface, y presenta la jerarquía de Maslow junto con el papel de la publicidad. Distinguir necesidades de deseos es la base para administrar un presupuesto, decidir bien la asignación semanal y leer críticamente los anuncios.",
]

PROPOSITO = [
    "Definir qué es una necesidad humana y qué es un deseo, y explicar la relación entre ambos conceptos.",
    "Describir las características de las necesidades: son ilimitadas, se renuevan tras la saciedad y varían según la persona, la cultura y la época.",
    "Clasificar las necesidades según su origen (naturales y sociales), su importancia (primarias, secundarias y terciarias) y quién las satisface (individuales y colectivas).",
    "Explicar la jerarquía de Maslow, priorizar necesidades frente a recursos limitados y distinguir los deseos que induce la publicidad.",
]

DESARROLLO = [
    ("3.1 Las necesidades y los deseos: definición y características",
     ["Una necesidad es la sensación de carencia de algo, unida al impulso de satisfacerla; es el punto de partida de toda actividad económica, pues motiva la producción, el intercambio y el consumo. Las necesidades son ilimitadas en número, se renuevan constantemente, varían según la persona, la cultura y la época, y pueden jerarquizarse.",
      "La saciedad es la satisfacción temporal de una necesidad: después de almorzar, el hambre vuelve al día siguiente, y por eso la producción y la venta nunca terminan. El deseo es la forma concreta, personal y cultural en que una persona quiere satisfacer una necesidad; la regla práctica para distinguirlos es preguntarse si existe una forma más simple y barata de resolver la carencia."]),
    ("3.2 Clasificación de las necesidades",
     ["Según su origen, las necesidades son naturales o fisiológicas, que brotan del organismo (alimentarse, beber, dormir, abrigarse), y sociales o culturales, que nacen de la vida en comunidad (educarse, convivir, ser reconocido) y cambian con la época. Según su importancia, son primarias, que sostienen la vida, como los alimentos y la salud; secundarias, que elevan el bienestar, como la educación y el transporte; y terciarias, ligadas al estatus y al lujo.",
      "Según el número de personas que las comparten, son individuales, que se satisfacen por separado (el almuerzo de un trabajador), o colectivas, que se disfrutan a la vez para un grupo (el agua potable, el alumbrado público). Las colectivas no se pueden dividir y corresponden en gran parte al Estado, que las financia con los impuestos."]),
    ("3.3 La jerarquía de Maslow, la priorización y la publicidad",
     ["El psicólogo Abraham Maslow propuso en 1943 que las necesidades se organizan en cinco niveles ascendentes: fisiológicas, seguridad, pertenencia y afecto, reconocimiento y autorrealización; cada nivel se apoya en el anterior. El modelo es una herramienta para comprender la motivación, no una ley exacta, y explica por qué los programas sociales atienden primero las carencias de la base.",
      "Frente a recursos limitados, las familias y el Estado practican la priorización: atienden primero las necesidades primarias urgentes, después las secundarias y, solo si sobra algo, los deseos. La publicidad multiplica deseos presentándolos como necesidades; el consumo consciente pregunta antes de comprar si se atiende una necesidad o un deseo y si existe un satisfactor más simple."]),
]

CUADRO1 = ("Cuadro comparativo 1. Necesidad y deseo",
           ["Criterio", "Necesidad", "Deseo"], [20, 40, 40],
           [("Definición", "Carencia de algo esencial, unida al impulso de satisfacerla.", "Forma concreta y personal en que se quiere satisfacer una necesidad."),
            ("Carácter", "Universal en su base: toda persona necesita alimentarse o abrigarse.", "Particular y cultural: varía según el gusto, la moda y la familia."),
            ("Ejemplos", "Alimentarse, beber agua, estudiar.", "Comer pollo a la brasa en el cumpleaños; estrenar el celular de última generación.")])

CUADRO2 = ("Cuadro comparativo 2. Necesidades naturales y sociales",
           ["Criterio", "Necesidades naturales", "Necesidades sociales"], [20, 40, 40],
           [("¿De dónde nacen?", "De la propia condición humana: hambre, sed, sueño, abrigo.", "De la vida en sociedad: educación, pertenencia, reconocimiento."),
            ("¿Cómo se conocen?", "Se sienten desde que se nace, sin que nadie enseñe.", "Se aprenden viviendo con otras personas y cambian con la época."),
            ("Ejemplo piurano", "Protegerse del calor del verano con sombra y agua.", "Participar en el equipo de fulbito del colegio o en las ferias patronales.")])

PERU_PIURA = [
    "En el Perú, la jerarquía de las necesidades se observa en el gasto de las familias: primero la canasta de alimentos, luego la vivienda y la salud, después la educación y, al final, el recreo. El Estado organiza su acción por niveles: los programas sociales Qali Warma (alimentación escolar) y Pensión 65 (pensión de los adultos mayores) atienden los niveles inferiores de la pirámide en los hogares con menos recursos, mientras que la educación pública y los hospitales atienden niveles superiores.",
    "En Piura, el calor del verano enseña la diferencia entre necesidad y deseo: la sombra, el agua y la ventilación se atienden primero. La bodega de la esquina y el mercado cubren las necesidades básicas; el colegio y las academias, las de conocimiento; el fulbito de la tarde y las fiestas del barrio, las de pertenencia y recreo. Frente a la publicidad que llega por radio y redes sociales, el consumo consciente pregunta si se trata de una necesidad real o de un deseo creado.",
]

EJERCICIOS = [
    ejercicio_res(1, "¿Necesidad o deseo?",
                  "Clasifica cada situación como necesidad o deseo: (a) beber agua después de jugar fulbito bajo el sol de Piura; (b) estrenar las zapatillas de moda aunque las actuales están en buen estado; (c) comprar las medicinas que la abuela deja de tomar.",
                  ["Recordar la regla: es necesidad si existe una carencia de fondo esencial para el bienestar o la vida; es deseo si es solo una forma concreta o más costosa de satisfacer algo.",
                   "Evaluar (a) y (c): la carencia amenaza la salud de inmediato, por lo que el agua y las medicinas son necesidades primarias.",
                   "Evaluar (b): la carencia de fondo (protegerse y vestirse) ya está cubierta con el par actual; las zapatillas de moda son una forma más costosa, inducida por la moda."],
                  "(a) y (c) son necesidades; (b) es un deseo."),
    ejercicio_res(2, "Priorizar una asignación semanal",
                  "Un estudiante de Piura recibe S/15 de asignación semanal (datos hipotéticos). Pendientes: copias del cuaderno de matemática (S/8), un helado con amigos (S/6) y el ahorro para un audífono (S/15 en total). ¿Qué conviene pagar primero y cuál sería su costo de oportunidad si elige el helado antes que las copias?",
                  ["Identificar el recurso y la escasez: los S/15 son insuficientes para todo (S/8 + S/6 + S/15 = S/29), así que la escasez obliga a elegir (Tema 01).",
                   "Aplicar la escala de urgencia: las copias sostienen el estudio esta semana; el helado es recreación y el audífono es un deseo a mediano plazo.",
                   "Aplicar el concepto de costo de oportunidad: si elige el helado, abandona temporalmente la mejor alternativa, que son las copias mientras el estudio esté pendiente."],
                  "Conviene pagar las copias (S/8) y guardar el resto; si compra solo el helado, su costo de oportunidad son las copias del cuaderno de matemática."),
]

SINTESIS = [
    "Una necesidad es una sensación de carencia unida al impulso de satisfacerla; es el punto de partida de toda la actividad económica, pues motiva la producción, el trabajo y el intercambio.",
    "Las necesidades son ilimitadas en número, se renuevan tras la saciedad y varían según la persona, la cultura y la época; el deseo es la forma concreta, personal y cultural de satisfacerlas.",
    "Según su origen son naturales o sociales; según su importancia, primarias, secundarias y terciarias; según quién las comparte, individuales o colectivas, y las colectivas corresponden en gran parte al Estado.",
    "La pirámide de Maslow (1943) ordena la motivación en cinco niveles: fisiológicas, seguridad, pertenencia, reconocimiento y autorrealización.",
    "Con recursos limitados, la priorización atiende primero lo esencial; el consumo consciente distingue las necesidades reales de los deseos que induce la publicidad.",
]

GLOSARIO = [
    ("Necesidad", "Sensación de carencia de algo, unida al impulso de satisfacerla; motiva toda la actividad económica."),
    ("Deseo", "Forma concreta, personal y cultural en que una persona quiere satisfacer una necesidad."),
    ("Saciedad", "Satisfacción temporal de una necesidad; la carencia reaparece después de un tiempo."),
    ("Necesidades naturales", "Nacen de la naturaleza del ser humano: alimentarse, beber, dormir, abrigarse."),
    ("Necesidades sociales", "Nacen de la vida en comunidad: educarse, trabajar, convivir, ser reconocido."),
    ("Necesidades primarias", "Su satisfacción sostiene la vida y la salud: alimentos, agua, vivienda básica, medicinas."),
    ("Necesidades secundarias", "Mejoran el bienestar y el desarrollo en sociedad: educación, transporte, recreación."),
    ("Necesidades colectivas", "Se satisfacen al mismo tiempo para un grupo: agua potable, alumbrado, seguridad."),
    ("Jerarquía de Maslow", "Modelo de 1943 que ordena las necesidades en cinco niveles ascendentes."),
    ("Satisfactor", "Todo bien, servicio o actividad capaz de atender una necesidad."),
]

BIBLIO = [
    "Mankiw, N. G. (2020). Principios de economía (8.ª ed.). Cengage Learning.",
    "Maslow, A. H. (1943). A theory of human motivation. Psychological Review, 50(4), 370–396.",
    "Ministerio de Desarrollo e Inclusión Social del Perú. Programa Nacional de Alimentación Escolar Qali Warma. Recuperado de www.gob.pe/qaliwarma",
]

# ------------------------------------------------------------------
# CUESTIONARIO (22 preguntas: A 10 marcar, B 6 V o F, C 6 completar)
# ------------------------------------------------------------------
CUE_A = [
    ("Una necesidad humana es:",
     "cualquier objeto que se compra en el mercado.",
     "la sensación de carencia de algo, unida al impulso de satisfacerla.",
     "el dinero que se guarda para el futuro.",
     "la lista de precios de una bodega del barrio.", "B"),
    ("Un deseo se diferencia de una necesidad porque:",
     "es esencial para la supervivencia de la persona.",
     "es idéntico en todas las culturas y épocas.",
     "no puede cambiarse por ningún otro objeto.",
     "es la forma concreta y personal de satisfacer una necesidad.", "D"),
    ("¿Cuál de las siguientes es una necesidad natural o fisiológica?",
     "Dormir las horas suficientes cada noche.",
     "Asistir a una feria patronal del distrito.",
     "Tener la última consola de videojuegos.",
     "Ser reconocido por un proyecto escolar.", "A"),
    ("Son necesidades primarias las que:",
     "solo sirven para presumir frente a los demás.",
     "aparecen cuando la persona ya es adulta.",
     "sostienen la vida, como alimentarse y cuidar la salud.",
     "se satisfacen únicamente con productos importados.", "C"),
    ("La saciedad es:",
     "la carencia que se intensifica con el tiempo.",
     "la satisfacción temporal de una necesidad, que luego reaparece.",
     "la imposibilidad de satisfacer cualquier deseo.",
     "el impulso que empuja a la persona a comprar.", "B"),
    ("¿Cuál de las siguientes es una necesidad colectiva?",
     "El alumbrado público de la avenida principal.",
     "El almuerzo de un trabajador en su hora de descanso.",
     "El descanso de un estudiante después del colegio.",
     "Los cuadernos personales de un alumno.", "A"),
    ("En la pirámide de Maslow, el nivel más alto corresponde a:",
     "las necesidades de seguridad y protección.",
     "las necesidades fisiológicas básicas.",
     "las necesidades de pertenencia y afecto.",
     "la autorrealización, es decir, lograr las metas personales.", "D"),
    ("La publicidad influye en las decisiones de consumo porque:",
     "prohíbe a las personas comprar lo que necesitan.",
     "fija los impuestos de los productos importados.",
     "multiplica deseos presentándolos como si fueran necesidades.",
     "administra el presupuesto de las familias peruanas.", "C"),
    ("¿Cuál de las siguientes corresponde a una necesidad terciaria?",
     "El agua potable diaria de la familia.",
     "Las joyas exclusivas de una colección de lujo.",
     "Las clases de refuerzo escolar.",
     "Las medicinas de una persona enferma.", "B"),
    ("Priorizar necesidades significa:",
     "ordenarlas por urgencia e importancia para atenderlas con recursos limitados.",
     "abandonar definitivamente la educación y la recreación.",
     "gastar primero en los productos de moda.",
     "pedir préstamos para satisfacer todos los deseos a la vez.", "A"),
]

FILAS_B = [
    ("Las necesidades son ilimitadas en número y se renuevan constantemente.", "V"),
    ("El deseo es universal e idéntico en todas las culturas del mundo.", "F"),
    ("Comer y dormir son necesidades sociales o culturales.", "F"),
    ("Las necesidades colectivas se satisfacen al mismo tiempo para un grupo de personas.", "V"),
    ("En la pirámide de Maslow, las necesidades de seguridad se encuentran en la cima.", "F"),
    ("Si los recursos no alcanzan, las necesidades primarias deben atenderse antes que las terciarias.", "V"),
]

JUST_B = {
    1: ("V", "Es la primera característica de las necesidades: se satisfacen unas y aparecen otras nuevas."),
    2: ("F", "El deseo es particular y cultural: cambia entre personas y sociedades."),
    3: ("F", "Comer y dormir nacen del organismo: son necesidades naturales o fisiológicas."),
    4: ("V", "Es la definición de necesidad colectiva: no se puede dividir y se disfruta a la vez."),
    5: ("F", "La seguridad es el nivel 2, cerca de la base; en la cima está la autorrealización."),
    6: ("V", "Es la regla de priorización: primero lo que sostiene la vida y la salud."),
}

ITEMS_C = [
    "Una necesidad es la [L] de algo, unida al impulso de satisfacerla.",
    "El [L] es la forma concreta, personal y cultural de satisfacer una necesidad.",
    "Las necesidades [L] nacen del organismo humano; las [L], de la vida en comunidad.",
    "Según su importancia, las necesidades cuya satisfacción sostiene la vida se llaman [L].",
    "En la pirámide de Maslow, pertenecer a un grupo y contar con amigos corresponde al nivel de [L].",
    "Todo bien, servicio o actividad capaz de atender una necesidad se llama [L].",
]

JUST_C = {
    1: ("sensación de carencia", "Se acepta «carencia» o «falta»: es el primer elemento de la definición."),
    2: ("deseo", "Es la forma concreta, personal y cultural de satisfacer una necesidad."),
    3: ("naturales (fisiológicas); sociales (culturales)", "En ese orden, conforme a la clasificación por origen."),
    4: ("primarias", "Sostienen la vida y la salud; ocupan el primer lugar de la escala."),
    5: ("necesidades sociales (de pertenencia y afecto)", "Es el nivel 3 de la pirámide de Maslow."),
    6: ("satisfactor", "Todo bien, servicio o actividad capaz de atender una necesidad."),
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
    ("Una necesidad humana es:",
     ["el ahorro que una familia guarda cada mes.",
      "el catálogo de productos de una tienda comercial.",
      "la sensación de carencia de algo, unida al impulso de satisfacerla.",
      "el registro de los gastos personales del mes."], "C",
     "Definición de necesidad de la separata; las demás opciones no son carencias sentidas."),
    ("El deseo es:",
     ["la forma concreta y personal en que alguien quiere satisfacer una necesidad.",
      "la carencia esencial que amenaza la supervivencia.",
      "la satisfacción permanente de todas las carencias.",
      "la urgencia que impone el Estado en su presupuesto."], "A",
     "El deseo es la forma concreta, personal y cultural de satisfacer una necesidad."),
    ("¿Cuál de las siguientes es una necesidad natural o fisiológica?",
     ["Asistir a un concierto de música criolla.",
      "Dormir las horas necesarias cada noche.",
      "Coleccionar monedas antiguas.",
      "Integrarse al club de danzas del colegio."], "B",
     "Dormir nace del organismo: necesidad natural. A y D son sociales; C es un deseo."),
    ("Las necesidades primarias son aquellas que:",
     ["elevan el estatus social de la persona.",
      "solo se satisfacen con productos importados.",
      "aparecen únicamente durante las vacaciones.",
      "sostienen la vida, como alimentarse y cuidar la salud."], "D",
     "Las primarias sostienen la vida y la salud; el estatus corresponde a las terciarias."),
    ("La saciedad consiste en:",
     ["el crecimiento indefinido de una carencia.",
      "la prohibición de satisfacer un deseo.",
      "la satisfacción temporal de una necesidad, que luego reaparece.",
      "la compra impulsiva motivada por la moda."], "C",
     "La saciedad es la satisfacción temporal; la carencia reaparece después de un tiempo."),
    ("¿Cuál de las siguientes es una necesidad colectiva?",
     ["El agua potable de la red pública del distrito.",
      "El almuerzo personal de un trabajador.",
      "Los cuadernos de un estudiante.",
      "El descanso de una persona después de su jornada."], "A",
     "La red de agua potable se disfruta a la vez por todo el distrito: no se puede dividir."),
    ("En la pirámide de Maslow, la cima corresponde a:",
     ["las necesidades de seguridad del hogar.",
      "las necesidades fisiológicas diarias.",
      "las necesidades de pertenencia al grupo.",
      "la autorrealización: desarrollar las propias capacidades."], "D",
     "La cima de Maslow es la autorrealización; los demás son niveles inferiores."),
    ("La publicidad multiplica los deseos porque:",
     ["administra los presupuestos de las familias.",
      "asocia los productos con emociones deseables y los presenta como soluciones de carencias.",
      "regula los precios de los mercados locales.",
      "garantiza la calidad de todos los bienes vendidos."], "B",
     "La publicidad conecta productos con emociones y presenta deseos como necesidades."),
    ("¿Cuál de las siguientes corresponde a una necesidad terciaria?",
     ["El agua potable diaria de la familia.",
      "Las joyas exclusivas de una colección de lujo.",
      "Las clases de refuerzo escolar.",
      "Las medicinas de una persona enferma."], "B",
     "Las joyas de colección responden al estatus y al lujo: necesidad terciaria."),
    ("Un satisfactor es:",
     ["el impuesto que financia las obras del distrito.",
      "la carencia que motiva la producción de bienes.",
      "la publicidad que anuncia un producto nuevo.",
      "todo bien, servicio o actividad capaz de atender una necesidad."], "D",
     "Esa es la definición de satisfactor estudiada en la separata."),
]

VF_A = [
    ("El deseo es idéntico para todas las personas de una misma cultura.", "F",
     "El deseo es particular: cambia entre personas, familias y grupos sociales."),
    ("Las necesidades colectivas, como el alumbrado público, se satisfacen a la vez para todas las personas del grupo.", "V",
     "Esa es la esencia de la necesidad colectiva: no se divide y se disfruta a la vez."),
    ("Todo satisfactor debe comprarse con dinero.", "F",
     "Hay satisfactores sin costo monetario: descansar, jugar o convivir en familia."),
    ("Cuando los recursos no alcanzan, las necesidades primarias se atienden antes que los deseos.", "V",
     "Es la regla de priorización: primero lo que sostiene la vida y la salud."),
    ("Comer y dormir son necesidades naturales o fisiológicas.", "V",
     "Nacen del organismo humano y se sienten en todas las épocas y lugares."),
    ("La publicidad se limita a informar y nunca busca crear deseos nuevos.", "F",
     "La publicidad asocia productos con emociones y multiplica deseos presentándolos como necesidades."),
]

CP_A = [
    ("Completa: beber agua es una necesidad [L], mientras que estrenar la consola «última» expresa un [L].",
     "primaria (o fisiológica); deseo", "Beber agua sostiene la vida: primaria. La consola «última» es una forma más costosa de divertirse: deseo."),
    ("Completa: la [L] es la satisfacción temporal de una necesidad; y en la pirámide de Maslow, lograr la meta soñada corresponde a la [L].",
     "saciedad; autorrealización", "En ese orden: la satisfacción temporal y el nivel 5 de la pirámide."),
    ("Completa: las necesidades [L] nacen del organismo humano y las [L], de la vida en comunidad.",
     "naturales; sociales", "Clasificación por origen estudiada en la separata."),
    ("Completa: el [L] es todo bien, servicio o actividad capaz de atender una necesidad.",
     "satisfactor", "Definición de satisfactor estudiada en la separata."),
]

OM_B = [
    ("Alimentarse y beber agua son necesidades:",
     ["terciarias, porque dependen del lujo.",
      "primarias, porque sostienen la vida y la salud.",
      "secundarias, porque elevan el bienestar.",
      "colectivas, porque las comparte la comunidad."], "B",
     "Alimentarse y beber agua sostienen la vida: necesidades primarias y fisiológicas."),
    ("El deseo se distingue de la necesidad porque:",
     ["es idéntico en todas las culturas y épocas.",
      "nace directamente del organismo humano.",
      "es la forma concreta y personal de satisfacer una necesidad.",
      "siempre amenaza la supervivencia de la persona."], "C",
     "El deseo es la forma concreta, personal y cultural; la necesidad es la carencia de fondo."),
    ("¿Cuál de las siguientes es una necesidad secundaria?",
     ["Las clases de refuerzo escolar.",
      "Las joyas exclusivas de una colección de lujo.",
      "El agua potable diaria de la familia.",
      "Las medicinas de una persona enferma."], "A",
     "La educación eleva el bienestar y permite el desarrollo: secundaria. B es terciaria; C y D son primarias."),
    ("La saciedad es:",
     ["la carencia que se intensifica con el tiempo.",
      "la imposibilidad de satisfacer cualquier deseo.",
      "el impulso que empuja a la persona a comprar.",
      "la satisfacción temporal de una necesidad, que luego reaparece."], "D",
     "La saciedad es temporal: el hambre o el cansancio reaparecen después de un tiempo."),
    ("¿Cuál de las siguientes es una necesidad colectiva?",
     ["El almuerzo personal de un trabajador.",
      "Los cuadernos de un estudiante.",
      "El descanso de una persona después del colegio.",
      "La pista asfaltada del distrito."], "D",
     "La pista del distrito se disfruta a la vez por todo el grupo: necesidad colectiva."),
    ("En la pirámide de Maslow, integrarse al grupo de amigos del aula corresponde al nivel:",
     ["de pertenencia y afecto.",
      "de seguridad y protección.",
      "de reconocimiento y estima.",
      "de autorrealización."], "A",
     "La amistad y la pertenencia al grupo forman el nivel 3 de la pirámide."),
    ("La priorización de las necesidades consiste en:",
     ["abandonar definitivamente la educación y la recreación.",
      "ordenarlas por urgencia e importancia para atenderlas con recursos limitados.",
      "gastar primero en los productos de moda.",
      "satisfacer todos los deseos antes de las necesidades."], "B",
     "Priorizar es ordenar por urgencia e importancia frente a recursos limitados."),
    ("El consumo consciente implica:",
     ["comprar todo lo que la publicidad recomienda.",
      "prohibir los gustos y la recreación en el hogar.",
      "preguntarse si se atiende una necesidad o solo un deseo antes de gastar.",
      "gastar primero en los productos de lujo."], "C",
     "El consumo consciente compara necesidad, alternativas y costo de oportunidad antes de comprar."),
    ("Un satisfactor es:",
     ["todo bien, servicio o actividad capaz de atender una necesidad.",
      "el impuesto que financia las obras del distrito.",
      "la carencia que motiva la producción de bienes.",
      "el dinero que se guarda para el futuro."], "A",
     "Definición de satisfactor estudiada en la separata."),
    ("Las necesidades naturales o fisiológicas se caracterizan porque:",
     ["cambian al ritmo de las modas del mercado.",
      "se aprenden viviendo en comunidad.",
      "nacen del organismo y se sienten en todas las épocas.",
      "solo las atiende el Estado con programas sociales."], "C",
     "Las naturales brotan del organismo: hambre, sed, sueño; no dependen de la cultura."),
]

VF_B = [
    ("Las necesidades naturales cambian de un país a otro al ritmo de las modas.", "F",
     "Las naturales nacen del organismo y se sienten en todas las épocas; lo que cambia con la moda son los deseos."),
    ("Una misma necesidad puede satisfacerse con deseos distintos según la persona.", "V",
     "La necesidad de hidratarse se atiende con agua simple, con chicha de jora o con una gaseosa, según el gusto."),
    ("Las necesidades terciarias son las primeras que se atienden en un presupuesto familiar.", "F",
     "Primero se atienden las primarias, que sostienen la vida; las terciarias pasan al final."),
    ("El Estado participa en la satisfacción de necesidades colectivas como la seguridad y el alumbrado público.", "V",
     "Las colectivas no se pueden dividir y el Estado las financia con los impuestos."),
    ("La saciedad es definitiva: una necesidad satisfecha nunca reaparece.", "F",
     "La saciedad es temporal: el hambre vuelve al día siguiente y el cansancio reaparece."),
    ("El consumo consciente pregunta, antes de comprar, si se atiende una necesidad o un deseo.", "V",
     "Es la práctica estudiada en la separata: compara necesidad, alternativas y costo de oportunidad."),
]

CP_B = [
    ("Completa: el alumbrado público atiende una necesidad [L], mientras que un anillo de colección atiende una necesidad [L].",
     "colectiva; terciaria", "El alumbrado se disfruta a la vez por el grupo; el anillo de colección responde al estatus y al lujo."),
    ("Completa: contar con un techo firme y un empleo estable corresponde, según Maslow, al nivel de [L]; y la forma elegida para satisfacer una necesidad se llama [L].",
     "seguridad; deseo", "El techo y el empleo son nivel 2; la forma concreta y personal de satisfacer una necesidad es el deseo."),
    ("Completa: las necesidades [L] sostienen la vida y las [L] mejoran el bienestar, como la educación y el transporte.",
     "primarias; secundarias", "Clasificación por importancia estudiada en la separata."),
    ("Completa: la práctica de preguntarse antes de comprar si se atiende una necesidad o un deseo se llama [L].",
     "consumo consciente", "El consumo consciente compara necesidad, alternativas y costo de oportunidad."),
]

OM_C = [
    ("El punto de partida de toda la actividad económica es:",
     ["la publicidad que lanzan las empresas.",
      "el impuesto que cobra el Estado.",
      "la carencia sentida por las personas.",
      "el precio que fija el mercado."], "C",
     "Toda actividad económica comienza con una necesidad: una carencia que alguien siente y quiere resolver."),
    ("La sensación de carencia de algo, unida al impulso de satisfacerla, se denomina:",
     ["deseo.",
      "necesidad.",
      "satisfactor.",
      "saciedad."], "B",
     "Es la definición de necesidad estudiada en la separata."),
    ("¿Cuál de las siguientes es un ejemplo de necesidad social o cultural?",
     ["Educararse y convivir con el grupo del aula.",
      "Beber agua después del entrenamiento.",
      "Dormir las horas necesarias cada noche.",
      "Abrigarse durante el invierno."], "A",
     "Educar y convivir nacen de la vida en comunidad: necesidades sociales."),
    ("Las necesidades colectivas se caracterizan porque:",
     ["las satisface cada persona por separado.",
      "cambian al ritmo de la moda y la publicidad.",
      "se relacionan con el estatus y el lujo.",
      "se satisfacen al mismo tiempo para un grupo de personas."], "D",
     "La necesidad colectiva no se puede dividir: se disfruta a la vez, como el alumbrado público."),
    ("En la pirámide de Maslow, la protección frente a la delincuencia y los accidentes corresponde al nivel:",
     ["fisiológico.",
      "de seguridad.",
      "de reconocimiento.",
      "de autorrealización."], "B",
     "La protección y la estabilidad forman el nivel 2: seguridad."),
    ("Si una familia compra primero las medicinas necesarias y posterga el televisor, está aplicando:",
     ["la escala de urgencia y la priorización.",
      "la presión social de la moda.",
      "un deseo inducido por la publicidad.",
      "una necesidad terciaria."], "A",
     "Atiende primero lo que sostiene la salud y posterga el deseo: priorización."),
    ("El desayuno escolar del programa Qali Warma atiende principalmente:",
     ["las necesidades de reconocimiento de los estudiantes.",
      "los deseos de recreación de la comunidad educativa.",
      "las necesidades terciarias de las familias.",
      "las necesidades fisiológicas de la base de la pirámide."], "D",
     "La alimentación escolar cubre la base fisiológica de la pirámide de Maslow."),
    ("La función principal de la publicidad, desde el análisis económico, es:",
     ["administrar el presupuesto de las familias.",
      "regular los precios de los mercados.",
      "garantizar la calidad de los productos.",
      "multiplicar deseos presentándolos como si fueran necesidades."], "D",
     "La publicidad conecta productos con emociones y convierte deseos en compras."),
    ("Todo bien, servicio o actividad capaz de atender una necesidad se llama:",
     ["deseo.",
      "satisfactor.",
      "carencia.",
      "saciedad."], "B",
     "Es la definición de satisfactor estudiada en la separata."),
    ("La pirámide de Maslow ordena las necesidades en:",
     ["tres niveles según su importancia.",
      "dos grupos según su origen.",
      "cinco niveles ascendentes.",
      "cuatro niveles según la edad de la persona."], "C",
     "Los cinco niveles: fisiológicas, seguridad, pertenencia, reconocimiento y autorrealización."),
]

VF_C = [
    ("Las necesidades primarias se refieren al estatus y al lujo.", "F",
     "Las primarias sostienen la vida y la salud; el estatus y el lujo corresponden a las terciarias."),
    ("Un satisfactor puede ser un bien, un servicio o una actividad.", "V",
     "Todo medio capaz de atender una necesidad es un satisfactor, incluso descansar o jugar."),
    ("La presión social de la moda puede inducir deseos que aparentan ser necesidades.", "V",
     "Cuando varios compañeros estrenan un producto de moda, quien no lo tiene siente que le falta algo."),
    ("El punto de partida de toda la actividad económica es una carencia que alguien siente.", "V",
     "Sin necesidades no habría producción, ni comercio, ni trabajo."),
    ("El dinero que se guarda para el futuro es un ejemplo de necesidad.", "F",
     "Una necesidad es la sensación de carencia unida al impulso de satisfacerla; el ahorro es una decisión de administración del dinero."),
    ("La pirámide de Maslow coloca las necesidades fisiológicas en la cima.", "F",
     "Las fisiológicas están en la base (nivel 1); en la cima está la autorrealización."),
]

CP_C = [
    ("Completa: la [L] multiplica deseos presentándolos como necesidades, y el conjunto de bienes, servicios y actividades que atienden necesidades se llaman [L].",
     "publicidad; satisfactores", "La publicidad conecta productos con emociones; los satisfactores atienden necesidades."),
    ("Completa: las necesidades [L] nacen del organismo humano, y el ordenar el gasto según urgencia e importancia se llama [L].",
     "naturales; priorización", "Clasificación por origen y concepto de priorización de la separata."),
    ("Completa: en la pirámide de Maslow, el nivel de [L] responde al deseo de ser valorado y de recibir respeto por el propio esfuerzo.",
     "reconocimiento (estima)", "Es el nivel 4 de la pirámide; el ejemplo típico es la medalla por las buenas notas."),
    ("Completa: una [L] se siente y se satisface por separado, como el almuerzo de un trabajador, y una [L] se disfruta a la vez, como el alumbrado público.",
     "necesidad individual; necesidad colectiva", "Las individuales las atiende cada persona; las colectivas, en gran parte, el Estado."),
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
    ensamblar_tema(2, NOMBRE, CARPETA, separata, cuestionario, practicas())
