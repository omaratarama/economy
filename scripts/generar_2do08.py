#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 08 de 2.º de secundaria — Equilibrio de mercado: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "08"
NOMBRE = "Equilibrio de mercado"
CARPETA = "08_EQUILIBRIO_DE_MERCADO"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El equilibrio del mercado del limón (datos de estudio).</strong> La curva de demanda (D) baja de izquierda a derecha y la curva de oferta (O) sube. Las dos se cruzan en el punto E: a S/2.00 por kilo, los compradores piden 6 kg y los vendedores traen 6 kg. Ese precio es el precio de equilibrio y 6 kg, la cantidad de equilibrio. Esquema didáctico con cifras de estudio, no estadística oficial.</figcaption>
      <svg width="700" height="370" viewBox="0 0 700 370" role="img" aria-label="Equilibrio del mercado del limón">
        <defs>
          <marker id="m08a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="300" x2="640" y2="300" stroke="#20242c" stroke-width="1.6" marker-end="url(#m08a)"/>
        <line x1="70" y1="300" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m08a)"/>
        <text x="645" y="318" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">kilos por semana →</text>
        <text x="52" y="52" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">S/ ↑</text>
        <line x1="160" y1="60" x2="520" y2="220" stroke="#1f3a5f" stroke-width="2.2"/>
        <text x="534" y="230" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">D: demanda</text>
        <line x1="160" y1="220" x2="520" y2="60" stroke="#3c6e3c" stroke-width="2.2"/>
        <text x="534" y="60" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">O: oferta</text>
        <circle cx="340" cy="140" r="6" fill="#7a1e1e"/>
        <text x="340" y="126" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">E</text>
        <text x="352" y="156" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">E: S/2.00 y 6 kg</text>
        <line x1="70" y1="140" x2="340" y2="140" stroke="#7a1e1e" stroke-width="1" stroke-dasharray="5,4"/>
        <text x="60" y="144" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2.00</text>
        <text x="340" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">6</text>
        <text x="160" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2</text>
        <text x="250" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">4</text>
        <text x="430" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">8</text>
        <text x="520" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">10</text>
        <text x="60" y="64" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">3.00</text>
        <text x="60" y="104" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2.50</text>
        <text x="60" y="184" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">1.50</text>
        <text x="60" y="224" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">1.00</text>
        <text x="380" y="286" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">En E no faltan ni sobran kilos: el mercado queda en calma</text>
        <text x="380" y="348" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Los dos desequilibrios del mercado.</strong> Si el precio queda por debajo del equilibrio (izquierda), se piden más kilos de los que se ofrecen: escasez, y el precio tiende a subir. Si el precio queda por encima (derecha), sobran kilos sin vender: excedente, y el precio tiende a bajar. En ambos casos el mercado vuelve al punto E. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="350" viewBox="0 0 700 350" role="img" aria-label="Escasez y excedente en el mercado">
        <defs>
          <marker id="m08b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="36" width="300" height="252" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="190" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">ESCASEZ</text>
        <text x="190" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">precio bajo: S/1.50</text>
        <text x="190" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">se piden 8 kg y se traen 4 kg</text>
        <text x="190" y="118" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">faltan 4 kg: filas y compradores sin producto</text>
        <line x1="110" y1="150" x2="280" y2="150" stroke="#20242c" stroke-width="1.4" marker-end="url(#m08b)"/>
        <text x="195" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">los precios suben hasta S/2.00</text>
        <text x="190" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">al subir el precio: se pide menos y se trae más</text>
        <text x="190" y="244" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">la escasez presiona el precio hacia arriba</text>
        <text x="190" y="268" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">destino: punto E de equilibrio</text>
        <rect x="360" y="36" width="300" height="252" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="510" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">EXCEDENTE</text>
        <text x="510" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">precio alto: S/2.50</text>
        <text x="510" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">se traen 8 kg y solo se venden 4 kg</text>
        <text x="510" y="118" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">sobran 4 kg: cajones llenos al final del día</text>
        <line x1="430" y1="150" x2="600" y2="150" stroke="#20242c" stroke-width="1.4" marker-end="url(#m08b)"/>
        <text x="515" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">los vendedores rebajan hasta S/2.00</text>
        <text x="510" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">al bajar el precio: se pide más y se trae menos</text>
        <text x="510" y="244" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">el excedente presiona el precio hacia abajo</text>
        <text x="510" y="268" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">destino: el mismo punto E</text>
        <text x="350" y="340" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: bajo el equilibrio hay escasez; sobre el equilibrio hay excedente.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema 06 estudió la demanda, la fuerza de los compradores, y el tema 07 presentó la oferta, la fuerza de los vendedores. Cada una por separado explica mucho, pero ninguna por sí sola fija el precio real del mercado: el limón no cuesta lo que quieren los compradores ni lo que piden los vendedores, sino el precio donde las dos fuerzas se ponen de acuerdo. Ese punto de acuerdo es el <strong>equilibrio de mercado</strong>, el asunto central de este tema.",
        "El equilibrio está en la vida diaria de Piura: en el mercado central el limón casi siempre se vende a un precio parecido en todos los puestos; en la playa de Máncora los jugos suben en verano y bajan en invierno; y cuando las lluvias dañan la cosecha, el precio nuevo se instala en toda la ciudad en pocos días. Comprender cómo el mercado encuentra su equilibrio convierte esas observaciones en conocimiento económico útil para comprar, vender y predecir.",
    ]
    proposito = [
        "Explicar qué es el equilibrio de mercado y leer una tabla combinada de demanda y oferta.",
        "Identificar el precio y la cantidad de equilibrio en una tabla y en un gráfico de cruce de curvas.",
        "Definir la escasez y el excedente como desequilibrios y calcular lo que falta o sobra a un precio dado.",
        "Explicar el mecanismo de precios por el que el mercado vuelve al equilibrio, con ejemplos del Perú y de Piura.",
    ]
    desarrollo = [
        ("3.1 Las dos fuerzas del mercado: repaso de demanda y oferta", [
            "La <strong>demanda</strong> (tema 06) es la cantidad que los compradores están dispuestos y en capacidad de llevar a los distintos precios: la ley de la demanda es una relación <strong>inversa</strong>, así que su curva baja de izquierda a derecha. La <strong>oferta</strong> (tema 07) es la cantidad que los vendedores están dispuestos y en capacidad de ofrecer a los distintos precios: la ley de la oferta es una relación <strong>directa</strong>, porque a precios mayores conviene traer más mercadería; su curva sube de izquierda a derecha.",
            "Las dos fuerzas obedecen al mismo <strong>ceteris paribus</strong>: cada escala se construye manteniendo constantes los demás factores (ingresos, gustos, costos, clima). Una curva dice «qué harían los compradores», la otra dice «qué harían los vendedores». El mercado real, con un solo precio para todos, pone a las dos escalas frente a frente en la misma tabla: eso es lo que hace el apartado siguiente.",
        ]),
        ("3.2 El equilibrio de mercado", [
            "El <strong>equilibrio de mercado</strong> es la situación en la que la cantidad demandada y la cantidad ofrecida son iguales. El precio en el que eso ocurre es el <strong>precio de equilibrio</strong>, y la cantidad correspondiente, la <strong>cantidad de equilibrio</strong>. En la tabla del limón, a S/2.00 por kilo los compradores piden 6 kg y los vendedores traen 6 kg: el mercado queda «limpio», sin compradores que se queden sin producto y sin vendedores con cajones sobrantes. En el gráfico, el equilibrio es el punto E, donde se cruzan las curvas de demanda y oferta.",
            "El precio de equilibrio no lo fija nadie en particular: emerge de miles de decisiones. Por eso se dice que es el resultado del <strong>mecanismo de precios</strong> y no un acuerdo formal. Si algo cambia —el ingreso de los compradores, el clima, los costos de transporte— las curvas se desplazan y el mercado encuentra un nuevo equilibrio, con nuevo precio y nueva cantidad.",
        ]),
        ("3.3 Escasez y excedente: los dos desequilibrios", [
            "Si por cualquier motivo el precio queda <strong>por debajo</strong> del equilibrio, a ese precio barato se piden más kilos de los que se traen: hay <strong>escasez</strong>. En la tabla del limón, a S/1.50 se piden 8 kg y se traen 4 kg: faltan 4 kg. La escasez se ve en filas de compradores, en «ya no hay» temprano en la mañana y en mercadería que se agota a mediodía.",
            "Si el precio queda <strong>por encima</strong> del equilibrio, a ese precio caro los vendedores traen más de lo que los compradores llevan: hay <strong>excedente</strong>. A S/2.50 se traen 8 kg y solo se venden 4: sobran 4 kg al final del día. El excedente se ve en cajones llenos, en ofertas y rebajas de última hora. Escasez y excedente no son calamidades misteriosas: son consecuencias medibles de un precio fuera de su punto de calma.",
        ]),
        ("3.4 El mecanismo de precios: cómo el mercado vuelve al equilibrio", [
            "La escasez presiona el precio <strong>hacia arriba</strong>: con compradores en fila, los vendedores descubren que pueden cobrar un poco más; al subir el precio, la cantidad demandada baja y la ofrecida sube, hasta quedarse sin escasez en el punto E. El excedente presiona el precio <strong>hacia abajo</strong>: con cajones sobrantes, alguien rebaja primero y los demás siguen; al bajar el precio, se pide más y se trae menos, hasta desaparecer el sobrante. En ambos casos el mercado <strong>se corrige solo</strong>: nadie ordena subir o bajar el precio; lo hacen las decisiones de miles de compradores y vendedores.",
            "Esta idea tiene una historia famosa: Adam Smith, en <em>La riqueza de las naciones</em> (1776), la llamó la acción de la «mano invisible»: cada quien persigue su propio interés —comprar barato, vender caro— y, sin proponérselo, coordina el mercado entero a través del precio. El mecanismo no es perfecto ni instantáneo, pero explica por qué los precios de los productos frescos se ajustan semana a semana en los mercados de abastos del Perú.",
        ]),
        ("3.5 El equilibrio en el Perú y en Piura", [
            "En el Perú, el BCRP sigue mes a mes los precios de los alimentos porque su comportamiento resume el equilibrio —o el desequilibrio— de muchos mercados a la vez: cuando el transporte se encarece, la oferta de muchos productos se desplaza y los precios de equilibrio suben; cuando una cosecha es abundante, la oferta crece y el precio de equilibrio baja. Las campañas escolares, las fiestas patronales y la Navidad desplazan la demanda y mueven el equilibrio de la ropa, los útiles y los regalos.",
            "En Piura, el limón cuenta la historia completa: las lluvias o las heladas de la sierra reducen la cosecha, la oferta se desplaza a la izquierda y el precio de equilibrio sube en toda la ciudad; en los meses de buena cosecha ocurre lo contrario. En la playa, el verano desplaza a la vez la demanda de jugos (más turistas) y la oferta (más puestos), y el precio nuevo se instala en días. Observar un solo producto durante unas semanas —anotar precio, filas y sobrantes— es el ejercicio más claro para ver al mecanismo de precios funcionando en tiempo real.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Demanda y oferta: las dos fuerzas del mercado",
        ["Aspecto", "Demanda (compradores)", "Oferta (vendedores)"],
        [22, 39, 39],
        [
            ("Quién actúa", "Los consumidores, dispuestos y en capacidad de comprar.", "Los vendedores y productores, dispuestos y en capacidad de traer mercadería."),
            ("Ley que siguen", "Relación inversa: precio mayor, cantidad demandada menor.", "Relación directa: precio mayor, cantidad ofrecida mayor."),
            ("Forma de la curva", "Baja de izquierda a derecha.", "Sube de izquierda a derecha."),
            ("Qué defiende cada fuerza", "Que el precio baje.", "Que el precio suba."),
            ("Ejemplo del limón", "A S/1.00 piden 10 kg.", "A S/3.00 traen 10 kg."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Escalas de demanda y de oferta del limón (datos de estudio)",
            ["Precio (S/ por kg)", "Kilos demandados", "Kilos ofrecidos", "Situación del mercado"],
            [22, 24, 24, 30],
            [
                ("3.00", "2", "10", "Excedente: sobran 8 kg."),
                ("2.50", "4", "8", "Excedente: sobran 4 kg."),
                ("2.00", "6", "6", "EQUILIBRIO: no falta ni sobra nada."),
                ("1.50", "8", "4", "Escasez: faltan 4 kg."),
                ("1.00", "10", "2", "Escasez: faltan 8 kg."),
            ]),
        (
            "Cuadro comparativo 3. Escasez y excedente",
            ["Aspecto", "Escasez", "Excedente"],
            [22, 39, 39],
            [
                ("Precio respecto al equilibrio", "Por debajo del precio de equilibrio.", "Por encima del precio de equilibrio."),
                ("Comparación de cantidades", "La cantidad demandada supera a la ofrecida.", "La cantidad ofrecida supera a la demandada."),
                ("Señal visible en el mercado", "Filas, «ya no hay», producto agotado a mediodía.", "Cajones llenos, ofertas y rebajas de última hora."),
                ("Presión sobre el precio", "Hacia arriba.", "Hacia abajo."),
                ("Ejemplo", "A S/1.50 faltan 4 kg de limón.", "A S/2.50 sobran 4 kg de limón."),
            ]),
        (
            "Cuadro comparativo 4. El mecanismo de precios paso a paso",
            ["Paso", "Con escasez (precio bajo)", "Con excedente (precio alto)"],
            [20, 40, 40],
            [
                ("1. Señal", "Se observan filas y producto agotado.", "Se observan cajones y mercadería sobrante."),
                ("2. Reacción", "Alguien empieza a cobrar un poco más.", "Alguien empieza a rebajar."),
                ("3. Ajuste de los compradores", "Con precio mayor, piden menos kilos.", "Con precio menor, llevan más kilos."),
                ("4. Ajuste de los vendedores", "Con precio mayor, traen más kilos.", "Con precio menor, traen menos kilos."),
                ("5. Resultado", "La escasez desaparece: el mercado vuelve a E.", "El excedente desaparece: el mercado vuelve a E."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: el cuadro 2 resume el tema entero en cinco filas. A cada precio se pueden comparar dos números —los kilos que piden los compradores y los que traen los vendedores— y la diferencia dice qué pasará después: si falta, el precio sube; si sobra, el precio baja; si los números coinciden, el mercado descansa. El equilibrio no es el precio más barato ni el más caro: es el único precio en el que los planes de unos y otros cuadran sin sobresaltos.",
    ]
    peru = [
        "En el Perú, el precio de equilibrio se observa cada semana en los mercados de abastos y en las cadenas de supermercados: el arroz, el pollo, el azúcar y los tubérculos suben o bajan según cosechas, fletes y temporadas, sin que ninguna autoridad fije su precio diario. El BCRP monitorea esas variaciones porque la inflación es, al final, el promedio de muchos equilibrios moviéndose a la vez. Cuando el Estado sí intervienen fijando precios máximos o subsidios, el equilibrio se desplaza: los analistas discuten entonces si la escasez o el excedente que aparecen compensan el beneficio buscado. Esa discusión es economía aplicada en estado puro.",
    ]
    piura = [
        "Piura ofrece equilibrios para observar de cerca. El limón del mercado central muestra el efecto del clima sobre la oferta; los jugos de la playa de Máncora muestran el verano desplazando demanda y oferta a la vez; y el mercado de products frescos de la madrugada muestra el ajuste fino: cuando un camión trae más cajas de lo previsto, los precios del día bajan; cuando el camión falta, suben. El estudiante puede anotar durante dos semanas el precio de un producto y las filas o sobrantes que observa: tendrá, con sus propios datos, una tabla de equilibrio como la del cuadro 2.",
    ]
    ejercicios = [
        ejercicio_res(1, "Encontrar el equilibrio en la tabla",
                      "Con el cuadro comparativo 2, responde: ¿a qué precio coincide lo que se pide con lo que se trae? ¿Qué papel cumple ese precio?",
                      ["A S/2.00 se piden 6 kg y se traen 6 kg: las cantidades coinciden.",
                       "Ese es el precio de equilibrio, y 6 kg, la cantidad de equilibrio.",
                       "A los demás precios hay escasez o excedente, como muestra la última columna."],
                      "El equilibrio del limón está en S/2.00 y 6 kg: el único punto sin faltantes ni sobrantes."),
        ejercicio_res(2, "Calcular lo que falta y lo que sobra",
                      "A S/1.50, ¿cuántos kilos faltan? ¿Y a S/2.50, cuántos sobran? ¿Qué presión siente el precio en cada caso?",
                      ["A S/1.50: se piden 8 kg y se traen 4 kg; faltan 8 − 4 = 4 kg (escasez).",
                       "A S/2.50: se traen 8 kg y se piden 4 kg; sobran 8 − 4 = 4 kg (excedente).",
                       "La escasez presiona el precio hacia arriba; el excedente, hacia abajo."],
                      "Faltan 4 kg a S/1.50 y sobran 4 kg a S/2.50: en ambos casos el precio es empujado hacia S/2.00."),
        ejercicio_res(3, "El ajuste después de un desequilibrio",
                      "El precio de los jugos de la playa queda en S/1.00 y se forman filas porque solo dos puestos abrieron. Explica el ajuste paso a paso.",
                      ["Con filas y producto agotado, hay escasez: se piden más vasos de los que se ofrecen.",
                       "Algunos puestos suben el precio; con precio mayor, algunos compradores desisten y más puestos abren.",
                       "La cantidad demandada baja y la ofrecida sube hasta que la fila desaparece: nuevo equilibrio."],
                      "La fila es la señal; el precio sube y corrige: menos vasos pedidos, más vasos ofrecidos, hasta el equilibrio."),
        ejercicio_res(4, "¿Se mueve la demanda, la oferta o ambas?",
                      "Clasifica cada hecho: (a) las lluvias dañan la cosecha de limón; (b) sube el ingreso de las familias y compran más limón a cualquier precio; (c) el precio del limón pasa de S/2.00 a S/2.50.",
                      ["(a) Se desplaza la oferta a la izquierda: cambia la capacidad de producir.",
                       "(b) Se desplaza la demanda a la derecha: cambió el ingreso, un determinante.",
                       "(c) No se desplaza ninguna curva: es un movimiento a lo largo de las curvas hacia un nuevo punto."],
                      "(a) Oferta; (b) demanda; (c) movimiento sobre las curvas. Con (a) o (b), el mercado busca un nuevo equilibrio."),
    ]
    sintesis = [
        "El equilibrio de mercado es el punto donde la cantidad demandada iguala a la ofrecida; ahí se determinan a la vez el precio y la cantidad de equilibrio.",
        "La demanda es una relación inversa y la oferta, directa: por eso sus curvas se cruzan una sola vez en el gráfico.",
        "Un precio bajo el equilibrio genera escasez (faltan unidades) y presiona el precio hacia arriba; un precio sobre el equilibrio genera excedente (sobran unidades) y lo presiona hacia abajo.",
        "El mecanismo de precios corrige los desequilibrios sin que nadie lo ordene: es la «mano invisible» que Adam Smith describió en 1776.",
        "El limón de Piura lo muestra todo: lluvias que desplazan la oferta, compradores que desplazan la demanda y un precio nuevo de equilibrio cada temporada.",
    ]
    glosario = [
        ("Equilibrio de mercado", "Situación en la que la cantidad demandada es igual a la cantidad ofrecida."),
        ("Precio de equilibrio", "Precio al que no faltan ni sobran unidades: limpia el mercado."),
        ("Cantidad de equilibrio", "Cantidad que se compra y se vende exactamente en el precio de equilibrio."),
        ("Punto de equilibrio", "Cruce de las curvas de demanda y oferta en el gráfico (punto E)."),
        ("Escala de oferta", "Tabla que lista precios y cantidades ofrecidas."),
        ("Curva de oferta", "Dibujo de la escala de oferta; sube de izquierda a derecha."),
        ("Ley de la oferta", "Relación directa entre precio y cantidad ofrecida, con todo lo demás constante."),
        ("Escasez", "Situación en la que, a un precio dado, se piden más unidades de las que se ofrecen."),
        ("Excedente", "Situación en la que, a un precio dado, se ofrecen más unidades de las que se piden."),
        ("Desequilibrio", "Todo precio distinto del de equilibrio: genera escasez o excedente."),
        ("Mecanismo de precios", "Ajuste automático del precio que elimina escaseces y excedentes."),
        ("Mano invisible", "Metáfora de Adam Smith: el interés individual coordina el mercado a través del precio."),
        ("Relación directa", "Las dos variables suben o bajan juntas: es la ley de la oferta."),
        ("Relación inversa", "Una variable sube mientras la otra baja: es la ley de la demanda."),
        ("Ceteris paribus", "Expresión latina: «todo lo demás se mantiene constante»."),
        ("Movimiento a lo largo de la curva", "Cambio de cantidad por un cambio del precio del propio bien."),
        ("Desplazamiento de la curva", "Cambio de toda la curva por un factor distinto del precio."),
        ("Mercado de abastos", "Mercado mayorista o minorista de alimentos frescos, donde los precios se ajustan a diario."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulo sobre la oferta y la demanda: las fuerzas del mercado y el equilibrio.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre demanda, oferta y ajuste al equilibrio.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulo del equilibrio del mercado y sus movimientos.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de oferta y demanda.",
        "Banco Central de Reserva del Perú (BCRP). Informes sobre precios e inflación de los hogares peruanos (referencia institucional general).",
        "Smith, A. (1776). <em>Investigación sobre la naturaleza y causa de la riqueza de las naciones</em>. Obra clásica donde se describe la «mano invisible» (referencia histórica).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 4/3/4/3)
# =====================================================================
CUE_A = [
    ("El equilibrio de mercado es la situación en la que:", "los vendedores fijan el precio que prefieren.",
     "la cantidad demandada es igual a la cantidad ofrecida.",
     "no existe precio para el producto.",
     "el Estado fija el precio máximo.", "B"),
    ("Según la ley de la oferta, si el precio de un bien sube y lo demás se mantiene, la cantidad ofrecida:", "disminuye.",
     "desaparece del mercado.",
     "no cambia nunca.",
     "aumenta.", "D"),
    ("La curva de oferta se dibuja con pendiente:", "positiva: sube de izquierda a derecha.",
     "negativa: baja de izquierda a derecha.",
     "horizontal: siempre igual.",
     "vertical: solo un precio.", "A"),
    ("El precio de equilibrio es:", "el precio más caro que soportan los compradores.",
     "el precio más barato de la semana.",
     "el precio al que no faltan ni sobran unidades.",
     "el precio que anuncia la municipalidad.", "C"),
    ("Si el precio queda por debajo del equilibrio, se produce:", "un excedente de mercadería.",
     "una escasez: se piden más unidades de las que se ofrecen.",
     "un aumento automático de la oferta sin señal alguna.",
     "un equilibrio instantáneo.", "B"),
    ("A S/2.50 se traen 8 kg de limón y solo se venden 4 kg. Eso es:", "una escasez de 4 kg.",
     "un excedente de 4 kg.",
     "un equilibrio con 12 kg.",
     "un desplazamiento de la demanda.", "C"),
    ("La «mano invisible» descrita por Adam Smith significa que:", "el Estado esconde los precios.",
     "los mercados nunca se corrigen.",
     "un solo vendedor coordina todo el mercado.",
     "el interés individual, a través del precio, coordina el mercado.", "D"),
    ("Con filas de compradores y producto agotado a mediodía, lo más probable es que el precio actual:", "esté por debajo del equilibrio.",
     "esté por encima del equilibrio.",
     "sea exactamente el de equilibrio.",
     "no tenga relación con la escasez.", "A"),
    ("En el gráfico, el punto de equilibrio es:", "donde la curva de oferta toca el eje de precios.",
     "el punto más alto de la demanda.",
     "el cruce de las curvas de demanda y oferta.",
     "el origen del gráfico.", "C"),
    ("Si el precio está por encima del equilibrio, la competencia entre vendedores con cajones sobrantes:", "sube el precio todavía más.",
     "elimina la demanda para siempre.",
     "fija el precio por ley.",
     "rebaja el precio hacia el equilibrio.", "D"),
    ("Al subir el precio desde un punto de escasez, la cantidad demandada:", "baja y la ofrecida sube.",
     "sube y la ofrecida baja.",
     "se queda exactamente igual.",
     "se duplica siempre.", "B"),
    ("Una cosecha abundante desplaza la oferta a la derecha. El nuevo equilibrio tendrá, por regla general:", "precio mayor y cantidad menor.",
     "precio menor y cantidad mayor.",
     "precio y cantidad iguales a los anteriores.",
     "solo cantidad menor.", "C"),
    ("Que el precio del limón pase de S/2.00 a S/2.50 y se vendan menos kilos es:", "un desplazamiento de la oferta.",
     "un desplazamiento de la demanda.",
     "un movimiento a lo largo de las curvas hacia un nuevo punto.",
     "una escasez permanente.", "A"),
    ("Las dos fuerzas que se encuentran en el mercado son:", "el ahorro y el crédito.",
     "los impuestos y los subsidios.",
     "la publicidad y la moda.",
     "la demanda y la oferta.", "D"),
]

def filas_b():
    return [
        ("En el equilibrio, la cantidad demandada es igual a la cantidad ofrecida.", "V"),
        ("Un precio por debajo del equilibrio genera un excedente de mercadería.", "F"),
        ("El precio de equilibrio limpia el mercado: no faltan ni sobran unidades.", "V"),
        ("Con cajones sobrantes al final del día, los vendedores tienden a rebajar el precio.", "V"),
        ("La curva de oferta baja de izquierda a derecha.", "F"),
        ("La escasez presiona el precio hacia arriba.", "V"),
        ("El excedente dura para siempre aunque los vendedores no cambien nada.", "F"),
        ("En el punto de equilibrio se determinan a la vez el precio y la cantidad del mercado.", "V"),
    ]

items_c = [
    "El precio al que la cantidad demandada iguala a la cantidad ofrecida se llama precio de " + LINEA() + ".",
    "Cuando, a un precio dado, se piden más unidades de las que se ofrecen, hay " + LINEA() + ".",
    "Cuando, a un precio dado, se ofrecen más unidades de las que se piden, hay " + LINEA() + ".",
    "La ley de la oferta establece una relación " + LINEA() + " entre el precio y la cantidad ofrecida.",
    "El ajuste automático que elimina escaseces y excedentes se llama " + LINEA() + " de precios.",
    "En el gráfico, el equilibrio está en el punto donde se " + LINEA() + " las curvas de demanda y oferta.",
]

pares_d = [
    ("Precio de equilibrio ( )", "A. Relación directa entre precio y cantidad ofrecida."),
    ("Escasez ( )", "B. Cruce de las curvas de demanda y oferta."),
    ("Excedente ( )", "C. Se piden más unidades de las que se ofrecen."),
    ("Ley de la oferta ( )", "D. Se ofrecen más unidades de las que se piden."),
    ("Punto de equilibrio ( )", "E. Ajuste automático del mercado."),
    ("Mecanismo de precios ( )", "F. Precio al que no falta ni sobra nada."),
]

bloque_e = (
    "Tabla 1. Mercado del limón: demanda, oferta y situación (datos de estudio)",
    ["Precio (S/ por kg)", "Kilos demandados", "Kilos ofrecidos", "Situación"],
    [
        ("3.00", "2", "10", "Excedente"),
        ("2.00", "6", "6", "Equilibrio"),
        ("1.50", "8", "4", "Escasez"),
        ("1.00", "10", "2", "Escasez"),
    ],
    [
        "¿Cuál es el precio y la cantidad de equilibrio del limón según la tabla?",
        "A S/3.00, ¿cuántos kilos sobran? ¿Qué harán los vendedores con ese sobrante?",
        "A S/1.50, ¿cuántos kilos faltan? ¿Qué señal se vería en el mercado?",
        "Si el precio sube desde S/1.00 hacia S/2.00, ¿qué pasa con la cantidad demandada y con la ofrecida?",
    ])

items_f = [
    "(Leer) Con la tabla del limón de la separata (S/3.00: 2 y 10; S/2.50: 4 y 8; S/2.00: 6 y 6; S/1.50: 8 y 4; S/1.00: 10 y 2), identifica el equilibrio y clasifica los demás precios como escasez o excedente.",
    "(Calcular) A S/2.50, ¿cuántos kilos sobran? ¿Y a S/1.00, cuántos faltan? Muestra la resta en cada caso y nombra el desequilibrio.",
    "(Caso) Tras una semana de lluvias, llegan menos cajones de limón al mercado central y en dos días todos los puestos cobran S/2.50. Explica qué curva se desplazó, cómo se formó el nuevo precio y qué pasó con la cantidad de equilibrio.",
    "(Razonar) ¿Por qué una escasez no puede durar indefinidamente si los vendedores pueden cambiar el precio?",
    "(Diferenciar) Diferencia escasez y excedente usando el precio respecto al equilibrio, la comparación de cantidades y la señal que se ve en el mercado.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre por qué el mecanismo de precios ayuda a que los productos frescos no se agoten ni se pierdan.",
]

just_b = {
    1: ("V", "Definición del equilibrio: las dos cantidades coinciden."),
    2: ("F", "El precio bajo genera escasez. Corrección: el excedente aparece con el precio por encima del equilibrio."),
    3: ("V", "El precio de equilibrio limpia el mercado: sin compradores en fila ni cajones sobrantes."),
    4: ("V", "El sobrante es la señal: rebajar atrae compradores y el mercado vuelve a E."),
    5: ("F", "La ley de la oferta es directa. Corrección: la curva de oferta sube de izquierda a derecha."),
    6: ("V", "Con producto agotado, alguien cobra más y el precio sube hacia el equilibrio."),
    7: ("F", "El sobrante empuja rebajas. Corrección: el excedente desaparece cuando el precio baja hacia el equilibrio."),
    8: ("V", "En E se fijan a la vez el precio de equilibrio y la cantidad de equilibrio."),
}

just_c = [
    ("equilibrio", "Precio de equilibrio: limpia el mercado."),
    ("escasez", "Escasez: se piden más unidades de las que se ofrecen."),
    ("excedente", "Excedente: se ofrecen más unidades de las que se piden."),
    ("directa", "Ley de la oferta: relación directa precio-cantidad."),
    ("mecanismo", "Mecanismo de precios: ajuste automático del mercado."),
    ("cruzan", "El equilibrio es el cruce de las dos curvas (también se acepta «se intersecan»)."),
]

d_resp = ("1-F; 2-C; 3-D; 4-A; 5-B; 6-E",
          "Clave completa: precio de equilibrio (F), escasez (C), excedente (D), ley de la oferta (A), punto de equilibrio (B), mecanismo de precios (E). Cada letra se usa una sola vez.")

just_e = {
    1: ("S/2.00 y 6 kg: es la fila en la que las dos cantidades coinciden.",
        "El equilibrio es la única fila sin diferencia entre demanda y oferta."),
    2: ("Sobran 8 kg (10 − 2); los vendedores tenderán a rebajar el precio.",
        "Con el precio alto, se traen 10 kg y solo se venden 2: el sobrante presiona el precio hacia abajo."),
    3: ("Faltan 4 kg (8 − 4); se verían filas y producto agotado a mediodía.",
        "La escasez es la señal de un precio por debajo del equilibrio."),
    4: ("La cantidad demandada baja (de 10 hacia 6) y la ofrecida sube (de 2 hacia 6).",
        "El movimiento hacia el equilibrio cierra la brecha por los dos lados a la vez."),
}

just_f = {
    1: ("Respuesta esperada",
        "El equilibrio está en S/2.00 (6 kg y 6 kg). S/3.00 y S/2.50 son excedente (sobran 8 y 4 kg); S/1.50 y S/1.00 son escasez (faltan 4 y 8 kg)."),
    2: ("Respuesta esperada",
        "A S/2.50 sobran 8 − 4 = 4 kg (excedente). A S/1.00 faltan 10 − 2 = 8 kg (escasez). La resta entre las dos columnas mide el tamaño del desequilibrio."),
    3: ("Respuesta esperada",
        "Las lluvias dañaron la cosecha: la oferta se desplaza a la izquierda. Con la demanda igual, al precio anterior sobran compradores (escasez) y el precio sube; el mercado se instala en un nuevo equilibrio con precio mayor y cantidad menor."),
    4: ("Respuesta esperada",
        "Porque la escasez misma es la señal: con compradores en fila, cobrar un poco más no espanta a todos; al subir el precio, la fila se acorta y la mercadería alcanza. El vendedor que corrige el precio gana; el que no lo hace, deja dinero en la mesa."),
    5: ("Respuesta esperada",
        "Escasez: precio bajo el equilibrio, se piden más unidades de las que se ofrecen, se ven filas y producto agotado. Excedente: precio sobre el equilibrio, se ofrecen más unidades de las que se piden, se ven cajones llenos y rebajas."),
    6: ("Respuesta esperada",
        "El mecanismo de precios alinea los planes: si falta producto, el precio sube y se cuida lo poco que hay; si sobra, el precio baja y se vende antes de perderlo. Así los mercados de alimentos desperdician menos y abastecen mejor. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (lectura de la tabla combinada de demanda y oferta, identificación del precio y la cantidad de equilibrio, cálculo de escasez y excedente, y explicación del mecanismo de precios con casos peruanos y piuranos) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los ejemplos (limón del mercado central, jugos de la playa, cosechas y lluvias) son datos de estudio para la clase, no estadísticas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir escasez con excedente, creer que el equilibrio es el precio más barato, olvidar que la ley de la oferta es directa y no reconocer la señal (filas o sobrantes) que mueve el precio.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
