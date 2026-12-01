#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 05 de 2.º de secundaria — Mercado y sus elementos: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "05"
NOMBRE = "Mercado y sus elementos"
CARPETA = "05_MERCADO_Y_SUS_ELEMENTOS"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El mercado y sus elementos.</strong> El mercado es el conjunto de compradores y vendedores que intercambian un bien o servicio; sus elementos son los demandantes, los oferentes, el bien o servicio y el precio, unidos por dos flujos opuestos: el dinero va de los demandantes a los oferentes y los bienes y servicios van en sentido contrario. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="310" viewBox="0 0 780 310" role="img" aria-label="El mercado y sus elementos">
        <defs>
          <marker id="m05a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="280" y="16" width="220" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="43" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">EL MERCADO</text>
        <line x1="150" y1="60" x2="125" y2="106" stroke="#1f3a5f" stroke-width="1.5" marker-end="url(#m05a)"/>
        <line x1="260" y1="60" x2="295" y2="106" stroke="#1f3a5f" stroke-width="1.5" marker-end="url(#m05a)"/>
        <line x1="520" y1="60" x2="485" y2="106" stroke="#1f3a5f" stroke-width="1.5" marker-end="url(#m05a)"/>
        <line x1="630" y1="60" x2="655" y2="106" stroke="#1f3a5f" stroke-width="1.5" marker-end="url(#m05a)"/>
        <rect x="40" y="110" width="170" height="72" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="125" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">DEMANDANTES</text>
        <text x="125" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">quienes desean comprar</text>
        <text x="125" y="168" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">y pueden pagar</text>
        <rect x="220" y="110" width="170" height="72" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="305" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">OFERENTES</text>
        <text x="305" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">quienes ofrecen el bien</text>
        <text x="305" y="168" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">o servicio a la venta</text>
        <rect x="400" y="110" width="170" height="72" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="485" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">BIEN O SERVICIO</text>
        <text x="485" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">lo que se intercambia:</text>
        <text x="485" y="168" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">pan, corte de pelo, trabajo</text>
        <rect x="580" y="110" width="160" height="72" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="660" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">PRECIO</text>
        <text x="660" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">expresión monetaria</text>
        <text x="660" y="168" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">del valor</text>
        <rect x="120" y="206" width="230" height="44" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.5"/>
        <text x="235" y="226" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">DINERO →</text>
        <text x="235" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">va de los demandantes a los oferentes</text>
        <rect x="430" y="206" width="230" height="44" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.5"/>
        <text x="545" y="226" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">← BIENES Y SERVICIOS</text>
        <text x="545" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">van de los oferentes a los demandantes</text>
        <text x="390" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">El precio comunica y coordina las decisiones de compradores y vendedores.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Tipos de mercado según la competencia.</strong> La cantidad de vendedores y la diferencia entre sus productos determinan la estructura del mercado: desde la competencia perfecta, con muchos puestos que venden lo mismo, hasta el monopolio, con un solo proveedor regulado. Los dos tipos intermedios son los más comunes en las ciudades peruanas. Esquema didáctico con ejemplos de estudio, no estadística oficial.</figcaption>
      <svg width="700" height="350" viewBox="0 0 700 350" role="img" aria-label="Tipos de mercado según la competencia">
        <rect x="40" y="40" width="300" height="130" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="190" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">COMPETENCIA PERFECTA</text>
        <text x="190" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Muchos vendedores y compradores.</text>
        <text x="190" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Producto parecido; precios parecidos.</text>
        <text x="190" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">Ejemplo: frutas y verduras</text>
        <text x="190" y="148" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">del mercado central</text>
        <rect x="360" y="40" width="300" height="130" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="510" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">COMPETENCIA MONOPOLÍSTICA</text>
        <text x="510" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Muchos vendedores; producto diferenciado.</text>
        <text x="510" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Cada uno fija su precio y su estilo.</text>
        <text x="510" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#1f3a5f">Ejemplo: pollerías, bodegas,</text>
        <text x="510" y="148" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#1f3a5f">peluquerías y cafeterías</text>
        <rect x="40" y="190" width="300" height="130" rx="9" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="190" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#8a5a13">OLIGOPOLIO</text>
        <text x="190" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Pocas empresas grandes comparten el mercado.</text>
        <text x="190" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Promociones y publicidad intensa.</text>
        <text x="190" y="280" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">Ejemplo: telefonía móvil</text>
        <text x="190" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">y gas doméstico en botellas</text>
        <rect x="360" y="190" width="300" height="130" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="510" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">MONOPOLIO</text>
        <text x="510" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Un solo vendedor, sin competencia directa.</text>
        <text x="510" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Suele ser regulado por el Estado.</text>
        <text x="510" y="280" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">Ejemplo: agua potable y distribución</text>
        <text x="510" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">eléctrica de una ciudad (regulados)</text>
        <text x="350" y="340" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Ejemplos de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema anterior terminó con una pregunta: ¿cuánto debe vender la empresa para superar su punto de equilibrio? Pero toda venta necesita algo más que un producto: necesita un <strong>mercado</strong> donde haya compradores. En 1.º de secundaria se visitó el mercado como el lugar donde la familia compra; en este tema se estudia el mercado como concepto económico: la organización que une a compradores y vendedores, y el espacio donde se forman los precios.",
        "El mercado está en todas partes: en la plaza central de Piura, en la feria dominical, en la pollería de la esquina, en la contratación de un cosechador de mango, en el depósito que una familia abre en un banco y en el pedido que se hace por internet. Estudiar sus elementos y sus tipos permite entender cómo se coordinan millones de decisiones diarias sin que nadie las ordene.",
    ]
    proposito = [
        "Explicar qué es el mercado desde la economía y identificar sus elementos: demandantes, oferentes, el bien o servicio y el precio.",
        "Clasificar los mercados según lo que se intercambia, según la competencia y según el espacio en que operan.",
        "Reconocer ejemplos de cada tipo de mercado en el Perú y en Piura, incluidos el mercado de trabajo y el mercado financiero.",
        "Valorar la libre competencia, la comparación de precios y los cuidados al comprar en el mercado virtual.",
    ]
    desarrollo = [
        ("3.1 Qué es el mercado", [
            "Desde la economía, el <strong>mercado</strong> es el conjunto de compradores y vendedores de un bien o servicio, y el proceso mediante el cual ambos intercambian libremente. La palabra no designa solo un lugar: la plaza central es un mercado, pero también lo son el mercado del limón que se anuncia por teléfono, el mercado de trabajo que se organiza en las entrevistas de empleo y el mercado virtual que funciona por internet. Lo que define al mercado no es el edificio, sino el <strong>intercambio</strong>: alguien ofrece, alguien demanda y ambos acuerdan un precio.",
            "El mercado opera sin que una autoridad diga a cada puesto cuánto vender: cada vendedor observa lo que compran sus vecinos, cada comprador compara precios y el conjunto «descubre» precios que cambian con la escasez y la abundancia. Cuando el limón escasea, su precio sube y comunica a todos que conviene traer más limón; cuando abunda, el precio baja. Esa función de comunicación es la clave del tema.",
        ]),
        ("3.2 Los elementos del mercado", [
            "El primer elemento son los <strong>demandantes</strong>: las personas, familias o empresas que desean comprar un bien o servicio y tienen capacidad de pago. El segundo son los <strong>oferentes</strong>: quienes producen o venden ese bien o servicio. El tercero es el <strong>bien o servicio</strong>: lo que se intercambia, sea un producto material (pan, limón, filigrana) o una actividad (un corte de pelo, un pasaje, una hora de trabajo). El cuarto es el <strong>precio</strong>: la expresión monetaria del valor, la cantidad de soles que se entrega por cada unidad.",
            "Los dos flujos del mercado son opuestos: el dinero va de los demandantes a los oferentes, y los bienes y servicios van de los oferentes a los demandantes. Además del precio, el intercambio necesita <strong>información</strong> (saber qué se ofrece y a cuánto) y <strong>reglas</strong> (comprobantes de pago, garantías, leyes que protegen la competencia y al consumidor). Sin información ni reglas, el mercado pierde eficiencia y confianza.",
        ]),
        ("3.3 Tipos de mercado según lo que se intercambia", [
            "El <strong>mercado de bienes y servicios</strong> es el más visible: allí se compran alimentos, ropa, transporte, entretenimiento y todos los productos que la familia usa a diario. El <strong>mercado de factores de producción</strong> es donde se contratan los recursos que la empresa necesita: el trabajo (que se paga con sueldos), la tierra o los locales (que se pagan con alquileres) y el capital (que se remunera con intereses). Cuando una agroexportadora contrata cosechadores para la campaña de mango, está operando en el mercado de trabajo, no en el de bienes.",
            "El <strong>mercado financiero</strong> organiza el intercambio de dinero en el tiempo: allí se realizan los depósitos, los créditos, los seguros y la compra de acciones; en el Perú, la Bolsa de Valores de Lima es la referencia del mercado bursátil. Las tres clases conviven: la familia compra pan (bienes y servicios), trabaja y cobra sueldo (factores) y ahorra o pide crédito (financiero).",
        ]),
        ("3.4 Tipos de mercado según la competencia", [
            "En la <strong>competencia perfecta</strong> participan muchos vendedores y compradores con un producto muy parecido: los precios entre puestos del mercado central casi no difieren, porque cualquier comprador puede comparar con el puesto de al lado. En la <strong>competencia monopolística</strong> también hay muchos vendedores, pero cada uno <strong>diferencia</strong> su producto: las pollerías, las bodegas y las cafeterías compiten con recetas, ambiente y marcas, y por eso cada una fija su propio precio.",
            "En el <strong>oligopolio</strong> pocas empresas grandes comparten el mercado, como en la telefonía móvil o el gas doméstico en botellas: sus decisiones de precio y publicidad se vigilan mutuamente. En el <strong>monopolio</strong> hay un solo vendedor: es el caso de servicios como el agua potable o la distribución eléctrica de una ciudad, que se otorgan como concesión y se <strong>regulan</strong> para proteger al usuario. También se habla de monopolio estatal cuando solo el Estado puede realizar una actividad, como la emisión de la moneda nacional, que corresponde al Banco Central de Reserva del Perú.",
        ]),
        ("3.5 Tipos de mercado según el espacio", [
            "Según el alcance geográfico, el mercado puede ser <strong>local</strong> (la feria dominical del distrito), <strong>regional</strong> (el comercio entre las provincias de Piura), <strong>nacional</strong> (una marca que vende en todo el país) o <strong>internacional</strong> (la agroexportación de mango y banano hacia otros continentes). A ellos se suma el <strong>mercado virtual o electrónico</strong>, que funciona por internet y que puede reunir compradores de cualquier lugar con oferentes locales.",
            "El espacio amplía las oportunidades y también los riesgos: vender a otros países exige calidad y cumplimiento; comprar por internet exige verificar al vendedor, comparar precios, revisar garantías y guardar el comprobante. El mercado no desaparece porque no se vea al vendedor: solo cambia de forma, y el comprador informado sigue siendo el mejor protector de su propio bolsillo.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. El mercado como lugar y como proceso económico",
        ["Aspecto", "Mercado como lugar físico", "Mercado como proceso económico"],
        [22, 38, 40],
        [
            ("Qué es", "Espacio donde compradores y vendedores se encuentran: plaza, galería, feria.", "Conjunto de compradores y vendedores que intercambian, estén donde estén."),
            ("Ejemplo", "El mercado central de Piura.", "El pedido de filigrana que una artesana recibe por internet."),
            ("Qué necesita", "Un espacio y horarios.", "Demandantes, oferentes, bien o servicio, precio, información y reglas."),
            ("Cómo se mide", "Por los puestos y las visitas.", "Por las operaciones y los precios acordados."),
            ("Alcance", "Local, del barrio o del distrito.", "Puede ser local, nacional o internacional, incluso virtual."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Elementos del mercado con ejemplos de Piura",
            ["Elemento", "Quién o qué es", "Ejemplo de Piura"],
            [20, 40, 40],
            [
                ("Demandante", "Persona, familia o empresa que desea comprar y puede pagar.", "La familia que compra limón para el ceviche del domingo."),
                ("Oferente", "Quien produce o vende el bien o servicio.", "La señora que vende limón en el mercado central."),
                ("Bien o servicio", "Lo que se intercambia: producto material o actividad.", "Limón, filigrana de Catacaos, pasaje a Máncora."),
                ("Precio", "Expresión monetaria del valor de cada unidad.", "«El limón está a S/4.50 el kilo»."),
                ("Dinero", "Medio de cambio que permite el intercambio.", "Efectivo, transferencia o billetera móvil."),
            ]),
        (
            "Cuadro comparativo 3. Tipos de mercado según la competencia",
            ["Tipo", "Características", "Ejemplo peruano"],
            [24, 40, 36],
            [
                ("Competencia perfecta", "Muchos vendedores y compradores; producto parecido; precios parecidos.", "Frutas y verduras del mercado central."),
                ("Competencia monopolística", "Muchos vendedores con producto diferenciado; cada uno fija su precio.", "Pollerías, bodegas y cafeterías de la ciudad."),
                ("Oligopolio", "Pocas empresas grandes; publicidad intensa; se vigilan entre sí.", "Telefonía móvil y gas doméstico en botellas."),
                ("Monopolio", "Un solo vendedor; suele regularse para proteger al usuario.", "Agua potable y distribución eléctrica de una ciudad."),
            ]),
        (
            "Cuadro comparativo 4. Tipos de mercado según lo que se intercambia y el espacio",
            ["Criterio", "Tipo", "Ejemplo"],
            [26, 28, 46],
            [
                ("Por lo que se intercambia", "Bienes y servicios", "Compra de pan, corte de pelo, pasaje de bus."),
                ("Por lo que se intercambia", "Factores de producción", "Sueldo del cosechador; alquiler de un local."),
                ("Por lo que se intercambia", "Financiero", "Depósito a plazo; crédito; acciones en la Bolsa de Valores de Lima."),
                ("Por el espacio", "Local o regional", "Feria dominical; comercio entre provincias de Piura."),
                ("Por el espacio", "Nacional", "Marca de galletas que vende en todo el Perú."),
                ("Por el espacio", "Internacional", "Agroexportación de mango y banano piuranos."),
                ("Por el espacio", "Virtual o electrónico", "Pedido de artesanía por internet con entrega a domicilio."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: en la Figura 2, la diferencia entre los cuatro cuadros no está en el tamaño de los negocios sino en el <strong>número de vendedores</strong> y en la <strong>semejanza de sus productos</strong>. Con muchos puestos y productos parecidos, el comprador compara y los precios se igualan; con productos diferenciados, cada vendedor construye su propio precio; con pocas empresas, las decisiones de una afectan a las demás; y con un solo proveedor, la regulación del Estado es la que protege al usuario. Esta idea prepara el estudio de la demanda y de la oferta en los próximos temas.",
    ]
    peru = [
        "El Perú muestra todos los tipos de mercado. El mercado central de Lima y los mercados de provincia se acercan a la competencia perfecta; la telefonía móvil opera como oligopolio; el agua potable y la distribución eléctrica se prestan como concesiones reguladas; la Bolsa de Valores de Lima organiza el mercado financiero y las agroexportadoras participan del mercado internacional. El <strong>INDECOPI</strong> protege la libre competencia y a los consumidores: sanciona los acuerdos entre empresas para subir precios y atiende reclamos cuando la información es engañosa. Conocer los tipos de mercado permite al consumidor entender qué esperar de cada uno: comparar en los mercados competitivos y revisar tarifas reguladas en los monopolios.",
    ]
    piura = [
        "Piura ofrece un laboratorio completo. El <strong>mercado central</strong> y las ferias dominicales reúnen cientos de oferentes con productos parecidos; las <strong>pollerías y cafeterías</strong> compiten diferenciando sus menús; la <strong>filigrana de Catacaos</strong> se vende en el mercado local y, gracias a internet, en el mercado virtual e internacional; las <strong>agroexportadoras</strong> contratan cosechadores cada campaña (mercado de trabajo) y financian su operación con créditos (mercado financiero). El estudiante puede observar su distrito y clasificar cinco operaciones de la semana pasada según el tipo de mercado: la clasificación deja de ser teoría cuando aparece en la vida diaria, y cada operación comparada con boleta es una decisión mejor informada.",
    ]
    ejercicios = [
        ejercicio_res(1, "Identificar los elementos del mercado en una escena",
                      "Por la mañana, Rosa compra tamales en el puesto de la esquina: paga S/2.50 cada uno y el vendedor le entrega el pedido con boleta. Identifica los cuatro elementos del mercado presentes en la escena.",
                      ["Demandante: Rosa y las demás personas que compran tamales y pueden pagarlos.",
                       "Oferente: la señora que prepara y vende los tamales.",
                       "Bien o servicio: el tamal, un bien material.",
                       "Precio: S/2.50 por unidad, acordado y registrado con boleta."],
                      "Los cuatro elementos están presentes: demandante, oferente, bien y precio; la boleta añade la regla del registro."),
        ejercicio_res(2, "Clasificar mercados según la competencia",
                      "Clasifica cada caso según la estructura de mercado: (a) los puestos de frutas del mercado central; (b) la telefonía móvil; (c) el agua potable de una ciudad; (d) las pollerías de la avenida principal.",
                      ["(a) Muchos puestos con producto parecido y precios comparables: competencia perfecta.",
                       "(b) Pocas empresas grandes con publicidad intensa: oligopolio.",
                       "(c) Un único proveedor regulado: monopolio.",
                       "(d) Muchas pollerías que diferencian sus menús: competencia monopolística."],
                      "(a) competencia perfecta; (b) oligopolio; (c) monopolio; (d) competencia monopolística."),
        ejercicio_res(3, "Clasificar operaciones por lo que se intercambia",
                      "Clasifica cada operación: (a) compra de pan; (b) contratación de un cocinero; (c) depósito a plazo fijo; (d) alquiler de un local; (e) corte de pelo; (f) compra de acciones en la Bolsa de Valores de Lima.",
                      ["(a) Mercado de bienes y servicios.",
                       "(b) Mercado de factores: trabajo.",
                       "(c) Mercado financiero.",
                       "(d) Mercado de factores: capital e inmuebles.",
                       "(e) Mercado de servicios.",
                       "(f) Mercado financiero."],
                      "(a) bienes y servicios; (b) y (d) factores de producción; (c) y (f) financiero; (e) servicios. La clasificación depende de qué se intercambia, no del tamaño de la operación."),
        ejercicio_res(4, "Razonar sobre precios parecidos y distintos",
                      "¿Por qué en el mercado de frutas los precios entre puestos son casi iguales y en la telefonía móvil cada empresa ofrece planes y promociones distintas?",
                      ["En las frutas hay muchos vendedores con el mismo producto: el comprador compara al instante y el puesto más caro pierde clientes.",
                       "En la telefonía hay pocas empresas (oligopolio) que además diferencian sus planes: minutos, datos, redes.",
                       "Por eso en la fruta el precio se «iguala» y en la telefonía se diferencian ofertas y promociones."],
                      "La estructura del mercado decide: producto homogéneo y muchos vendedores llevan a precios parecidos; pocos vendedores y producto diferenciado llevan a ofertas distintas."),
    ]
    sintesis = [
        "El mercado es el conjunto de compradores y vendedores que intercambian; no exige un edificio, exige intercambio.",
        "Sus elementos son los demandantes, los oferentes, el bien o servicio y el precio, unidos por los flujos de dinero y de bienes.",
        "Según lo que se intercambia, hay mercados de bienes y servicios, de factores de producción y financieros.",
        "Según la competencia, hay competencia perfecta, competencia monopolística, oligopolio y monopolio (con frecuencia regulado).",
        "Según el espacio, el mercado puede ser local, regional, nacional, internacional o virtual; Piura muestra ejemplos de todos.",
    ]
    glosario = [
        ("Mercado", "Conjunto de compradores y vendedores que intercambian un bien o servicio."),
        ("Demandante", "Persona, familia o empresa que desea comprar y tiene capacidad de pago."),
        ("Oferente", "Persona o empresa que ofrece un bien o servicio a la venta."),
        ("Bien", "Producto material que se intercambia: pan, limón, filigrana."),
        ("Servicio", "Actividad que atiende necesidades sin producir bienes materiales."),
        ("Precio", "Expresión monetaria del valor de un bien o servicio."),
        ("Dinero", "Medio de cambio aceptado por todos: moneda, billete, transferencia."),
        ("Mercado de bienes y servicios", "Mercado donde se compran productos y actividades de uso diario."),
        ("Mercado de factores", "Mercado donde se contratan el trabajo, la tierra y el capital."),
        ("Mercado financiero", "Mercado donde se intercambian depósitos, créditos, seguros y acciones."),
        ("Competencia perfecta", "Muchos vendedores con producto parecido y precios comparables."),
        ("Competencia monopolística", "Muchos vendedores que diferencian su producto y fijan su precio."),
        ("Oligopolio", "Pocas empresas grandes comparten el mercado."),
        ("Monopolio", "Un solo vendedor; con frecuencia es una concesión regulada por el Estado."),
        ("Mercado local", "Mercado del barrio, distrito o provincia."),
        ("Mercado internacional", "Intercambio de bienes y servicios con otros países."),
        ("Mercado virtual", "Mercado que opera por internet."),
        ("INDECOPI", "Entidad peruana que protege la libre competencia y a los consumidores."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre las fuerzas del mercado y la organización de la industria.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre mercados, precios y competencia.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de demanda y oferta y de estructuras de mercado.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos sobre el mercado y la competencia.",
        "INDECOPI. Material educativo sobre libre competencia y protección al consumidor (referencia institucional general).",
        "Banco Central de Reserva del Perú (BCRP). Publicaciones sobre el funcionamiento de la economía peruana (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("Desde la economía, el mercado es:", "solo la plaza central de la ciudad.",
     "un edificio administrado por el municipio.",
     "el conjunto de compradores y vendedores que intercambian un bien o servicio.",
     "un impuesto que cobra el gobierno.", "C"),
    ("Los elementos del mercado son:", "solo los vendedores y su mercadería.",
     "los demandantes, los oferentes, el bien o servicio y el precio.",
     "solo el dinero y los bancos.",
     "las aulas, los profesores y los estudiantes.", "B"),
    ("El demandante es quien:", "desea comprar un bien o servicio y tiene capacidad de pago.",
     "produce el bien para la venta.",
     "vigila las tarifas reguladas.",
     "cobra el sueldo del mes.", "A"),
    ("El oferente es quien:", "compara precios antes de comprar.",
     "solicita un crédito bancario.",
     "reclama en INDECOPI.",
     "ofrece un bien o servicio a la venta.", "D"),
    ("El precio es:", "el nombre del vendedor del puesto.",
     "la expresión monetaria del valor de un bien o servicio.",
     "el impuesto municipal de la feria.",
     "la cantidad de producto que queda al final del día.", "C"),
    ("Comprar frutas en el mercado central es una operación del mercado de:", "bienes y servicios.",
     "factores de producción.",
     "dinero internacional.",
     "ningún tipo de mercado.", "B"),
    ("La contratación de un mozo para un restaurante pertenece al mercado de:", "bienes de lujo.",
     "servicios de entretenimiento.",
     "monopolios regulados.",
     "factores de producción: el trabajo.", "D"),
    ("Un depósito a plazo fijo en un banco es una operación del mercado:", "financiero.",
     "de frutas y verduras.",
     "de factores de producción.",
     "virtual de segunda mano.", "A"),
    ("En el mercado central los precios entre puestos de un mismo producto casi no difieren. Ese mercado se acerca a:", "un monopolio.",
     "un oligopolio con marcas.",
     "la competencia perfecta.",
     "un mercado regulado por tarifas.", "C"),
    ("Las pollerías de una ciudad compiten con menús, sabores y ambiente distintos. Esa estructura es:", "competencia monopolística.",
     "competencia perfecta.",
     "monopolio estatal.",
     "oligopolio de dos empresas.", "B"),
    ("Que pocas empresas grandes compartan el mercado de telefonía móvil es un ejemplo de:", "competencia perfecta.",
     "monopolio único.",
     "mercado de factores.",
     "oligopolio.", "D"),
    ("El agua potable de una ciudad, atendida por un único proveedor regulado, es un ejemplo de:", "monopolio.",
     "competencia monopolística.",
     "mercado virtual.",
     "competencia perfecta.", "A"),
    ("La venta de mango piurano a mercados de Europa pertenece al mercado:", "local del distrito.",
     "internacional.",
     "financiero bursátil.",
     "de factores de producción.", "B"),
    ("INDECOPI protege la libre competencia y a:", "los bancos centrales extranjeros.",
     "las empresas que se ponen de acuerdo para subir precios.",
     "el consumidor.",
     "los monopolios sin regulación.", "C"),
]

def filas_b():
    return [
        ("El mercado exige siempre un lugar físico para funcionar.", "F"),
        ("Los demandantes y los oferentes son los dos actores principales del mercado.", "V"),
        ("El precio comunica información a compradores y vendedores.", "V"),
        ("La contratación de un trabajador es una operación del mercado de bienes y servicios.", "F"),
        ("La Bolsa de Valores de Lima es una referencia del mercado financiero peruano.", "V"),
        ("En la competencia perfecta cada vendedor cobra un precio totalmente distinto.", "F"),
        ("Un oligopolio se caracteriza por la presencia de muchos vendedores pequeños.", "F"),
        ("El mercado funciona mejor cuando los precios son claros y los compradores comparan.", "V"),
    ]

items_c = [
    "El conjunto de compradores y vendedores que intercambian un bien o servicio se llama " + LINEA() + ".",
    "Quien desea comprar un bien y tiene capacidad de pago es el " + LINEA() + ".",
    "Quien ofrece un bien o servicio a la venta es el " + LINEA() + ".",
    "La expresión monetaria del valor de un bien o servicio es el " + LINEA() + ".",
    "El mercado donde se contrata el trabajo se llama mercado de " + LINEA() + " de producción.",
    "El mercado donde se venden productos a otros países se llama mercado " + LINEA() + ".",
]

pares_d = [
    ("Demandante ( )", "A. Muchos vendedores con producto parecido y precios parecidos."),
    ("Oferente ( )", "B. Un solo vendedor, con frecuencia regulado."),
    ("Precio ( )", "C. Persona que desea comprar y puede pagar."),
    ("Monopolio ( )", "D. Pocas empresas grandes comparten el mercado."),
    ("Oligopolio ( )", "E. Persona o empresa que vende el bien o servicio."),
    ("Competencia perfecta ( )", "F. Expresión monetaria del valor."),
]

bloque_e = (
    "Tabla 1. Precio de un kilo de limón en cuatro puntos de venta de Piura (datos de estudio)",
    ["Punto de venta", "Producto", "Vendedores cercanos", "Precio (S/ por kg)"],
    [
        ("Mercado central", "Limón", "Más de 20 puestos", "4.50"),
        ("Feria dominical", "Limón", "12 puestos", "4.80"),
        ("Minimarket del barrio", "Limón", "2 tiendas", "5.50"),
        ("Venta virtual con reparto", "Limón", "Pedido a domicilio", "6.00"),
    ],
    [
        "¿En qué punto el precio es menor y cuántos vendedores hay en ese punto?",
        "¿Qué ocurre con el precio cuando disminuye el número de vendedores cercanos?",
        "¿Por qué el mercado central se parece a la competencia perfecta?",
        "Menciona una ventaja y una desventaja de comprar el limón por la venta virtual.",
    ])

items_f = [
    "(Identificar) Identifica los cuatro elementos del mercado en esta escena: la venta de tamales en la esquina de la casa de Rosa por la mañana, con boleta de S/2.50 por unidad.",
    "(Clasificar) Clasifica cada operación por lo que se intercambia: (a) compra de pan; (b) contratación de un cocinero; (c) depósito a plazo fijo; (d) alquiler de un local; (e) corte de pelo; (f) compra de acciones en la Bolsa de Valores de Lima.",
    "(Caso) La familia de Rosa compara el precio del limón en el mercado central, la feria dominical y el minimarket, y decide comprar en el mercado central. Explica qué información usó, qué elemento del mercado facilitó su decisión y qué podría hacer el vendedor más caro para competir.",
    "(Razonar) ¿Por qué las empresas de un oligopolio gastan tanto en publicidad si ya son pocas y grandes?",
    "(Diferenciar) Diferencia el mercado local y el mercado internacional con un ejemplo de Piura de cada uno.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre por qué la libre competencia y la información de precios benefician a los compradores.",
]

just_b = {
    1: ("F", "El mercado es intercambio, no edificio. Corrección: también funciona por teléfono e internet, sin lugar físico."),
    2: ("V", "Demandantes y oferentes son los actores que intercambian en todo mercado."),
    3: ("V", "El precio señala escasez o abundancia y guía las decisiones de ambas partes."),
    4: ("F", "El trabajo se contrata en otro mercado. Corrección: pertenece al mercado de factores de producción."),
    5: ("V", "La Bolsa de Valores de Lima organiza la compra y venta de acciones y valores."),
    6: ("F", "Con producto parecido y muchos puestos, los precios se igualan. Corrección: los precios son parecidos entre puestos."),
    7: ("F", "El oligopolio tiene pocos vendedores. Corrección: pocas empresas grandes comparten el mercado."),
    8: ("V", "La comparación de precios permite decidir mejor y presiona a los vendedores a ofrecer valor."),
}

just_c = [
    ("mercado", "Definición central del tema."),
    ("demandante", "Quien compra y puede pagar."),
    ("oferente", "Quien vende el bien o servicio."),
    ("precio", "Expresión monetaria del valor."),
    ("factores", "Mercado de factores: trabajo, tierra, capital."),
    ("internacional", "Venta de productos a otros países."),
]

d_resp = ("1-C; 2-E; 3-F; 4-B; 5-D; 6-A",
          "Clave completa: demandante (C), oferente (E), precio (F), monopolio (B), oligopolio (D), competencia perfecta (A). Cada letra se usa una sola vez.")

just_e = {
    1: ("El mercado central: S/4.50 el kilo, con más de 20 puestos cercanos.",
        "La tabla muestra el menor precio donde hay más vendedores: la comparación presiona los precios a la baja."),
    2: ("El precio sube: de S/4.50 con más de 20 puestos a S/6.00 en la venta virtual.",
        "A medida que disminuyen los vendedores cercanos, la tabla registra precios mayores: menos comparación, más margen."),
    3: ("Porque hay muchos vendedores con el mismo producto y precios parecidos.",
        "Los cuatro requisitos de la competencia perfecta aparecen en la primera fila: muchos oferentes, producto homogéneo y precios comparables."),
    4: ("Ventaja: llega a domicilio; desventaja: es el precio más alto de la tabla.",
        "Se admite cualquier pareja equivalente: comodidad y alcance frente a precio mayor y costo de reparto."),
}

just_f = {
    1: ("Demandante: Rosa y los compradores de la esquina; oferente: la señora que vende; bien: el tamal; precio: S/2.50 por unidad.",
        "La boleta añade la regla del registro; la escena reúne los cuatro elementos del mercado estudiados en la separata."),
    2: ("Respuesta esperada",
        "(a) bienes y servicios; (b) factores de producción (trabajo); (c) financiero; (d) factores de producción (capital e inmuebles); (e) servicios; (f) financiero. Se admite clasificar (e) dentro de bienes y servicios."),
    3: ("Respuesta esperada",
        "La familia usó información de precios (comparar). El elemento que facilitó la decisión fue el precio, que comunica y permite comparar entre oferentes. El vendedor más caro podría diferenciar su producto (mejor calidad, atención, tamaños) o ajustar su precio hacia el del mercado para competir."),
    4: ("Respuesta esperada",
        "Como son pocas y sus productos se parecen, la publicidad busca diferenciarse y ganar clientes de las demás: cada empresa vigila las ofertas de sus rivales y compite por la preferencia del consumidor, aunque el mercado tenga pocos oferentes."),
    5: ("Respuesta esperada",
        "Local: la feria dominical del distrito o el mercado central, donde compran los vecinos. Internacional: la agroexportación de mango y banano piuranos que se vende a otros continentes. La diferencia está en el alcance geográfico y en las exigencias de calidad y transporte."),
    6: ("Respuesta esperada",
        "Con libre competencia, muchos vendedores comparan precios y buscan diferenciarse; el comprador que informa y compara obtiene mejores precios y calidad. La información pública de precios y la vigilancia de INDECOPI contra acuerdos entre empresas protegen ese beneficio. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (definición del mercado y sus elementos, clasificación según lo que se intercambia, según la competencia y según el espacio, y análisis de casos peruanos y piuranos) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los ejemplos (mercado central, pollerías, telefonía, agua potable, agroexportación, Catacaos) son referencias de estudio para la clase, no estadísticas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: reducir el mercado a un lugar físico, intercambiar los papeles del demandante y del oferente, confundir el oligopolio con el monopolio, olvidar que el trabajo se contrata en el mercado de factores y creer que INDECOPI fija los precios (no los fija: protege la competencia y al consumidor).")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
