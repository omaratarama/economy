#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 07 de 2.º de secundaria — Oferta: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "07"
NOMBRE = "Oferta"
CARPETA = "07_OFERTA"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La curva de oferta del limón (datos de estudio).</strong> El eje vertical registra el precio (S/ por kg) y el horizontal la cantidad ofrecida por semana (kg) en un mercado: a cada precio mayor corresponden más kilos en las casetas, por eso la curva sube de izquierda a derecha. Esquema didáctico elaborado para la clase; no es estadística oficial.</figcaption>
      <svg width="700" height="360" viewBox="0 0 700 360" role="img" aria-label="Curva de oferta del limón">
        <defs>
          <marker id="m07a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="90" y1="300" x2="620" y2="300" stroke="#20242c" stroke-width="1.8" marker-end="url(#m07a)"/>
        <line x1="90" y1="300" x2="90" y2="50" stroke="#20242c" stroke-width="1.8" marker-end="url(#m07a)"/>
        <text x="612" y="322" text-anchor="end" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Cantidad ofrecida por semana (kg)</text>
        <text x="80" y="40" text-anchor="end" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Precio (S/ por kg)</text>
        <line x1="86" y1="250" x2="94" y2="250" stroke="#20242c" stroke-width="1.4"/>
        <text x="80" y="254" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2.00</text>
        <line x1="86" y1="190" x2="94" y2="190" stroke="#20242c" stroke-width="1.4"/>
        <text x="80" y="194" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2.50</text>
        <line x1="86" y1="130" x2="94" y2="130" stroke="#20242c" stroke-width="1.4"/>
        <text x="80" y="134" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">3.00</text>
        <line x1="86" y1="70" x2="94" y2="70" stroke="#20242c" stroke-width="1.4"/>
        <text x="80" y="74" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">3.50</text>
        <line x1="180" y1="296" x2="180" y2="304" stroke="#20242c" stroke-width="1.4"/>
        <text x="180" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">50</text>
        <line x1="300" y1="296" x2="300" y2="304" stroke="#20242c" stroke-width="1.4"/>
        <text x="300" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">80</text>
        <line x1="420" y1="296" x2="420" y2="304" stroke="#20242c" stroke-width="1.4"/>
        <text x="420" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">110</text>
        <line x1="540" y1="296" x2="540" y2="304" stroke="#20242c" stroke-width="1.4"/>
        <text x="540" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">140</text>
        <line x1="90" y1="250" x2="180" y2="250" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="180" y1="250" x2="180" y2="300" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="90" y1="190" x2="300" y2="190" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="300" y1="190" x2="300" y2="300" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="90" y1="130" x2="420" y2="130" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="420" y1="130" x2="420" y2="300" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="90" y1="70" x2="540" y2="70" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="540" y1="70" x2="540" y2="300" stroke="#7a1e1e" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="180" y1="250" x2="540" y2="70" stroke="#1f3a5f" stroke-width="2.4" marker-end="url(#m07a)"/>
        <circle cx="180" cy="250" r="4.5" fill="#1f3a5f"/>
        <circle cx="300" cy="190" r="4.5" fill="#1f3a5f"/>
        <circle cx="420" cy="130" r="4.5" fill="#1f3a5f"/>
        <circle cx="540" cy="70" r="4.5" fill="#1f3a5f"/>
        <text x="470" y="96" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">O (oferta)</text>
        <text x="600" y="150" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">a mayor precio,</text>
        <text x="600" y="166" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">más cantidad ofrecida</text>
        <text x="350" y="344" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: la curva de oferta sube de izquierda a derecha.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El desplazamiento de la curva de oferta (datos de estudio).</strong> La curva O0 es la situación normal. O1 se dibuja a la derecha cuando un factor distinto del precio mejora la oferta (costos menores, mejor tecnología, buen clima, más vendedores): a cada precio se ofrece más. O2 se dibuja a la izquierda cuando el factor perjudica la oferta (sequía, costos altos): a cada precio se ofrece menos. El precio propio no mueve la curva: solo desliza sobre ella. Esquema didáctico elaborado para la clase; no es estadística oficial.</figcaption>
      <svg width="700" height="360" viewBox="0 0 700 360" role="img" aria-label="Desplazamiento de la curva de oferta">
        <defs>
          <marker id="m07b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="90" y1="300" x2="620" y2="300" stroke="#20242c" stroke-width="1.8" marker-end="url(#m07b)"/>
        <line x1="90" y1="300" x2="90" y2="50" stroke="#20242c" stroke-width="1.8" marker-end="url(#m07b)"/>
        <text x="612" y="322" text-anchor="end" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Cantidad ofrecida</text>
        <text x="80" y="40" text-anchor="end" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Precio</text>
        <line x1="260" y1="230" x2="560" y2="90" stroke="#1f3a5f" stroke-width="2.4"/>
        <text x="560" y="78" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">O0</text>
        <line x1="160" y1="230" x2="460" y2="90" stroke="#3c6e3c" stroke-width="2.2"/>
        <text x="460" y="78" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">O1</text>
        <line x1="360" y1="230" x2="660" y2="90" stroke="#8a5a13" stroke-width="2.2"/>
        <text x="655" y="78" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">O2</text>
        <line x1="300" y1="300" x2="300" y2="228" stroke="#4a5361" stroke-width="1.2" stroke-dasharray="4 3"/>
        <line x1="300" y1="228" x2="470" y2="150" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m07b)"/>
        <line x1="300" y1="228" x2="395" y2="186" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m07b)"/>
        <text x="475" y="140" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">a la derecha: se ofrece más</text>
        <text x="398" y="176" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">a la izquierda: se ofrece menos</text>
        <text x="350" y="344" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Cambia el precio: movimiento sobre la curva. Cambia otro factor: la curva se desplaza.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema 06 estudió la demanda, el lado de los compradores del mercado. Ahora corresponde mirar la otra acera: los vendedores y los productores, que cada mañana cargan cajas de fruta, arroz, pescado o mercadería y deciden cuánto llevar a la feria según el precio que esperan recibir. Esa cantidad, a cada precio, se llama <strong>oferta</strong>, y es la segunda fuerza que fija el precio de casi todo lo que se vende en Piura y en el Perú.",
        "La oferta está en la vida diaria: el agricultor de mango de Chulucanas cosecha más cuando el precio de la campaña acompaña; la pescadería ofrece más pescado los días en que las embarcaciones regresan llenas; y cuando el clima daña los cultivos, las casetas del mercado central amanecen con menos productos, aunque los compradores se multipliquen. Comprender la oferta explica por qué hay temporadas de abundancia y temporadas en que casi todo sube.",
    ]
    proposito = [
        "Explicar qué es la oferta y en qué consiste la ley de la oferta.",
        "Construir y leer la tabla y la curva de oferta, aplicando el supuesto ceteris paribus.",
        "Distinguir el movimiento a lo largo de la curva del desplazamiento de la curva.",
        "Identificar los determinantes de la oferta y reconocerlos en mercados del Perú y de Piura.",
    ]
    desarrollo = [
        ("3.1 La oferta: el lado de los vendedores", [
            "La <strong>oferta</strong> es la cantidad de un bien o servicio que los vendedores están dispuestos y en capacidad de ofrecer a los distintos precios, durante un periodo determinado. Como en la demanda, importan las dos palabras: <strong>dispuestos</strong> (quieren vender al precio que ofrece el mercado) y <strong>en capacidad</strong> (tienen el producto, la cosecha o la mercadería disponible). Un agricultor puede querer vender mil kilos de limón, pero si su parcela solo produce trescientos, su oferta no llega a mil.",
            "La oferta puede referirse a un solo vendedor (<strong>oferta individual</strong>) o a la suma de las ofertas de todos los vendedores del mercado (<strong>oferta de mercado</strong>). El total de kilos de limón que aparecen cada mañana en el mercado central es la oferta de mercado: la suma de lo que cada productor y cada casetero trae.",
        ]),
        ("3.2 La ley de la oferta: precio y cantidad van en el mismo sentido", [
            "La <strong>ley de la oferta</strong> establece una relación <strong>directa</strong> entre el precio y la cantidad ofrecida: a mayor precio, mayor cantidad ofrecida; a menor precio, menor cantidad ofrecida. La explicación es de puro sentido comercial: cuando el precio mejora, vender cada unidad deja más margen para cubrir costos y obtener ganancia, así que conviene traer más mercadería, cosechar más intensivamente o dedicar más horas al negocio. Cuando el precio cae, el margen se estrecha y algunos vendedores reducen lo que traen o cambian de producto.",
            "Conviene comparar con la ley de la demanda (tema 06): allí la relación era <strong>inversa</strong>, porque el comprador que ve un precio alto se retira; aquí es <strong>directa</strong>, porque el vendedor que ve un precio alto se anima. Las dos leyes se mueven en direcciones opuestas ante el mismo precio, y de ese encuentro nace el equilibrio, que se estudiará en el tema 08.",
        ]),
        ("3.3 La tabla y la curva de oferta", [
            "La forma más ordenada de presentar una oferta es la <strong>tabla de oferta</strong>: para cada precio, la cantidad que los vendedores ofrecerían. La Figura 1 muestra una tabla de estudio del limón: a S/2.00 se ofrecen 50 kg por semana; a S/2.50, 80 kg; a S/3.00, 110 kg; y a S/3.50, 140 kg. Al trasladar esos pares al gráfico —precio en el eje vertical, cantidad en el horizontal, la misma convención de la demanda— los puntos se ordenan en una línea que sube de izquierda a derecha: la <strong>curva de oferta</strong>.",
            "La curva se construye bajo el supuesto de <strong>ceteris paribus</strong>: «lo demás constante». Se asume que los costos, la tecnología, el clima, el número de vendedores y las expectativas no cambian mientras se mueve el precio. Si uno de esos factores cambia, ya no estamos sobre la misma curva: eso es lo que estudia el apartado siguiente.",
        ]),
        ("3.4 Movimiento a lo largo de la curva y desplazamiento de la curva", [
            "Cuando lo único que cambia es el <strong>precio del producto</strong>, la respuesta de los vendedores se dibuja como un <strong>movimiento a lo largo de la curva</strong>: el precio sube, se sube por la curva y se ofrece más; el precio baja, se baja por la curva y se ofrece menos. La curva no cambia de lugar, porque sigue describiendo el mismo plan de venta.",
            "Cuando cambia un <strong>factor distinto del precio</strong> —los costos de producción, la tecnología, el clima, el número de vendedores o las expectativas— la curva entera se <strong>desplaza</strong>. Si el factor ayuda al vendedor (costos menores, riego nuevo, mejor fertilizante, más puestos en la feria), la curva se mueve a la <strong>derecha</strong>: a cada precio se ofrece más cantidad. Si el factor perjudica (sequía, helada, costos que suben, vendedores que se retiran), la curva se mueve a la <strong>izquierda</strong>: a cada precio se ofrece menos. La Figura 2 muestra los dos desplazamientos.",
        ]),
        ("3.5 La oferta en el Perú y en Piura", [
            "En el Perú, buena parte de la oferta agrícola y pesquera depende del <strong>clima</strong> y de la <strong>temporada</strong>: el mango de Piura tiene campaña entre los primeros meses del año; el pescado depende del mar y de fenómenos como El Niño; y los productos de la sierra responden a sus épocas de cosecha. Por eso los precios de estos bienes suben y bajan a lo largo del año aun cuando el gusto de los compradores no cambia: es la oferta la que se mueve.",
            "En Piura la observación es directa: en campaña de mango abundan los camiones y el precio por kilo baja; fuera de campaña, el mango escasea y se encarece. En el mercado central, una lluvia fuerte que daña las chacras del Bajo Piura reduce la oferta de limón la semana siguiente y el precio sube. Y cuando una feria nueva abre con diez puestos más, la oferta del barrio crece: el vendedor sabe que debe competir con más vecinos que traen lo mismo.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. La ley de la demanda frente a la ley de la oferta",
        ["Aspecto", "Demanda (tema 06)", "Oferta (este tema)"],
        [22, 39, 39],
        [
            ("Quién actúa", "Los compradores.", "Los vendedores y productores."),
            ("Relación con el precio", "Inversa: a mayor precio, menos cantidad demandada.", "Directa: a mayor precio, más cantidad ofrecida."),
            ("Pendiente de la curva", "Baja de izquierda a derecha.", "Sube de izquierda a derecha."),
            ("Ejemplo en Piura", "El comprador deja de llevar limón si sube de precio.", "El casetero trae más limones si el precio mejora."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Los determinantes de la oferta",
            ["Determinante", "Cómo mueve la oferta", "Ejemplo"],
            [24, 38, 38],
            [
                ("Costo de producción", "Costos menores desplazan la curva a la derecha; costos mayores, a la izquierda.", "El fertilizante baja de precio: el agricultor se anima a cosechar más."),
                ("Tecnología", "Mejoras de técnica o riego aumentan la oferta a cada precio.", "Riego tecnificado en el Valle de San Lorenzo."),
                ("Clima y fenómenos naturales", "Buen clima amplía la oferta; sequía o helada la reducen.", "Una lluvia fuerte daña las chacras del Bajo Piura."),
                ("Número de vendedores", "Más vendedores desplazan la oferta a la derecha; menos, a la izquierda.", "Una feria nueva abre con diez puestos de fruta."),
                ("Expectativas del productor", "Si se espera mejor precio mañana, hoy se vende menos.", "El casetero guarda arroz esperando una suba."),
            ]),
        (
            "Cuadro comparativo 3. Movimiento a lo largo de la curva frente a desplazamiento",
            ["Criterio", "Movimiento a lo largo de la curva", "Desplazamiento de la curva"],
            [22, 39, 39],
            [
                ("Causa", "Cambia solo el precio del producto.", "Cambia otro factor: costos, clima, tecnología, número de vendedores, expectativas."),
                ("Qué se dibuja", "Se sube o se baja por la misma curva.", "La curva entera pasa a una nueva posición (derecha o izquierda)."),
                ("Ejemplo", "El precio del limón sube de S/2.50 a S/3.00: se ofrecen más kilos.", "La sequía reduce la cosecha: a cada precio se ofrece menos."),
            ]),
        (
            "Cuadro comparativo 4. La oferta en mercados de Piura (datos de estudio)",
            ["Producto", "Lo ofrecen", "Factor que mueve su oferta"],
            [26, 26, 48],
            [
                ("Limón del mercado central", "Caseteros y chacras del Bajo Piura", "Lluvias y heladas que afectan la cosecha semanal"),
                ("Mango de Chulucanas", "Agricultores de la campaña", "Temporada del año: abundante en campaña, escaso fuera de ella"),
                ("Pescado de Paita", "Embarcaciones y pescaderías", "Mar y condiciones de pesca del día"),
                ("Fruta de feria del barrio", "Puestos del mercado", "Número de puestos que abren cada semana"),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: el cuadro 4 muestra que, en los mercados frescos de Piura, la oferta cambia con frecuencia sin que los gustos del comprador cambien. El limón responde al clima de la semana; el mango, a la temporada; el pescado, al mar del día. Cuando la oferta se reduce, el producto escasea en las casetas y el precio tiende a subir; cuando la oferta se amplía, hay abundancia y el precio tiende a bajar. Ese vaivén, que toda familia piurana conoce al comprar la canasta de la semana, es la otra cara de la ley de la oferta.",
    ]
    peru = [
        "En el Perú, la oferta agrícola y pesquera alimenta uno de los mercados más dinámicos del país: miles de productores pequeños llevan cada semana su cosecha a los mercados de abastos de las ciudades. El Estado acompaña esta oferta con información y apoyo técnico: el Ministerio de Desarrollo Agrario y Riego orienta a los agricultores, y las campañas de sanidad vegetal protegen las cosechas de plagas que podrían reducir la oferta de todo un valle. Conocer los determinantes de la oferta ayuda a entender las campañas oficiales: cuando se combate una plaga o se instala riego tecnificado, lo que se busca es que la curva de oferta se desplace a la derecha, para que haya más alimento a cada precio.",
    ]
    piura = [
        "Piura permite estudiar la oferta como ningún otro departamento: la campaña del mango de Chulucanas es un caso escolar perfecto de oferta estacional —abunda y abarata en temporada, escasea y encarece fuera de ella—; el limón del Bajo Piura muestra cómo una sola lluvia fuerte desplaza la curva a la izquierda y sube el precio de la semana; y el desembarque en Paita muestra una oferta que se renueva cada día según el mar. El ejercicio del estudiante es simple y revelador: elegir un producto, preguntar en la feria cuánto trae cada vendedor y a qué precio, y anotar cómo cambia entre una semana y la siguiente.",
    ]
    ejercicios = [
        ejercicio_res(1, "Leer la tabla y la curva de oferta",
                      "Con la tabla de la Figura 1, responde: (a) ¿cuántos kilos de limón se ofrecen a S/2.50?, (b) ¿qué pasa con la cantidad ofrecida cuando el precio pasa de S/3.00 a S/3.50?",
                      ["(a) Según la tabla de estudio, a S/2.50 se ofrecen 80 kg por semana.",
                       "(b) Al pasar de S/3.00 (110 kg) a S/3.50 (140 kg), la cantidad ofrecida crece en 30 kg.",
                       "El movimiento es a lo largo de la curva: sube el precio y se ofrece más."],
                      "(a) 80 kg; (b) la cantidad ofrecida aumenta de 110 a 140 kg: relación directa precio–cantidad."),
        ejercicio_res(2, "Explicar la ley de la oferta",
                      "El precio del mango en campaña sube frente a la semana anterior. ¿Por qué el agricultor de Chulucanas decide llevar más cajas a la feria?",
                      ["A mayor precio, vender cada caja deja más margen después de cubrir los costos.",
                       "El margen mejorado convierte la cosecha en ganancia: conviene cosechar y transportar más.",
                       "La relación directa precio–cantidad es precisamente la ley de la oferta."],
                      "Porque el precio mayor mejora el margen: la ley de la oferta establece que a mayor precio se ofrece más cantidad."),
        ejercicio_res(3, "Movimiento o desplazamiento",
                      "Clasifica: (a) el precio del limón sube y el casetero trae más; (b) el fertilizante baja de precio; (c) una helada daña los cultivos de la sierra.",
                      ["(a) Movimiento a lo largo de la curva: la causa es el precio propio.",
                       "(b) Desplazamiento a la derecha: costos menores aumentan la oferta a cada precio.",
                       "(c) Desplazamiento a la izquierda: el clima reduce la oferta a cada precio."],
                      "(a) movimiento; (b) desplazamiento a la derecha; (c) desplazamiento a la izquierda."),
        ejercicio_res(4, "El caso de la lluvia",
                      "Una lluvia fuerte daña las chacras de limón del Bajo Piura. ¿Qué ocurre con la oferta y qué se espera del precio en el mercado central la semana siguiente?",
                      ["La cosecha dañada reduce la cantidad disponible: la curva se desplaza a la izquierda.",
                       "A cada precio se ofrecerán menos kilos que antes.",
                       "Con menos oferta, el precio tiende a subir hasta que la demanda y la oferta se vuelvan a encontrar."],
                      "Desplazamiento a la izquierda de la oferta: menos cantidad a cada precio y un precio que tiende a subir."),
    ]
    sintesis = [
        "La oferta es la cantidad que los vendedores están dispuestos y en capacidad de ofrecer a los distintos precios durante un periodo.",
        "La ley de la oferta es una relación directa: a mayor precio, mayor cantidad ofrecida; a menor precio, menor cantidad ofrecida.",
        "La curva de oferta sube de izquierda a derecha y se construye con el supuesto ceteris paribus.",
        "El cambio del precio propio genera un movimiento a lo largo de la curva; el cambio de otro factor desplaza la curva a la derecha (más oferta) o a la izquierda (menos oferta).",
        "Los determinantes principales son los costos, la tecnología, el clima, el número de vendedores y las expectativas; en Piura se observan en el mango de Chulucanas, el limón del Bajo Piura y el pescado de Paita.",
    ]
    glosario = [
        ("Oferta", "Cantidad que los vendedores están dispuestos y en capacidad de ofrecer a los distintos precios."),
        ("Cantidad ofrecida", "Los kilos o unidades que se ofrecen a un precio determinado."),
        ("Ley de la oferta", "Relación directa entre el precio y la cantidad ofrecida."),
        ("Tabla de oferta", "Lista ordenada de precios y cantidades ofrecidas."),
        ("Curva de oferta", "Gráfico de la tabla de oferta: sube de izquierda a derecha."),
        ("Ceteris paribus", "Supuesto de mantener constantes los demás factores mientras se mueve el precio."),
        ("Movimiento a lo largo de la curva", "Cambio de cantidad ofrecida causado solo por el cambio del precio."),
        ("Desplazamiento de la curva", "Nueva posición de la curva causada por un factor distinto del precio."),
        ("Determinantes de la oferta", "Factores que la mueven: costos, tecnología, clima, número de vendedores, expectativas."),
        ("Costo de producción", "Lo que el productor gasta para obtener el bien: insumos, transporte, trabajo."),
        ("Tecnología", "Métodos y equipos que hacen más productiva la producción."),
        ("Oferta individual", "La oferta de un solo vendedor o productor."),
        ("Oferta de mercado", "Suma de las ofertas individuales de todos los vendedores del mercado."),
        ("Oferta agrícola", "La que proviene de la cosecha: depende de clima y temporada."),
        ("Temporada de cosecha", "Periodo del año en que un producto abunda y su oferta se amplía."),
        ("Expectativas del productor", "Lo que el vendedor supone que hará el precio en el futuro."),
        ("Productor", "Quien elabora u obtiene el bien que luego se ofrece al mercado."),
        ("Escasez", "Situación en la que la oferta disponible no alcanza para los compradores al precio vigente."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre la oferta, su ley y sus determinantes.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre oferta, demanda y mercados.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de oferta y elasticidad.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de oferta y demanda de mercado.",
        "Ministerio de Desarrollo Agrario y Riego del Perú. Información sobre campañas agrícolas y sanidad vegetal (referencia institucional general).",
        "Instituto Nacional de Estadística e Informática (INEI). Estadísticas de producción agrícola y pesquera (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 4/B: 3/C: 4/D: 3)
# =====================================================================
CUE_A = [
    ("La oferta es:", "lo que los compradores desean comprar al mejor precio.",
     "la cantidad que los vendedores están dispuestos y en capacidad de ofrecer a los distintos precios.",
     "el dinero que el productor gasta para producir.",
     "el acuerdo entre vendedores para fijar precios.", "B"),
    ("La ley de la oferta establece una relación:", "directa: a mayor precio, mayor cantidad ofrecida.",
     "inversa: a mayor precio, menor cantidad ofrecida.",
     "nula: el precio no afecta a la cantidad ofrecida.",
     "de igualdad entre compradores y vendedores.", "A"),
    ("La curva de oferta, con precio en el eje vertical y cantidad en el horizontal:", "baja de izquierda a derecha.",
     "es una línea horizontal.",
     "sube de izquierda a derecha.",
     "se dibuja en forma de círculo.", "C"),
    ("La curva de oferta se construye bajo el supuesto de:", "competencia desleal.",
     "precios regulados.",
     "ceteris paribus: los demás factores constantes.",
     "abundancia ilimitada del producto.", "C"),
    ("Cuando cambia solo el precio del producto, la respuesta del vendedor se dibuja como:", "un movimiento a lo largo de la misma curva.",
     "un desplazamiento de la curva a la derecha.",
     "un desplazamiento de la curva a la izquierda.",
     "la desaparición de la curva.", "A"),
    ("Un desplazamiento de la curva de oferta a la derecha significa que:", "el producto desaparece del mercado.",
     "el precio del producto bajó.",
     "los vendedores se retiran del mercado.",
     "a cada precio se ofrece más cantidad que antes.", "D"),
    ("Si el costo de producción baja, la curva de oferta:", "se desplaza a la derecha: se ofrece más a cada precio.",
     "se desplaza a la izquierda: se ofrece menos.",
     "se mantiene sin cambio alguno.",
     "cambia de eje.", "B"),
    ("Una sequía o helada que daña la cosecha de un valle:", "desplaza la oferta a la izquierda: a cada precio se ofrece menos.",
     "desplaza la oferta a la derecha.",
     "no afecta a la oferta agrícola.",
     "solo afecta a la demanda.", "D"),
    ("La oferta de mercado se obtiene:", "sumando las ofertas individuales de todos los vendedores del mercado.",
     "restando la demanda a la producción.",
     "pidiendo el dato a la municipalidad.",
     "dividiendo el precio entre la cantidad.", "A"),
    ("La adopción de una mejor tecnología de riego en un valle:", "reduce la oferta de sus productos.",
     "amplía la oferta: se produce más a cada precio.",
     "elimina la curva de oferta.",
     "solo afecta a los compradores.", "B"),
    ("Si un casetero espera que mañana el arroz suba de precio, hoy:", "venderá más de lo habitual.",
     "cambiará de producto de inmediato.",
     "podría vender menos hoy y guardar su mercadería.",
     "bajará su precio para vender doble.", "C"),
    ("Cuando una feria nueva abre con diez puestos más de fruta, la oferta del barrio:", "se reduce porque hay más competidores.",
     "no cambia.",
     "desaparece.",
     "se amplía: hay más vendedores ofreciendo.", "D"),
    ("Con la tabla de estudio del limón (S/2.00 → 50 kg; S/3.00 → 110 kg), al subir el precio de S/2.00 a S/3.00 la cantidad ofrecida:", "se mantiene en 50 kg.",
     "baja a 30 kg.",
     "aumenta de 50 a 110 kg.",
     "no se puede saber.", "C"),
    ("La campaña del mango de Chulucanas muestra una oferta:", "constante durante el año entero.",
     "estacional: abunda en temporada y escasea fuera de ella.",
     "regulada por una tarifa fija.",
     "ajena al clima y al calendario agrícola.", "A"),
]

def filas_b():
    return [
        ("La ley de la oferta establece una relación directa entre el precio y la cantidad ofrecida.", "V"),
        ("La curva de oferta baja de izquierda a derecha, igual que la de demanda.", "F"),
        ("Un aumento del precio del producto genera un movimiento a lo largo de la curva de oferta.", "V"),
        ("La baja de los costos de producción desplaza la curva de oferta a la izquierda.", "F"),
        ("El clima puede mover la oferta agrícola aunque el precio no haya cambiado.", "V"),
        ("La oferta de mercado se obtiene sumando las ofertas individuales.", "V"),
        ("Cuando cambia el precio, la curva de oferta se desplaza a una nueva posición.", "F"),
        ("A mayor precio conviene ofrecer más mercadería porque el margen mejora.", "V"),
    ]

items_c = [
    "La cantidad que los vendedores están dispuestos y en capacidad de ofrecer a los distintos precios se llama " + LINEA() + ".",
    "La ley de la oferta es una relación " + LINEA() + " entre el precio y la cantidad ofrecida.",
    "La curva de oferta sube de izquierda a " + LINEA() + ".",
    "Cuando cambia el costo de producción, la curva de oferta se " + LINEA() + ".",
    "La suma de las ofertas individuales forma la oferta de " + LINEA() + ".",
    "En Piura, la oferta de mango depende de la " + LINEA() + " de la campaña agrícola.",
]

pares_d = [
    ("Ley de la oferta ( )", "A. A cada precio se ofrece más cantidad."),
    ("Curva de oferta ( )", "B. Menos cantidad a cada precio: sequía o helada."),
    ("Desplazamiento a la derecha ( )", "C. Relación directa entre precio y cantidad ofrecida."),
    ("Desplazamiento a la izquierda ( )", "D. Suma de las ofertas individuales."),
    ("Ceteris paribus ( )", "E. Gráfico que sube de izquierda a derecha."),
    ("Oferta de mercado ( )", "F. Los demás factores se mantienen constantes."),
]

bloque_e = (
    "Tabla 1. Oferta semanal de limón en un mercado (datos de estudio)",
    ["Precio (S/ por kg)", "Cantidad ofrecida (kg por semana)", "Observación en las casetas"],
    [
        ("2.00", "50", "Pocas cajas: el margen es estrecho"),
        ("2.50", "80", "Se animan a traer más cajas"),
        ("3.00", "110", "Buen precio: se ofrece con holgura"),
        ("3.50", "140", "El mejor precio: casetas llenas"),
    ],
    [
        "¿Qué relación entre el precio y la cantidad ofrecida muestran los datos?",
        "¿Cómo se llama el cambio cuando el precio pasa de S/2.50 a S/3.00 y la cantidad ofrecida crece de 80 a 110 kg?",
        "Si una lluvia daña las chacras y a cada precio se ofrecen 20 kg menos, ¿cómo se dibuja ese cambio?",
        "¿Por qué a S/3.50 las casetas amanecen llenas según la ley de la oferta?",
    ])

items_f = [
    "(Leer) Con la Tabla 1, indica la cantidad ofrecida a S/2.00 y explica por qué crece cuando el precio sube.",
    "(Clasificar) Clasifica como movimiento o desplazamiento: (a) el precio del mango sube y se traen más cajas; (b) el fertilizante baja de precio; (c) una helada daña la cosecha; (d) el precio del limón baja y se traen menos cajas.",
    "(Caso) En el barrio abre una feria nueva con diez puestos de fruta que compiten con los cinco de la feria antigua. ¿Qué ocurre con la oferta del barrio?, ¿cómo se espera que reaccionen los precios?, ¿quién gana con el cambio?",
    "(Razonar) ¿Por qué el agricultor trae más producto cuando el precio sube, aunque el trabajo de cosecha sea el mismo?",
    "(Diferenciar) Diferencia la ley de la demanda y la ley de la oferta por la relación con el precio, la pendiente de la curva y un ejemplo piurano de cada una.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre los determinantes de la oferta en los mercados frescos de Piura.",
]

just_b = {
    1: ("V", "Es la definición de la ley de la oferta: relación directa precio–cantidad."),
    2: ("F", "Es al revés. Corrección: la curva de oferta sube de izquierda a derecha; la de demanda baja."),
    3: ("V", "El cambio del precio propio se dibuja subiendo o bajando por la misma curva."),
    4: ("F", "Costos menores amplían la oferta. Corrección: la curva se desplaza a la derecha."),
    5: ("V", "El clima es un determinante: mueve la curva sin cambio previo del precio."),
    6: ("V", "La oferta de mercado suma lo que cada vendedor o productor ofrece."),
    7: ("F", "El precio propio genera movimiento. Corrección: la curva solo se desplaza con otros factores."),
    8: ("V", "Mayor precio, mayor margen: por eso conviene traer más mercadería."),
}

just_c = [
    ("oferta", "Concepto central del tema."),
    ("directa", "A mayor precio, mayor cantidad ofrecida."),
    ("derecha", "La curva de oferta es ascendente."),
    ("desplaza", "Un factor distinto del precio mueve la curva entera."),
    ("mercado", "Suma de las ofertas individuales."),
    ("temporada", "La campaña agrícola marca la abundancia del mango."),
]

d_resp = ("1-C; 2-E; 3-A; 4-B; 5-F; 6-D",
          "Clave completa: ley de la oferta (C), curva de oferta (E), desplazamiento a la derecha (A), desplazamiento a la izquierda (B), ceteris paribus (F), oferta de mercado (D). Cada letra se usa una sola vez.")

just_e = {
    1: ("Una relación directa: a mayor precio, mayor cantidad ofrecida.",
        "De S/2.00 a S/3.50 la cantidad pasa de 50 a 140 kg: los datos cumplen la ley de la oferta."),
    2: ("Un movimiento a lo largo de la curva de oferta.",
        "La causa es el cambio del precio propio, así que se sube por la misma curva; la curva no se desplaza."),
    3: ("Como un desplazamiento de la curva a la izquierda.",
        "La causa es el clima, no el precio: a cada precio se ofrecen 20 kg menos y la curva pasa a una nueva posición."),
    4: ("Porque el precio mayor mejora el margen de cada caja vendida.",
        "Con el margen ampliado conviene cosechar y transportar más: es exactamente la ley de la oferta."),
}

just_f = {
    1: ("Respuesta esperada",
        "A S/2.00 se ofrecen 50 kg por semana. La cantidad crece al subir el precio porque cada caja vendida deja más margen para cubrir costos y ganar: la relación directa de la ley de la oferta."),
    2: ("Respuesta esperada",
        "(a) Movimiento a lo largo de la curva (la causa es el precio). (b) Desplazamiento a la derecha (costos menores). (c) Desplazamiento a la izquierda (clima dañino). (d) Movimiento a lo largo de la curva hacia menos cantidad."),
    3: ("Respuesta esperada",
        "Con diez puestos más, la oferta del barrio se amplía: la curva de mercado se desplaza a la derecha. Con más mercadería a cada precio, los precios tienden a bajar o a estabilizarse. Gana el comprador, que tiene más opción y mejores precios; los vendedores deben competir con calidad y servicio."),
    4: ("Respuesta esperada",
        "Porque el precio mayor deja un margen superior después de cubrir los costos de cosecha y transporte: cada caja adicional se convierte en ganancia neta. Por eso conviene traer más mercadería: es la lógica de la ley de la oferta."),
    5: ("Respuesta esperada",
        "Demanda: relación inversa, curva que baja, el comprador se retira si sube el precio (el precio del limón alto reduce la compra). Oferta: relación directa, curva que sube, el vendedor se anima si sube el precio (el casetero trae más cajas con precio alto)."),
    6: ("Respuesta esperada",
        "En los mercados frescos de Piura la oferta la mueven el clima (lluvias que dañan la chacra), la temporada (campaña del mango), el número de vendedores (ferias nuevas) y los costos (fertilizante, transporte). Cuando un determinante reduce la oferta, el precio sube; cuando la amplía, el precio baja. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (definición de la oferta y de la ley de la oferta, lectura de la tabla y de la curva, distinción entre movimiento a lo largo de la curva y desplazamiento, y reconocimiento de los determinantes en mercados del Perú y de Piura) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los datos (tabla del limón, campaña del mango, pescado de Paita) son de estudio para la clase, no estadísticas oficiales. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir la curva de oferta con la de demanda, creer que el precio desplaza la curva y olvidar que el clima y los costos son determinantes de la oferta.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
