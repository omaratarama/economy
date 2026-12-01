#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 10 de 2.º de secundaria — Competencia y estructuras de mercado:
separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "10"
NOMBRE = "Competencia y estructuras de mercado"
CARPETA = "10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El espectro de las estructuras de mercado.</strong> De izquierda a derecha disminuye el número de vendedores y aumenta el control sobre el precio: competencia perfecta (muchísimos), competencia monopolística (muchos, con producto diferenciado), oligopolio (pocos grandes) y monopolio (uno solo). Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Espectro de estructuras de mercado">
        <defs>
          <marker id="m10a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="60" y1="60" x2="640" y2="60" stroke="#20242c" stroke-width="1.8" marker-end="url(#m10a)"/>
        <text x="70" y="48" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">muchos vendedores</text>
        <text x="630" y="48" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">uno solo</text>
        <text x="350" y="86" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">el control del precio aumenta →</text>
        <rect x="50" y="110" width="150" height="150" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="125" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">COMPETENCIA</text>
        <text x="125" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">PERFECTA</text>
        <text x="125" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">muchísimos vendedores</text>
        <text x="125" y="188" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">producto homogéneo</text>
        <text x="125" y="204" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">precio aceptado</text>
        <text x="125" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">mercado de frutas</text>
        <rect x="200" y="110" width="150" height="150" rx="9" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="275" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">COMPETENCIA</text>
        <text x="275" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">MONOPOLÍSTICA</text>
        <text x="275" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">muchos vendedores</text>
        <text x="275" y="188" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">producto diferenciado</text>
        <text x="275" y="204" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cierto control por marca</text>
        <text x="275" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">restaurantes, barberías</text>
        <rect x="350" y="110" width="150" height="150" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="425" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">OLIGOPOLIO</text>
        <text x="425" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">pocos vendedores grandes</text>
        <text x="425" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cada uno vigila a los demás</text>
        <text x="425" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">barreras de entrada</text>
        <text x="425" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">gasolineras, telefonía</text>
        <rect x="500" y="110" width="150" height="150" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="575" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">MONOPOLIO</text>
        <text x="575" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">un único vendedor</text>
        <text x="575" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">sin sustitutos cercanos</text>
        <text x="575" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">fija el precio (regulado)</text>
        <text x="575" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">agua de la ciudad</text>
        <text x="350" y="296" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: a más vendedores y más parecido el producto, menos control sobre el precio.</text>
        <text x="350" y="314" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Ejemplos ilustrativos para la clase; las cifras de mercado varían cada año.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Dos mercados frente a frente (observación de estudio).</strong> Izquierda: el mercado del limón con muchos puestos y precios casi iguales: el comprador elige, el vendedor acepta el precio. Derecha: un único proveedor sin competidores: decide el precio, y por eso el Estado lo regula. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="350" viewBox="0 0 700 350" role="img" aria-label="Muchos vendedores frente a un único proveedor">
        <defs>
          <marker id="m10b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="36" width="300" height="252" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="190" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">MUCHOS VENDEDORES</text>
        <text x="190" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">mercado del limón</text>
        <rect x="60" y="92" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <rect x="118" y="92" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <rect x="176" y="92" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <rect x="234" y="92" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <rect x="60" y="140" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <rect x="118" y="140" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <rect x="176" y="140" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <rect x="234" y="140" width="50" height="40" rx="5" fill="#e5efe5" stroke="#3c6e3c" stroke-width="1.2"/>
        <text x="85" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#3c6e3c">S/2.00</text>
        <text x="143" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#3c6e3c">S/2.10</text>
        <text x="201" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#3c6e3c">S/2.00</text>
        <text x="259" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#3c6e3c">S/2.20</text>
        <text x="190" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">24 puestos · precios casi iguales</text>
        <text x="190" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">el precio lo fija el mercado, no un puesto</text>
        <text x="190" y="268" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">si uno cobra S/3.00, la fila se va al vecino</text>
        <rect x="360" y="36" width="300" height="252" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="510" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">UN ÚNICO PROVEEDOR</text>
        <text x="510" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">agua de la ciudad</text>
        <rect x="450" y="92" width="120" height="64" rx="8" fill="#f7e5e5" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="510" y="118" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">una empresa</text>
        <text x="510" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">sin competidores</text>
        <text x="510" y="186" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">no hay fila del vecino adonde irse</text>
        <text x="510" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">por eso el Estado regula su precio</text>
        <text x="510" y="268" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">el usuario merece un servicio justo</text>
        <text x="350" y="340" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">La competencia disciplina; donde no hay competencia, regula el Estado.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "Los temas anteriores estudiaron cómo se fija el precio en un mercado con demanda y oferta. Pero los mercados no son todos iguales: en el mercado central del limón compiten más de veinte puestos; en la avenida hay cuatro gasolineras; y el agua de la ciudad la lleva una sola empresa. ¿Cambian las reglas cuando hay muchos, pocos o un solo vendedor? Sí: cambia quién decide el precio y qué tan bien se trata al comprador. Ese es el asunto de este tema: la <strong>competencia</strong> y las <strong>estructuras de mercado</strong>.",
        "La competencia está en la vida diaria de Piura: los restaurantes de la misma cuadra compiten con el menú y el sazón; las gasolineras vigilan el precio de la de al lado; el puesto de limones sabe que si cobra de más, el comprador camina tres pasos. Comprender las estructuras de mercado explica por qué unos precios se mantienen bajos, por qué otros se vigilan y quién protege al consumidor cuando un vendedor es demasiado grande.",
    ]
    proposito = [
        "Explicar qué es la competencia y por qué beneficia al consumidor.",
        "Identificar las cuatro estructuras de mercado: competencia perfecta, competencia monopolística, oligopolio y monopolio.",
        "Comparar las estructuras por número de vendedores, tipo de producto y control del precio.",
        "Explicar el papel del Estado y del INDECOPI en la protección de la libre competencia y del consumidor.",
    ]
    desarrollo = [
        ("3.1 Qué es la competencia y qué aporta", [
            "La <strong>competencia</strong> es la rivalidad entre vendedores por atraer a los mismos compradores. El puesto que ofrece mejor precio, mejor calidad o mejor servicio gana clientes; el que descuida su producto los pierde. Esta presión diaria tiene un efecto conocido: <strong>precios menores, mejor calidad y más variedad</strong> para el consumidor. Nadie necesita ordenarlo: el interés de cada vendedor por no perder clientes mantiene el mercado disciplinado.",
            "La competencia también actúa como información. Cuando muchos puestos venden lo mismo a precios parecidos, el comprador sabe de inmediato cuál es el precio razonable del producto; cuando un solo vendedor fija su precio sin rivales, esa referencia desaparece y aparece la duda. Por eso las estructuras de mercado importan: cada una trata distinto al comprador.",
        ]),
        ("3.2 Las cuatro estructuras de mercado", [
            "La <strong>competencia perfecta</strong> reúne tres condiciones: muchísimos vendedores, un producto <strong>homogéneo</strong> (el de un puesto es igual al del otro) y <strong>libre entrada</strong> (cualquiera puede instalarse). Nadie fija el precio: todos lo aceptan del mercado. El ejemplo escolar es el mercado de frutas y granos: el limón es el limón en cualquier caseta.",
            "La <strong>competencia monopolística</strong> tiene también muchos vendedores, pero cada uno ofrece un producto <strong>diferenciado</strong> por marca, sazón o servicio: los restaurantes, las barberías, las juguerías. Como su producto no es idéntico al del vecino, cada uno tiene un pequeño control sobre su precio: puede cobrar un poco más si su sazón lo vale. El <strong>oligopolio</strong> tiene pocos vendedores grandes —gasolineras, telecomunicaciones, aerolíneas domésticas—; cada decisión de precio o promoción obliga a los demás a responder, y las <strong>barreras de entrada</strong> (capital, redes, permisos) mantienen el número bajo. El <strong>monopolio</strong> es el caso de un único vendedor sin sustitutos cercanos: fija el precio sin rivales y por eso el Estado lo regula cuando es un servicio público.",
        ]),
        ("3.3 El vendedor que acepta el precio: la competencia perfecta", [
            "En la competencia perfecta, cada vendedor es un <strong>tomador de precios</strong>: no puede cobrar más porque su producto es idéntico al del vecino y el comprador se iría; tampoco tiene sentido cobrar mucho menos, porque vende todo al precio del mercado. El precio lo determina la demanda y la oferta de todo el mercado, como estudió el tema 08, y cada puesto simplemente lo acepta.",
            "Esta estructura muestra con claridad el beneficio de la competencia: si un puesto intenta cobrar S/3.00 por un limón que se vende en S/2.00 en las otras casetas, pierde sus clientes el mismo día. Sin acuerdo ni vigilancia, el precio de mercado disciplina a todos. Por eso se dice que la competencia perfecta es el mejor escenario para el consumidor: nadie tiene poder para cobrar de más.",
        ]),
        ("3.4 El poder de mercado: oligopolio y monopolio regulados", [
            "Cuando el número de vendedores baja, aparece el <strong>poder de mercado</strong>: la capacidad de influir en el precio. En el oligopolio, unos pocos grandes pueden mantener los precios altos si se entienden; en el monopolio, el vendedor único puede fijar el precio que convenga, porque el comprador no tiene adónde ir. Ese poder daña al consumidor: precios mayores, menos variedad y menos presión para mejorar el servicio.",
            "Por eso el Estado interviene de dos maneras. <strong>Regula</strong> los servicios de un solo proveedor: la Superintendencia Nacional de Servicios de Saneamiento (SUNASS) revisa las tarifas del agua de cada ciudad, y el Osinergmin supervisa la electricidad y los combustibles. Y <strong>protege la libre competencia</strong>: el INDECOPI investiga y sanciona las <strong>colusiones</strong>, es decir, los acuerdos secretos entre competidores para fijar precios (los llamados <strong>carteles</strong>), y los abusos de una empresa con <strong>posición de dominio</strong> en el mercado.",
        ]),
        ("3.5 La competencia en el Perú y en Piura", [
            "En el Perú, la estructura de mercado se observa a simple vista: los mercados de abastos y las ferias son ejemplos de competencia intensiva; los restaurantes y bodegas muestran la diferenciación; la telefonía móvil y el transporte aéreo doméstico se citan a menudo como oligopolios por su número reducido de operadores grandes; y los servicios de agua potable operan como monopolios naturales regulados por la SUNASS. El INDECOPI, por su parte, vigila que las empresas compitan por mérito y no mediante acuerdos que dañen al consumidor.",
            "En Piura, la comparación está a la vuelta de la esquina: el mercado del limón muestra el precio que nace de la competencia entre decenas de puestos; las juguerías del centro muestran la diferenciación —mismo jugo, distinta sazón y precio—; las gasolineras de una misma avenida muestran un oligopolio con precios que se vigilan mutuamente; y la empresa de agua de la ciudad (EPS Grau) muestra el monopolio regulado, con tarifas revisadas por la SUNASS. Identificar la estructura de cada mercado es el paso previo para entender su precio.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Las cuatro estructuras de mercado",
        ["Estructura", "Vendedores", "Producto", "Control del precio", "Ejemplo peruano"],
        [22, 16, 22, 20, 20],
        [
            ("Competencia perfecta", "Muchísimos", "Homogéneo", "Ninguno: acepta el precio del mercado", "Mercado de frutas y granos"),
            ("Competencia monopolística", "Muchos", "Diferenciado", "Pequeño: por marca o sazón", "Restaurantes, barberías"),
            ("Oligopolio", "Pocos grandes", "Igual o diferenciado", "Compartido: cada uno vigila al otro", "Gasolineras, telefonía"),
            ("Monopolio", "Uno", "Único, sin sustitutos", "Alto: lo fija el vendedor (regulado)", "Agua potable de la ciudad"),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Competencia perfecta frente a monopolio",
            ["Aspecto", "Competencia perfecta", "Monopolio"],
            [22, 39, 39],
            [
                ("Número de vendedores", "Muchísimos puestos y productores.", "Un único proveedor."),
                ("Sustitutos para el comprador", "El producto es igual en todas partes.", "No hay sustitutos cercanos."),
                ("Quién fija el precio", "La demanda y la oferta de todo el mercado.", "El proveedor, bajo regulación del Estado."),
                ("Riesgo para el consumidor", "Bajo: puede irse al puesto vecino.", "Alto si no hay regulación: precios y falta de servicio."),
                ("Presión para mejorar", "Constante: la fila se va al vecino.", "Exige vigilancia y metas de servicio."),
            ]),
        (
            "Cuadro comparativo 3. ¿Quién fija el precio en cada estructura?",
            ["Estructura", "Quién fija el precio", "Por qué"],
            [26, 32, 42],
            [
                ("Competencia perfecta", "El mercado (demanda y oferta).", "El producto es homogéneo: cobrar de más pierde al cliente."),
                ("Competencia monopolística", "Cada vendedor, dentro de un margen.", "La diferenciación le da un pequeño poder."),
                ("Oligopolio", "Los pocos grandes, con vigilancia mutua.", "Cada alza o rebaja obliga a los demás a responder."),
                ("Monopolio", "El proveedor, con el precio regulado.", "Sin rivales, su precio sin control dañaría al usuario."),
            ]),
        (
            "Cuadro comparativo 4. Mercados observados en Piura (datos de estudio)",
            ["Mercado", "Vendedores observados", "Rango de precios", "Estructura probable"],
            [26, 22, 26, 26],
            [
                ("Limón en el mercado central", "24 puestos", "S/2.00 – S/2.20", "Competencia perfecta"),
                ("Juguerías del centro", "15 locales", "S/4.00 – S/6.00", "Competencia monopolística"),
                ("Gasolineras de la avenida", "4 estaciones", "S/15.90 – S/15.95", "Oligopolio"),
                ("Agua potable de la ciudad", "1 empresa", "Tarifa única regulada", "Monopolio regulado"),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: el cuadro 4 ordena cuatro mercados piuranos por su estructura. Donde el producto es idéntico y los vendedores abundan (limón), los precios casi no varían: la competencia ya los igualó. Donde la marca diferencia (juguerías), el margen se abre. Donde hay pocos grandes (gasolineras), los precios son muy parecidos porque se vigilan entre ellos. Y donde hay un solo proveedor, el precio se fija por regulación, no por rivalidad. Una misma observación —el precio de un producto en varios puestos— permite identificar la estructura del mercado en que uno se encuentra.",
    ]
    peru = [
        "En el Perú, la defensa de la competencia tiene institución y reglas: el INDECOPI investiga las colusiones y los acuerdos de precios que perjudican a los consumidores, sanciona los abusos de posición de dominio y protege al consumidor frente a prácticas engañosas. Los servicios de un solo proveedor operan bajo regulación: la SUNASS revisa las tarifas del agua de cada ciudad y el Osinergmin supervisa la electricidad y los combustibles. La lógica es la misma en todos los casos: donde la competencia disciplina el precio, se la protege; donde no la hay, se regula en favor del usuario.",
    ]
    piura = [
        "Piura permite recorrer todas las estructuras en una sola mañana. En el mercado central, decenas de puestos de limón compiten con precios casi iguales: competencia perfecta en acción. En el centro, cada juguería defiende su sazón y su precio: diferenciación. En la avenida, las gasolineras se vigilan entre sí: oligopolio. Y el agua que llega a la casa la lleva una sola empresa (EPS Grau), con tarifas revisadas por la SUNASS: monopolio regulado. El estudiante puede elegir un producto, anotar cuántos vendedores lo ofrecen y qué precios cobran: con esos dos datos, ya habrá identificado la estructura del mercado.",
    ]
    ejercicios = [
        ejercicio_res(1, "Clasificar mercados con la tabla",
                      "Con el cuadro comparativo 1, clasifica: (a) el mercado de arroz de una feria con cientos de sacos iguales; (b) las barberías de un barrio; (c) las tres operadoras grandes de telefonía móvil; (d) el agua potable de una ciudad.",
                      ["(a) Competencia perfecta: producto homogéneo y muchísimos vendedores.",
                       "(b) Competencia monopolística: muchos locales con servicio diferenciado.",
                       "(c) Oligopolio: pocos operadores grandes con barreras de entrada.",
                       "(d) Monopolio regulado: un único proveedor con tarifa revisada por el Estado."],
                      "(a) perfecta; (b) monopolística; (c) oligopolio; (d) monopolio regulado: las cuatro estructuras en cuatro mercados."),
        ejercicio_res(2, "El tomador de precios",
                      "El puesto de limones de Rosa intenta cobrar S/3.00 cuando todos cobran S/2.00. ¿Qué le pasará y por qué? ¿Podría ganar cobrando S/1.50?",
                      ["Su producto es idéntico al del vecino: los compradores se irían a las casetas con S/2.00.",
                       "Es un tomador de precios: acepta el precio que fija el mercado.",
                       "Cobrar S/1.50 no tiene sentido: vendería todo igual pero con menos ganancia."],
                      "En competencia perfecta el mercado fija el precio y cada puesto lo acepta; la estrategia está en el servicio, no en el precio."),
        ejercicio_res(3, "Un único proveedor sin rival",
                      "¿Por qué la tarifa del agua de la ciudad la revisa la SUNASS y no la fija libremente la empresa? ¿Qué pasaría sin regulación?",
                      ["Es un monopolio: no hay competidor que presione el precio.",
                       "Sin regulación, la empresa podría fijar tarifas altas sin mejorar el servicio.",
                       "La SUNASS revisa las tarifas y pone metas de servicio en favor del usuario."],
                      "Donde no hay competencia, regula el Estado: la tarifa revisada protege al usuario."),
        ejercicio_res(4, "El acuerdo prohibido",
                      "Tres gasolineras de la misma avenida acuerdan en secreto cobrar todas S/17.00. ¿Cómo se llama esa práctica, quién la sanciona y qué efecto tiene sobre el consumidor?",
                      ["Es una colusión: un acuerdo entre competidores para fijar precios (un cartel).",
                       "El INDECOPI investiga y sanciona esas prácticas de libre competencia.",
                       "El consumidor pierde: paga precios de monopolio sin que exista uno."],
                      "La colusión sustituye la competencia por un acuerdo dañino: el Estado la sanciona en favor del consumidor."),
    ]
    sintesis = [
        "La competencia es la rivalidad entre vendedores por los mismos compradores: trae precios menores, calidad y variedad.",
        "Las cuatro estructuras son competencia perfecta, competencia monopolística, oligopolio y monopolio; se comparan por vendedores, producto y control del precio.",
        "En competencia perfecta el vendedor es tomador de precios: el mercado fija el precio y él lo acepta.",
        "Con pocos o un solo vendedor aparece el poder de mercado; los servicios públicos de un solo proveedor se regulan (SUNASS, Osinergmin).",
        "El INDECOPI protege la libre competencia y sanciona las colusiones y los abusos; Piura muestra las cuatro estructuras en su mercado central, sus juguerías, sus gasolineras y su agua.",
    ]
    glosario = [
        ("Competencia", "Rivalidad entre vendedores por atraer a los mismos compradores."),
        ("Estructura de mercado", "Organización de un mercado según número de vendedores, producto y control del precio."),
        ("Competencia perfecta", "Muchísimos vendedores, producto homogéneo y libre entrada: nadie fija el precio."),
        ("Producto homogéneo", "Idéntico en cualquier vendedor: el limón de una caseta es el de la otra."),
        ("Tomador de precios", "Vendedor que acepta el precio del mercado porque no puede modificarlo."),
        ("Libre entrada y salida", "Cualquiera puede instalarse o retirarse del mercado sin barreras."),
        ("Competencia monopolística", "Muchos vendedores con producto diferenciado: cierto control por marca."),
        ("Producto diferenciado", "Se distingue por marca, sazón o servicio aunque cumpla la misma función."),
        ("Oligopolio", "Pocos vendedores grandes que vigilan mutuamente sus precios."),
        ("Monopolio", "Un único vendedor sin sustitutos cercanos: fija el precio."),
        ("Monopolio natural", "Servicio que por su estructura tiene un solo proveedor: agua de la ciudad."),
        ("Barreras de entrada", "Obstáculos (capital, redes, permisos) que impiden entrar a un mercado."),
        ("Poder de mercado", "Capacidad de un vendedor de influir en el precio."),
        ("Regulación", "Vigilancia del Estado sobre tarifas y servicio de los mercados sin competencia."),
        ("Colusión", "Acuerdo entre competidores para fijar precios o repartirse el mercado."),
        ("Cartel", "Grupo de empresas que coluden: actúan como si fueran un monopolio."),
        ("Posición de dominio", "Poder de una empresa que puede actuar sin atender a sus competidores."),
        ("INDECOPI", "Instituto Nacional de Defensa de la Competencia y de la Protección de la Propiedad Intelectual."),
        ("SUNASS", "Superintendencia Nacional de Servicios de Saneamiento: revisa las tarifas del agua."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre las estructuras de mercado: competencia y monopolio.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre competencia y poder de mercado.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de competencia perfecta, monopolio y regulación.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de análisis de mercados.",
        "INDECOPI. Material educativo sobre libre competencia y protección al consumidor (referencia institucional general).",
        "Superintendencia Nacional de Servicios de Saneamiento (SUNASS). Información sobre tarifas de los servicios de agua potable (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("La competencia entre vendedores consiste en:", "un acuerdo secreto para subir los precios.",
     "la rivalidad por atraer a los mismos compradores.",
     "una orden municipal para vender igual.",
     "la desaparición de los puestos vecinos.", "B"),
    ("En la competencia perfecta, el producto es:", "homogéneo: idéntico en todos los puestos.",
     "exclusivo de cada marca.",
     "de lujo.",
     "imposible de comparar.", "A"),
    ("Un vendedor «tomador de precios» es el que:", "fija el precio que le conviene.",
     "vende sin permiso.",
     "acepta el precio que fija el mercado.",
     "negocia con el municipio.", "C"),
    ("Las cuatro estructuras de mercado son:", "competencia perfecta, monopolística, oligopolio y monopolio.",
     "demanda, oferta, equilibrio y elasticidad.",
     "feria, bodega, mercado y supermercado.",
     "compra, venta, crédito y ahorro.", "A"),
    ("Los restaurantes de una misma cuadra, con sazón distinta cada uno, son un ejemplo de:", "competencia monopolística: producto diferenciado.",
     "competencia perfecta: producto idéntico.",
     "monopolio: un solo vendedor.",
     "colusión: acuerdo de precios.", "A"),
    ("El mercado de frutas de una ciudad, con cientos de puestos que venden el mismo producto, es un ejemplo de:", "competencia monopolística.",
     "competencia perfecta.",
     "oligopolio.",
     "monopolio regulado.", "B"),
    ("El oligopolio se caracteriza por:", "un único vendedor sin rivales.",
     "muchísimos vendedores pequeños.",
     "la ausencia de barreras de entrada.",
     "pocos vendedores grandes que se vigilan entre sí.", "D"),
    ("La competencia beneficia al consumidor porque:", "elimina la variedad de productos.",
     "garantiza precios mayores para todos.",
     "impulsa precios menores, calidad y variedad.",
     "prohíbe las promociones.", "C"),
    ("El monopolio se caracteriza por:", "muchísimos vendedores.",
     "un único vendedor sin sustitutos cercanos.",
     "producto homogéneo con libre entrada.",
     "la ausencia de regulación siempre.", "B"),
    ("Las tarifas del agua potable de una ciudad las revisa:", "el puesto vecino.",
     "la publicidad.",
     "la asamblea de compradores.",
     "el Estado, a través de la SUNASS.", "D"),
    ("El INDECOPI, en materia de libre competencia:", "fija el precio de las frutas cada semana.",
     "vende productos de primera necesidad.",
     "investiga y sanciona colusiones y abusos de posición de dominio.",
     "administra los mercados de abastos.", "C"),
    ("Un acuerdo secreto entre competidores para fijar precios se llama:", "libre entrada.",
     "diferenciación de producto.",
     "tomador de precios.",
     "colusión (un cartel).", "D"),
    ("Las barreras de entrada son:", "los vallados de la feria los días de lluvia.",
     "obstáculos que impiden que nuevos vendedores entren al mercado.",
     "los impuestos que pagan todos los productos.",
     "la lista de precios de la municipalidad.", "B"),
    ("Si un puesto de limones cobra S/3.00 cuando todos cobran S/2.00, lo más probable es que:", "gane más dinero por el precio alto.",
     "logre un monopolio local.",
     "pierda sus compradores, que se irán al puesto vecino.",
     "sea sancionado por la SUNASS.", "C"),
]

def filas_b():
    return [
        ("La competencia trae precios menores y mejor calidad para el consumidor.", "V"),
        ("En la competencia perfecta cada puesto fija libremente su precio.", "F"),
        ("El producto diferenciado da a cada vendedor un pequeño control sobre su precio.", "V"),
        ("El oligopolio tiene muchos vendedores pequeños y sin barreras de entrada.", "F"),
        ("La tarifa del agua de una ciudad la fija libremente la empresa sin revisión alguna.", "F"),
        ("El INDECOPI protege la libre competencia y al consumidor.", "V"),
        ("Un cartel es un acuerdo entre competidores que actúa como un monopolio.", "V"),
        ("En el monopolio no existe sustituto cercano para el comprador.", "V"),
    ]

items_c = [
    "La rivalidad entre vendedores por los mismos compradores se llama " + LINEA() + ".",
    "En la competencia perfecta el producto es " + LINEA() + ": idéntico en todos los puestos.",
    "El vendedor que acepta el precio del mercado es un " + LINEA() + " de precios.",
    "La estructura con pocos vendedores grandes se llama " + LINEA() + ".",
    "El acuerdo secreto entre competidores para fijar precios es una " + LINEA() + ".",
    "El instituto peruano que protege la libre competencia es el " + LINEA() + ".",
]

pares_d = [
    ("Competencia perfecta ( )", "A. Pocos vendedores grandes."),
    ("Competencia monopolística ( )", "B. Un único vendedor sin sustitutos."),
    ("Oligopolio ( )", "C. Producto homogéneo y libre entrada."),
    ("Monopolio ( )", "D. Acuerdo secreto entre competidores."),
    ("Cartel ( )", "E. Muchos vendedores con producto diferenciado."),
    ("SUNASS ( )", "F. Revisa las tarifas del agua potable."),
]

bloque_e = (
    "Tabla 1. Mercados observados en una ciudad (datos de estudio)",
    ["Mercado", "Vendedores observados", "Rango de precios", "Producto"],
    [
        ("Limón, mercado central", "24 puestos", "S/2.00 – S/2.20", "El mismo en todos"),
        ("Juguerías del centro", "15 locales", "S/4.00 – S/6.00", "Sazón distinta cada uno"),
        ("Gasolineras de la avenida", "4 estaciones", "S/15.90 – S/15.95", "Combustible igual"),
        ("Agua potable", "1 empresa", "Tarifa única regulada", "Sin sustituto"),
    ],
    [
        "¿Qué estructura corresponde al mercado del limón y qué dato de la tabla lo muestra?",
        "¿Por qué los precios de las gasolineras son tan parecidos entre sí?",
        "¿Qué estructura presenta el mercado de juguerías y qué le permite cobrar precios distintos?",
        "¿Quién revisa la tarifa del agua y por qué no la fija la competencia?",
    ])

items_f = [
    "(Leer) Con la tabla, clasifica los cuatro mercados y explica qué característica de cada uno determina su estructura.",
    "(Clasificar) Clasifica estos mercados: (a) cientos de puestos que venden sacos idénticos de arroz; (b) tres operadores grandes de telefonía; (c) la barbería de la esquina con su estilo propio; (d) el tren turístico único de una ruta.",
    "(Caso) En la feria nueva del barrio se instalan diez puestos de pollo que compiten con la bodega que vendía sola hasta ahora. ¿Qué pasará con los precios y la calidad?, ¿qué estructura se forma?, ¿quién gana con el cambio?",
    "(Razonar) ¿Por qué el puesto de limones no puede cobrar más que el vecino si el producto es el mismo?",
    "(Diferenciar) Diferencia oligopolio y monopolio por número de vendedores, control del precio y ejemplo peruano de cada uno.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre por qué la competencia y la regulación, cada una en su lugar, protegen al consumidor.",
]

just_b = {
    1: ("V", "La presión de los rivales trae precios menores, calidad y variedad."),
    2: ("F", "Es tomador de precios. Corrección: en competencia perfecta el precio lo fija el mercado."),
    3: ("V", "La diferenciación por marca o sazón da un margen propio."),
    4: ("F", "Son pocos y grandes. Corrección: el oligopolio tiene pocos vendedores y barreras de entrada."),
    5: ("F", "Es un monopolio regulado. Corrección: la SUNASS revisa las tarifas del agua."),
    6: ("V", "Sanciona colusiones, abusos de dominio y protege al consumidor."),
    7: ("V", "El cartel actúa como un monopolio encubierto y daña al consumidor."),
    8: ("V", "Por eso su precio debe regularse en favor del usuario."),
}

just_c = [
    ("competencia", "Concepto central del tema."),
    ("homogéneo", "Producto idéntico en cualquier vendedor."),
    ("tomador", "Acepta el precio que fija el mercado."),
    ("oligopolio", "Pocos vendedores grandes que se vigilan."),
    ("colusión", "Acuerdo secreto entre competidores (también se acepta «colusion»)."),
    ("INDECOPI", "Instituto Nacional de Defensa de la Competencia y de la Protección de la Propiedad Intelectual."),
]

d_resp = ("1-C; 2-E; 3-A; 4-B; 5-D; 6-F",
          "Clave completa: competencia perfecta (C), competencia monopolística (E), oligopolio (A), monopolio (B), cartel (D), SUNASS (F). Cada letra se usa una sola vez.")

just_e = {
    1: ("Competencia perfecta: 24 puestos y precios casi iguales (S/2.00 – S/2.20).",
        "Producto idéntico y muchísimos vendedores: nadie fija el precio."),
    2: ("Porque son un oligopolio: pocas estaciones que se vigilan mutuamente.",
        "Con cuatro estaciones, cada alza o rebaja obliga a las demás a responder; los precios se igualan."),
    3: ("Competencia monopolística: el producto diferenciado (la sazón) permite precios distintos.",
        "Muchos locales, pero cada jugo es distinto: la marca da un pequeño control."),
    4: ("El Estado, a través de la SUNASS: no hay competencia que fije el precio.",
        "Es un monopolio regulado: sin rivales, la tarifa la revisa la autoridad en favor del usuario."),
}

just_f = {
    1: ("Respuesta esperada",
        "Limón: competencia perfecta (producto homogéneo, muchos puestos). Juguerías: competencia monopolística (producto diferenciado). Gasolineras: oligopolio (pocas estaciones). Agua: monopolio regulado (un solo proveedor, sin sustituto)."),
    2: ("Respuesta esperada",
        "(a) Competencia perfecta: sacos idénticos y cientos de vendedores. (b) Oligopolio: tres operadores grandes. (c) Competencia monopolística: servicio con estilo propio. (d) Monopolio: una sola empresa en esa ruta."),
    3: ("Respuesta esperada",
        "La bodega sola cobraba lo que quisiera (monopolio local); con diez puestos compitiendo, los precios bajan, la calidad y la atención mejoran y hay más variedad. Se forma una competencia (perfecta si el producto es igual, monopolística si cada uno diferencia su sazón). Gana el consumidor."),
    4: ("Respuesta esperada",
        "Porque su producto es homogéneo: el limón del vecino es exactamente el mismo y el comprador camina tres pasos. Si cobra de más, pierde la fila el mismo día; por eso acepta el precio que fija el mercado entero."),
    5: ("Respuesta esperada",
        "Oligopolio: pocos vendedores grandes, control compartido con vigilancia mutua, ejemplo de gasolineras o telefonía. Monopolio: un único vendedor, control alto del precio, ejemplo del agua potable regulada por la SUNASS."),
    6: ("Respuesta esperada",
        "La competencia disciplina los mercados con muchos vendedores: nadie puede cobrar de más sin perder clientes. La regulación protege donde no hay rivales: tarifas y servicio revisados. Las dos herramientas, cada una en su lugar, evitan precios abusivos. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (definición de la competencia y sus beneficios, identificación y comparación de las cuatro estructuras, el tomador de precios frente al poder de mercado, y el rol del Estado y del INDECOPI en la libre competencia) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los ejemplos (mercado central, juguerías, gasolineras, agua de la ciudad) son observaciones de estudio para la clase, no estadísticas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir oligopolio con monopolio, creer que en competencia perfecta cada puesto fija su precio, olvidar la regulación de los servicios de un solo proveedor y no reconocer la colusión como práctica sancionada.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
