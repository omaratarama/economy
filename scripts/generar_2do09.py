#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 09 de 2.º de secundaria — Elasticidad de oferta y demanda: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "09"
NOMBRE = "Elasticidad de oferta y demanda"
CARPETA = "09_ELASTICIDAD_DE_OFERTA_Y_DEMANDA"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Dos demandas con sensibilidad distinta (datos de estudio).</strong> Izquierda: la demanda de un medicamento de uso diario es <em>inelástica</em>: un alza de 20 % (de S/10 a S/12) apenas reduce las cajas vendidas (de 200 a 190). Derecha: la demanda de un refresco de quiosco es <em>elástica</em>: el mismo alza porcentual desalenta a muchos compradores. Cuanto más plana es la curva, más elástica es la demanda. Esquema didáctico con cifras de estudio, no estadística oficial.</figcaption>
      <svg width="700" height="360" viewBox="0 0 700 360" role="img" aria-label="Demanda inelástica y demanda elástica">
        <defs>
          <marker id="m09a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="30" width="300" height="270" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="190" y="54" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">DEMANDA INELÁSTICA</text>
        <text x="190" y="70" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">medicamento de uso diario</text>
        <line x1="80" y1="290" x2="320" y2="290" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09a)"/>
        <line x1="80" y1="290" x2="80" y2="90" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09a)"/>
        <circle cx="110" cy="120" r="5" fill="#7a1e1e"/>
        <circle cx="290" cy="150" r="5" fill="#7a1e1e"/>
        <line x1="110" y1="120" x2="290" y2="150" stroke="#7a1e1e" stroke-width="2.2"/>
        <text x="112" y="108" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/10 → 200 cajas</text>
        <text x="292" y="166" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/12 → 190 cajas</text>
        <text x="190" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">precio +20 % · cantidad −5 %</text>
        <text x="190" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">curva empinada: poca reacción</text>
        <text x="190" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">es una necesidad: pocos sustitutos</text>
        <rect x="360" y="30" width="300" height="270" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="510" y="54" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">DEMANDA ELÁSTICA</text>
        <text x="510" y="70" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">refresco de una marca en el quiosco</text>
        <line x1="400" y1="290" x2="640" y2="290" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09a)"/>
        <line x1="400" y1="290" x2="400" y2="90" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09a)"/>
        <circle cx="430" cy="110" r="5" fill="#3c6e3c"/>
        <circle cx="610" cy="240" r="5" fill="#3c6e3c"/>
        <line x1="430" y1="110" x2="610" y2="240" stroke="#3c6e3c" stroke-width="2.2"/>
        <text x="432" y="98" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/2.50 → 100 vasos</text>
        <text x="612" y="256" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">S/2.00 → 180 vasos</text>
        <text x="510" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">precio −20 % · cantidad +80 %</text>
        <text x="510" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">curva plana: mucha reacción</text>
        <text x="510" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">hay sustitutos cerca: otra gaseosa, agua, jugo</text>
        <text x="350" y="330" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: la elasticidad mide cuánto reacciona la cantidad cuando el precio cambia.</text>
        <text x="350" y="348" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La elasticidad de la oferta y el tiempo.</strong> En el corto plazo la oferta es <em>inelástica</em>: el camión ya llegó y no se puede traer más mercadería aunque el precio suba (izquierda). En el largo plazo la oferta es más <em>elástica</em>: con tiempo, los productores siembran más, amplían sus locales o compran más insumos (derecha). Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="350" viewBox="0 0 700 350" role="img" aria-label="Oferta inelástica y elástica según el tiempo">
        <defs>
          <marker id="m09b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="36" width="300" height="252" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="190" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">CORTO PLAZO</text>
        <text x="190" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">oferta inelástica (curva empinada)</text>
        <line x1="80" y1="240" x2="320" y2="240" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09b)"/>
        <line x1="80" y1="240" x2="80" y2="100" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09b)"/>
        <circle cx="120" cy="130" r="5" fill="#7a1e1e"/>
        <circle cx="280" cy="170" r="5" fill="#7a1e1e"/>
        <line x1="120" y1="130" x2="280" y2="170" stroke="#7a1e1e" stroke-width="2.2"/>
        <text x="190" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">el camión ya llegó: no hay más cajas hoy</text>
        <text x="190" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">aunque el precio suba, la cantidad apenas crece</text>
        <text x="190" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">ejemplo: limones una semana de lluvias</text>
        <rect x="360" y="36" width="300" height="252" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="510" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">LARGO PLAZO</text>
        <text x="510" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">oferta elástica (curva más plana)</text>
        <line x1="400" y1="240" x2="640" y2="240" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09b)"/>
        <line x1="400" y1="240" x2="400" y2="100" stroke="#20242c" stroke-width="1.4" marker-end="url(#m09b)"/>
        <circle cx="430" cy="150" r="5" fill="#3c6e3c"/>
        <circle cx="600" cy="130" r="5" fill="#3c6e3c"/>
        <line x1="430" y1="150" x2="600" y2="130" stroke="#3c6e3c" stroke-width="2.2"/>
        <text x="510" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">con tiempo: siembran más, amplían, contratan</text>
        <text x="510" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">al subir el precio, la cantidad reacciona mucho</text>
        <text x="510" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">ejemplo: plantaciones de mango, dos temporadas</text>
        <text x="350" y="340" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: el tiempo amplía la capacidad de reacción de la oferta.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema 08 mostró cómo el mercado encuentra su equilibrio. Pero no todos los equilibrios se mueven igual: cuando el pan del desayuno sube unos centavos, casi nadie deja de comprarlo; cuando el refresco del quiosco sube veinte céntimos, media clase cambia de marca o de bebida. ¿Por qué una misma alza produce reacciones tan distintas? La respuesta es la <strong>elasticidad</strong>: la medida de cuánto reacciona la cantidad comprada o vendida cuando el precio cambia.",
        "La elasticidad está en la vida diaria de Piura: la cooperativa mango sabe que no puede responder de inmediato a un precio internacional alto porque una plantación tarda temporadas; el quiosco de la playa no puede cobrar lo que quiera por el refresco porque el estudiante compra otra bebida; y la bodega del barrio sube el pan sabiendo que sus clientes seguirán comprándolo. Comprender la elasticidad convierte esas observaciones en decisiones razonadas de compra y de venta.",
    ]
    proposito = [
        "Explicar qué mide la elasticidad-precio y clasificar una demanda como elástica, inelástica o de elasticidad unitaria.",
        "Identificar los determinantes de la elasticidad de la demanda: sustitutos, necesidad o lujo, proporción del gasto y tiempo.",
        "Explicar la elasticidad de la oferta y el papel del corto y del largo plazo.",
        "Usar el ingreso total (precio × cantidad) para decidir si conviene subir o rebajar el precio, con ejemplos del Perú y de Piura.",
    ]
    desarrollo = [
        ("3.1 La idea de elasticidad", [
            "La <strong>elasticidad-precio de la demanda</strong> mide la sensibilidad de la cantidad demandada ante un cambio del precio, manteniendo constante todo lo demás (<strong>ceteris paribus</strong>). Se compara el cambio porcentual de la cantidad con el cambio porcentual del precio: <strong>coeficiente de elasticidad = % de cambio de la cantidad ÷ % de cambio del precio</strong> (en valores absolutos). Si el precio sube 10 % y la cantidad baja 20 %, el coeficiente es 20 ÷ 10 = 2: la cantidad reacciona el doble que el precio.",
            "Con ese coeficiente, tres casos ordenan el tema. Demanda <strong>elástica</strong>: coeficiente mayor que 1; la cantidad reacciona más que el precio. Demanda <strong>inelástica</strong>: coeficiente menor que 1; la cantidad apenas reacciona. Demanda de <strong>elasticidad unitaria</strong>: coeficiente igual a 1; las dos varían en la misma proporción. En el gráfico, la demanda elástica se dibuja más <strong>plana</strong> y la inelástica más <strong>empinada</strong>: la forma de la línea resume la historia.",
        ]),
        ("3.2 Demanda elástica y demanda inelástica", [
            "La demanda de un producto es <strong>elástica</strong> cuando los compradores encuentran fácilmente alternativas: refrescos de una marca, helados, snacks, ropa de moda. Un alza pequeña desalenta a muchos: el estudiante cambia de bebida, espera la rebaja o compra el sustituto. La demanda es <strong>inelástica</strong> cuando el bien es difícil de reemplazar: un medicamento de uso diario, el gas doméstico para cocinar, el pan del desayuno, la gasolina para quien ya tiene auto. Aunque el precio suba, la cantidad apenas baja: la necesidad manda.",
            "Este conocimiento se usa todos los días sin notarlo. El puesto de jugos no puede cobrar S/8 por un vaso porque la gente opta por el agua o el emoliente; la bodega sí puede subir el pan unos céntimos porque el desayuno no se salta. Ninguna de las dos decisiones es «mala»: cada precio responde a cuánta elasticidad enfrenta el producto.",
        ]),
        ("3.3 Los determinantes de la elasticidad de la demanda", [
            "Cuatro factores deciden si una demanda es elástica o inelástica. Primero, los <strong>sustitutos disponibles</strong>: cuantos más reemplazos existen (otra marca, otro producto que cumple la misma función), más elástica es la demanda. Segundo, ser <strong>necesidad o lujo</strong>: las necesidades (arroz, transporte, medicamento) tienen demanda inelástica; los lujos y los gustos (postres, mascotas de raza, videojuegos) la tienen elástica.",
            "Tercero, la <strong>proporción del gasto</strong> en el presupuesto: un producto que consume casi todo el ingreso se vigila de cerca y su demanda tiende a ser elástica; un gasto menor (la sal, el fósforo) apenas se nota, aunque suba de precio. Cuarto, el <strong>tiempo</strong>: en el corto plazo cuesta cambiar hábitos y la demanda es menos elástica; con el tiempo aparecen sustitutos, se cambia de marca o de costumbre, y la demanda se vuelve más elástica. La gasolina, por ejemplo, es inelástica en el mes pero más elástica en años: la gente termina cambiando de vehículo o de horario.",
        ]),
        ("3.4 La elasticidad de la oferta", [
            "La <strong>elasticidad-precio de la oferta</strong> mide cuánto reacciona la cantidad ofrecida ante un cambio del precio. La oferta depende de la <strong>capacidad de producción</strong>: si el camión ya llegó, no hay más cajas hoy, aunque el precio suba; si hay inventarios o espacio, la reacción es rápida. Por eso, en el <strong>corto plazo</strong> la oferta suele ser inelástica y, en el <strong>largo plazo</strong>, más elástica: con tiempo se siembra más, se amplía el local, se contrata gente o se compra más insumo.",
            "Los productos agrícolas lo muestran con claridad: una plantación de mango tarda temporadas en producir, de modo que la oferta de esta cosecha es inelástica; el puesto que vende limones puede reponer el canasto en una hora si le pagan mejor. Cuanto más rápida es la reposición, más elástica es la oferta.",
        ]),
        ("3.5 Elasticidad e ingreso total", [
            "El <strong>ingreso total</strong> del vendedor es el precio multiplicado por la cantidad vendida: IT = P × Q. La elasticidad decide qué pasa con el ingreso cuando el precio cambia. Si la demanda es <strong>inelástica</strong>, al subir el precio la cantidad baja poco, así que el ingreso total <strong>sube</strong>: la bodega que alza el pan vende casi lo mismo y gana más por unidad. Si la demanda es <strong>elástica</strong>, al subir el precio la cantidad cae mucho y el ingreso total <strong>baja</strong>; por eso los puestos de helados y refrescos promocionan y rebajan: la rebaja atrae tantos compradores que el ingreso sube.",
            "Esta regla —elástica: rebajar suma; inelástica: alzar suma— es una de las herramientas más útiles de la microeconomía escolar, porque explica los descuentos de temporada, las promociones del quiosco y los precios de los productos de primera necesidad. El cuadro comparativo 2 la resume.",
        ]),
        ("3.6 La elasticidad en el Perú y en Piura", [
            "En el Perú, la elasticidad explica decisiones públicas y privadas: los combustibles tienen demanda inelástica a corto plazo, y por eso sus precios se vigilan y regulan de cerca (Osinergmin supervisa el mercado de hidrocarburos); los productos de la canasta básica se estudian porque su demanda apenas reacciona y las familias los compran aun cuando suben; y las empresas de bebidas gaseosas compiten con promociones precisamente porque la demanda de su marca es muy elástica.",
            "En Piura, los ejemplos abundan: el limón tras una semana de lluvias muestra la oferta inelástica del corto plazo —no hay más cajas aunque el precio suba—; la cooperativa de mango muestra la elasticidad del largo plazo: el precio internacional alto de este año se traduce en más plantaciones solo en las próximas temporadas; el agua embotellada en la playa es inelástica porque la sed no negocia; y los helados de Máncora son elásticos porque el estudiante puede elegir entre helado, jugo o gaseosa. Anotar precios y ventas de un puesto durante dos semanas permite calcular un coeficiente con datos propios.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. ¿Qué demanda reacciona más al precio? (datos de estudio)",
        ["Producto", "Cambio del precio", "Cambio de la cantidad", "Clasificación"],
        [28, 22, 26, 24],
        [
            ("Medicamento de uso diario", "+20 %", "−5 %", "Inelástica (0.25)"),
            ("Gasolina a corto plazo", "+10 %", "−5 %", "Inelástica (0.5)"),
            ("Agua embotellada en la playa", "+100 %", "−10 %", "Inelástica (0.1)"),
            ("Refresco de una marca", "−20 %", "+80 %", "Elástica (4)"),
            ("Helados de la playa", "−10 %", "+20 %", "Elástica (2)"),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Demanda elástica, inelástica y de elasticidad unitaria",
            ["Tipo", "Coeficiente", "Ejemplo", "Ingreso total si el precio sube"],
            [20, 18, 30, 32],
            [
                ("Elástica", "Mayor que 1", "Refresco de una marca; helados; ropa de moda", "Baja: la cantidad cae mucho más que el alza"),
                ("Inelástica", "Menor que 1", "Medicamento esencial; gas doméstico; pan del desayuno", "Sube: la cantidad cae poco"),
                ("Elasticidad unitaria", "Igual a 1", "Caso de referencia; el precio y la cantidad varían en la misma proporción", "No cambia: P × Q se compensa"),
            ]),
        (
            "Cuadro comparativo 3. Determinantes de la elasticidad de la demanda",
            ["Determinante", "Cuando predomina", "Efecto sobre la elasticidad"],
            [26, 38, 36],
            [
                ("Sustitutos disponibles", "Hay muchos reemplazos cerca", "La demanda es más elástica"),
                ("Necesidad o lujo", "El bien es una necesidad", "La demanda es más inelástica"),
                ("Proporción del gasto", "El gasto es pequeño en el presupuesto", "La demanda es más inelástica"),
                ("Tiempo", "Pasa el tiempo y cambian hábitos", "La demanda se vuelve más elástica"),
            ]),
        (
            "Cuadro comparativo 4. Elasticidad de la oferta: corto y largo plazo",
            ["Aspecto", "Corto plazo", "Largo plazo"],
            [22, 39, 39],
            [
                ("Capacidad de reacción", "Limitada: el camión ya llegó, la cosecha está", "Amplia: se siembra, se amplía, se contrata"),
                ("Forma de la curva", "Empinada (inelástica)", "Más plana (elástica)"),
                ("Ejemplo de Piura", "Limones tras una semana de lluvias", "Plantaciones de mango en dos temporadas"),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: el cuadro 1 ordena cinco productos por su reacción al precio. Los tres primeros comparten algo: son difíciles de reemplazar, así que su cantidad apenas se mueve y su curva es empinada. Los dos últimos tienen sustitutos a la vuelta de la esquina y reaccionan de golpe. Ninguno de los dos grupos es «mejor»: el vendedor de un bien inelástico sabe que un alza moderada suma ingreso, y el vendedor de un bien elástico sabe que la rebaja bien hecha también lo suma. La elasticidad no califica productos: informa decisiones.",
    ]
    peru = [
        "En el Perú, la elasticidad se ve en las decisiones de precios y de política: el mercado de combustibles, con demanda inelástica a corto plazo, es supervisado por Osinergmin; los alimentos de la canasta básica se estudian en los informes del BCRP porque su demanda inelástica pesa en la inflación que sienten las familias; y las marcas de gaseosas, snacks y celulares compiten con ofertas y descuentos porque sus demandas son elásticas y una rebaja bien calculada aumenta el ingreso total. También explica impuestos: se cobran con más facilidad sobre productos de demanda inelástica, porque el consumo casi no cae.",
    ]
    piura = [
        "Piura ofrece un laboratorio natural. El limón tras las lluvias: oferta inelástica, precio al alza y familias que compran casi igual (demanda inelástica del ingrediente del ceviche). La cooperativa de mango: precio internacional alto hoy, más producción solo en las próximas temporadas. El agua embotellada de la playa: demanda inelástica, y por eso su precio sube sin desplomar las ventas. Los helados de Máncora: demanda elástica, promociones y segunda unidad a mitad de precio. El estudiante puede entrevistar a un vendedor: «cuando subes el precio, ¿te dejan de comprar mucho o poco?» La respuesta es elasticidad contada en una frase.",
    ]
    ejercicios = [
        ejercicio_res(1, "Clasificar una demanda con porcentajes",
                      "El precio de un refresco de marca baja 20 % (de S/2.50 a S/2.00) y la cantidad vendida sube 80 % (de 100 a 180 vasos). ¿Cuál es el coeficiente y la clasificación?",
                      ["Coeficiente = % de cambio de la cantidad ÷ % de cambio del precio = 80 ÷ 20 = 4.",
                       "El coeficiente es mayor que 1: la cantidad reacciona cuatro veces más que el precio.",
                       "La demanda es elástica; en el gráfico se dibuja plana."],
                      "Coeficiente 4: demanda elástica. Los sustitutos cercanos explican la gran reacción."),
        ejercicio_res(2, "Comparar el ingreso total",
                      "El quiosco vende a S/2.50 y vende 100 vasos por semana; si rebaja a S/2.00, vende 180. ¿Cuál es el ingreso total en cada caso y qué recomienda la elasticidad?",
                      ["IT con S/2.50: 2.50 × 100 = S/250.",
                       "IT con S/2.00: 2.00 × 180 = S/360.",
                       "Como la demanda es elástica, la rebaja suma ingreso: S/110 más por semana."],
                      "S/250 frente a S/360: con demanda elástica, rebajar aumenta el ingreso total."),
        ejercicio_res(3, "Un alza que suma",
                      "La farmacia sube el precio de un medicamento de uso diario de S/8 a S/10 (+25 %) y las cajas vendidas caen de 200 a 190 (−5 %). ¿Qué pasa con el ingreso total y por qué?",
                      ["Coeficiente = 5 ÷ 25 = 0.2: demanda inelástica.",
                       "IT antes: 8 × 200 = S/1,600. IT después: 10 × 190 = S/1,900.",
                       "Como la cantidad apenas baja, el alza suma S/300 al ingreso semanal."],
                      "Con demanda inelástica, subir el precio aumenta el ingreso total: la necesidad no negocia."),
        ejercicio_res(4, "Identificar el determinante",
                      "Clasifica cada caso: (a) la demanda del agua embotellada en la playa casi no reacciona; (b) la demanda de helados reacciona mucho; (c) la demanda de gasolina se vuelve más reactiva con los años.",
                      ["(a) Es una necesidad urgente en ese lugar: demanda inelástica por falta de sustitutos.",
                       "(b) Hay muchos sustitutos (jugo, gaseosa, emoliente): demanda elástica.",
                       "(c) El tiempo amplía la elasticidad: con los años se cambian hábitos y vehículos."],
                      "(a) necesidad y sustitutos; (b) sustitutos; (c) tiempo: los determinantes de la elasticidad en acción."),
    ]
    sintesis = [
        "La elasticidad mide cuánto reacciona la cantidad ante un cambio del precio: coeficiente = % de cambio de la cantidad ÷ % de cambio del precio.",
        "Demanda elástica: coeficiente mayor que 1 y curva plana; inelástica: menor que 1 y curva empinada; unitaria: igual a 1.",
        "Los determinantes de la elasticidad de la demanda son los sustitutos, la necesidad o el lujo, la proporción del gasto y el tiempo.",
        "La oferta es inelástica a corto plazo y más elástica a largo plazo: el tiempo amplía la capacidad de reacción.",
        "El ingreso total (P × Q) lo resume: con demanda inelástica, alzar suma; con demanda elástica, rebajar suma. Piura lo muestra en el limón, el agua de playa y los helados.",
    ]
    glosario = [
        ("Elasticidad", "Medida de la sensibilidad de una cantidad ante un cambio del precio."),
        ("Elasticidad-precio de la demanda", "Cambio porcentual de la cantidad demandada dividido entre el cambio porcentual del precio."),
        ("Coeficiente de elasticidad", "Número que resulta de esa división (en valores absolutos)."),
        ("Demanda elástica", "La cantidad reacciona más que el precio: coeficiente mayor que 1; curva plana."),
        ("Demanda inelástica", "La cantidad apenas reacciona: coeficiente menor que 1; curva empinada."),
        ("Demanda de elasticidad unitaria", "Precio y cantidad varían en la misma proporción: coeficiente igual a 1."),
        ("Bien de primera necesidad", "Bien esencial cuya demanda es inelástica: arroz, medicamento, gas."),
        ("Bien de lujo", "Bien prescindible cuya demanda suele ser elástica."),
        ("Sustitutos cercanos", "Productos que cumplen la misma función; hacen la demanda más elástica."),
        ("Proporción del gasto", "Peso del producto en el presupuesto del comprador."),
        ("Elasticidad-precio de la oferta", "Sensibilidad de la cantidad ofrecida ante un cambio del precio."),
        ("Oferta inelástica", "La cantidad ofrecida apenas reacciona: típica del corto plazo."),
        ("Oferta elástica", "La cantidad ofrecida reacciona con fuerza: típica del largo plazo."),
        ("Corto plazo", "Periodo en el que la capacidad de producción casi no puede cambiar."),
        ("Largo plazo", "Periodo suficiente para ampliar plantaciones, locales o inventarios."),
        ("Ingreso total", "Precio multiplicado por la cantidad vendida (IT = P × Q)."),
        ("Ceteris paribus", "Expresión latina: «todo lo demás se mantiene constante»."),
        ("Promoción", "Rebaja temporal que suma compradores cuando la demanda es elástica."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulo sobre la elasticidad y su aplicación.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre elasticidad y decisiones de precio.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulo de la elasticidad de la demanda y de la oferta.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de demanda, elasticidad y consumo.",
        "Organismo Supervisor de la Energía y Minería (Osinergmin). Material educativo sobre mercados de combustibles y electricidad (referencia institucional general).",
        "Banco Central de Reserva del Perú (BCRP). Informes sobre precios e inflación de los hogares peruanos (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("La elasticidad-precio de la demanda mide:", "cuánto sube el precio cuando la oferta baja.",
     "cuánto reacciona la cantidad demandada ante un cambio del precio.",
     "el precio máximo que fija el Estado.",
     "el ingreso de los vendedores del mercado.", "B"),
    ("Si el precio de un bien sube 10 % y la cantidad demandada baja 20 %, la demanda es:", "inelástica.",
     "de elasticidad unitaria.",
     "elástica: el coeficiente es 2.",
     "imposible de medir.", "C"),
    ("En el gráfico, la demanda elástica se dibuja:", "empinada.",
     "más plana.",
     "vertical.",
     "con pendiente positiva.", "B"),
    ("La demanda de un medicamento de uso diario suele ser:", "elástica porque hay muchas marcas.",
     "de elasticidad unitaria.",
     "imposible de clasificar.",
     "inelástica: la necesidad manda.", "D"),
    ("Los determinantes de la elasticidad de la demanda incluyen:", "los costos fijos y la publicidad del vendedor.",
     "los sustitutos, la necesidad o el lujo, la proporción del gasto y el tiempo.",
     "la moneda y el banco central.",
     "el número de trabajadores de la empresa.", "B"),
    ("Cuanto más sustitutos cercanos tiene un producto, su demanda es:", "más elástica.",
     "más inelástica.",
     "siempre unitaria.",
     "cero.", "A"),
    ("Los bienes de primera necesidad suelen tener demanda:", "elástica.",
     "unitaria.",
     "inelástica.",
     "nula.", "C"),
    ("La elasticidad-precio de la oferta mide:", "cuánto reacciona la cantidad ofrecida ante un cambio del precio.",
     "el precio de equilibrio del mercado.",
     "la demanda de los consumidores.",
     "el ingreso total de las familias.", "A"),
    ("A corto plazo, la oferta suele ser:", "elástica porque se amplían los locales de golpe.",
     "inelástica: la capacidad de producción casi no puede cambiar.",
     "nula.",
     "unitaria siempre.", "B"),
    ("El ingreso total del vendedor se calcula:", "restando el precio a la cantidad.",
     "sumando el precio y la cantidad.",
     "multiplicando el precio por la cantidad vendida.",
     "dividiendo la cantidad entre el precio.", "C"),
    ("Si la demanda es inelástica, al subir el precio el ingreso total:", "baja de golpe.",
     "desaparece.",
     "no se puede calcular.",
     "sube: la cantidad cae poco.", "A"),
    ("Si la demanda es elástica, la estrategia que suma ingreso suele ser:", "subir el precio siempre.",
     "rebajar el precio con promociones que atraen muchos compradores.",
     "quitar el producto del mercado.",
     "no cambiar jamás el precio.", "B"),
    ("El agua embotellada en una playa a mediodía suele tener demanda:", "elástica por la competencia.",
     "de elasticidad unitaria.",
     "nula.",
     "inelástica: la sed no negocia.", "D"),
    ("Con el tiempo, la demanda de un producto tiende a:", "hacerse más elástica: cambian hábitos y aparecen sustitutos.",
     "hacerse siempre inelástica.",
     "desaparecer por completo.",
     "quedar congelada.", "C"),
]

def filas_b():
    return [
        ("La elasticidad compara cambios porcentuales de cantidad y de precio.", "V"),
        ("Una demanda con coeficiente menor que 1 se llama elástica.", "F"),
        ("La curva de una demanda elástica se dibuja más plana que la de una inelástica.", "V"),
        ("El ingreso total se calcula multiplicando el precio por la cantidad vendida.", "V"),
        ("Con demanda inelástica, rebajar el precio siempre aumenta el ingreso total.", "F"),
        ("El tiempo amplía la elasticidad tanto de la demanda como de la oferta.", "V"),
        ("La demanda de un producto con muchos sustitutos suele ser inelástica.", "F"),
        ("La oferta agrícola de esta cosecha es inelástica aunque el precio suba hoy.", "V"),
    ]

items_c = [
    "La medida de cuánto reacciona la cantidad ante un cambio del precio se llama " + LINEA() + ".",
    "Cuando el coeficiente es mayor que 1, la demanda se llama " + LINEA() + ".",
    "Cuando el coeficiente es menor que 1, la demanda se llama " + LINEA() + ".",
    "El ingreso del vendedor se calcula multiplicando el precio por la cantidad: es el ingreso " + LINEA() + ".",
    "Los productos que cumplen la misma función y hacen la demanda más elástica son los " + LINEA() + " cercanos.",
    "La oferta del corto plazo es " + LINEA() + " porque la producción casi no puede cambiar.",
]

pares_d = [
    ("Demanda elástica ( )", "A. Ingreso total: P × Q."),
    ("Demanda inelástica ( )", "B. Coeficiente mayor que 1: curva plana."),
    ("Elasticidad unitaria ( )", "C. Coeficiente menor que 1: curva empinada."),
    ("Ingreso total ( )", "D. Coeficiente igual a 1."),
    ("Sustitutos cercanos ( )", "E. Hacen la demanda más elástica."),
    ("Corto plazo ( )", "F. Oferta que apenas puede reaccionar."),
]

bloque_e = (
    "Tabla 1. Refresco de quiosco: precio, ventas e ingreso total (datos de estudio)",
    ["Precio (S/ por vaso)", "Vasos vendidos por semana", "Ingreso total (S/)"],
    [
        ("2.50", "100", "250"),
        ("2.00", "180", "360"),
        ("1.50", "300", "450"),
    ],
    [
        "Al bajar el precio de S/2.50 a S/2.00, ¿cuánto aumentó la cantidad en porcentaje y cuánto bajó el precio?",
        "¿Qué indica esa comparación sobre la elasticidad de la demanda del refresco?",
        "¿Qué pasó con el ingreso total al rebajar el precio y por qué?",
        "¿Qué estrategia de precio recomienda la elasticidad para este quiosco?",
    ])

items_f = [
    "(Leer) Con el cuadro comparativo 1 de la separata, clasifica cada producto y explica qué lo vuelve elástico o inelástico.",
    "(Calcular) Un producto sube de precio 10 % y su cantidad demandada baja 20 %. Calcula el coeficiente, clasifica la demanda y decide: ¿conviene subir el precio al vendedor según el ingreso total?",
    "(Caso) La bodega del barrio sube el pan del desayuno de S/0.20 a S/0.25 y casi nadie deja de comprarlo; el puesto de jugos sube de S/4.00 a S/5.00 y pierde la mitad de sus clientes. Explica ambos resultados con la elasticidad.",
    "(Razonar) ¿Por qué el tiempo amplía la elasticidad de la demanda?",
    "(Diferenciar) Diferencia demanda elástica e inelástica usando el coeficiente, la forma de la curva y el efecto sobre el ingreso total.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre cómo la elasticidad ayuda a un vendedor piurano a decidir sus precios.",
]

just_b = {
    1: ("V", "La elasticidad compara % de cambio de cantidad con % de cambio de precio."),
    2: ("F", "Es inelástica. Corrección: la demanda elástica tiene coeficiente mayor que 1."),
    3: ("V", "Más reacción de la cantidad = curva más plana."),
    4: ("V", "Ingreso total = P × Q."),
    5: ("F", "Es al revés. Corrección: con demanda inelástica, subir el precio aumenta el ingreso total."),
    6: ("V", "Con el tiempo cambian hábitos y aparecen sustitutos; la producción también se amplía."),
    7: ("F", "Es elástico. Corrección: muchos sustitutos hacen la demanda más elástica."),
    8: ("V", "La cosecha ya está: no hay más cajas aunque el precio suba."),
}

just_c = [
    ("elasticidad", "Concepto central del tema."),
    ("elástica", "Coeficiente mayor que 1: mucha reacción."),
    ("inelástica", "Coeficiente menor que 1: poca reacción."),
    ("total", "Ingreso total = precio × cantidad."),
    ("sustitutos", "Los sustitutos cercanos amplían la reacción."),
    ("inelástica", "Corto plazo: capacidad de producción fija."),
]

d_resp = ("1-B; 2-C; 3-D; 4-A; 5-E; 6-F",
          "Clave completa: demanda elástica (B), demanda inelástica (C), elasticidad unitaria (D), ingreso total (A), sustitutos cercanos (E), corto plazo (F). Cada letra se usa una sola vez.")

just_e = {
    1: ("El precio bajó 20 % y la cantidad subió 80 %.",
        "De 100 a 180 vasos es un aumento de 80 %; de S/2.50 a S/2.00 es una rebaja de 20 %."),
    2: ("El coeficiente es 80 ÷ 20 = 4: demanda elástica.",
        "La cantidad reacciona cuatro veces más que el precio: hay sustitutos cerca."),
    3: ("El ingreso total subió de S/250 a S/360 y luego a S/450.",
        "Con demanda elástica, la rebaja atrae tantos compradores que P × Q crece."),
    4: ("Rebajar con promociones: la demanda elástica premia los precios menores.",
        "Mientras el coeficiente siga siendo mayor que 1, cada rebaja suma ingreso."),
}

just_f = {
    1: ("Respuesta esperada",
        "Medicamento, gasolina a corto plazo y agua de playa son inelásticos: son necesidades con pocos sustitutos. Refresco de marca y helados son elásticos: hay reemplazos cerca y el comprador responde de golpe."),
    2: ("Respuesta esperada",
        "Coeficiente = 20 ÷ 10 = 2: demanda elástica. Con demanda elástica, subir el precio reduce el ingreso total (la cantidad cae más que el alza), así que conviene mantener o rebajar el precio con promociones."),
    3: ("Respuesta esperada",
        "El pan es una necesidad del desayuno con pocos sustitutos: demanda inelástica, la cantidad casi no cae y el alza suma ingreso. El jugo tiene muchos sustitutos (gaseosa, agua, emoliente): demanda elástica, pierde la mitad de clientes y el ingreso baja."),
    4: ("Respuesta esperada",
        "Porque con el tiempo el comprador aprende, compara y cambia: aparecen nuevas marcas, se ajustan hábitos y se descubren reemplazos. Lo que hoy se tolera (necesidad), mañana se sustituye; por eso la elasticidad crece con el horizonte de tiempo."),
    5: ("Respuesta esperada",
        "Elástica: coeficiente mayor que 1, curva plana y rebajar suma ingreso. Inelástica: coeficiente menor que 1, curva empinada y alzar suma ingreso. La forma de la curva resume cuánta reacción enfrenta el vendedor."),
    6: ("Respuesta esperada",
        "Puede clasificar su producto (¿tiene sustitutos?, ¿es necesidad?), calcular su ingreso total con y sin rebaja, y decidir: si la demanda es elástica, promociona; si es inelástica, cuida el margen sin espantar al cliente. La elasticidad convierte la intuición del mercado en decisión medida. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (definición y coeficiente de elasticidad, clasificación elástica/inelástica/unitaria, determinantes de la elasticidad de la demanda, elasticidad de la oferta según el tiempo, y la regla del ingreso total) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los ejemplos (refresco de quiosco, medicamento, agua de playa, helados de Máncora, limón tras las lluvias) son datos de estudio para la clase, no estadísticas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir elástico con inelástico, olvidar que el coeficiente se calcula con porcentajes, creer que rebajar siempre suma ingreso y no reconocer el papel del tiempo.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
