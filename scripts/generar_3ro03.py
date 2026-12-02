#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 03 de 3.º de secundaria — Economía durante el Virreinato: separata y
cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "03"
NOMBRE = "Economía durante el Virreinato"
CARPETA = "03_ECONOMIA_DURANTE_EL_VIRREINATO"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El flujo de la plata durante el Virreinato.</strong> La minería de Potosí y Huancavelica alimentaba la acuñación de moneda; el quinto real enviaba una parte a España; el resto financiaba la administración colonial y el comercio interno. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="320" viewBox="0 0 780 320" role="img" aria-label="Flujo de la plata colonial">
        <defs>
          <marker id="m33a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="30" y="40" width="180" height="60" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="120" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">MINAS</text>
        <text x="120" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Potosí (plata) · Huancavelica (mercurio)</text>
        <line x1="210" y1="70" x2="288" y2="70" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m33a)"/>
        <rect x="290" y="40" width="180" height="60" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="380" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">FUNDICIÓN Y ACUÑACIÓN</text>
        <text x="380" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Casas de Moneda: peso de a ocho</text>
        <line x1="470" y1="58" x2="548" y2="58" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m33a)"/>
        <line x1="470" y1="84" x2="548" y2="110" stroke="#3c6e3c" stroke-width="2" marker-end="url(#m33a)"/>
        <rect x="550" y="34" width="200" height="50" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="650" y="54" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">QUINTO REAL (20%)</text>
        <text x="650" y="72" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">impuesto real sobre la plata</text>
        <rect x="550" y="96" width="200" height="50" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="650" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">ECONOMÍA COLONIAL</text>
        <text x="650" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">administración, comercio y obrajes</text>
        <rect x="30" y="180" width="720" height="110" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="390" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#4a5361">Condiciones del flujo: mita minera (trabajo obligatorio por turnos) · monopolio comercial</text>
        <text x="390" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#4a5361">(el comercio exterior se concentraba en los puertos autorizados por España)</text>
        <text x="390" y="252" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">La plata andina llegó a convertirse en la base monetaria de Europa y Asia: el peso de a ocho circula en el mundo entero.</text>
        <text x="390" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">Esquema didáctico de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema anterior mostró una economía planificada sin moneda ni mercados. Este tema estudia el cambio radical que siguió a la conquista: durante el <strong>Virreinato del Perú (1542-1824)</strong>, la economía andina se conectó —a la fuerza— con el sistema comercial del Imperio español. La moneda, los impuestos, los mercados y el comercio a larga distancia, que el Tahuantinsuyo no usaba, se convirtieron en el centro de una economía dirigida a <strong>extraer plata</strong> para la corona.",
        "Para el estudiante peruano, el Virreinato es una lección económica doble: por un lado, introduce instituciones que siguen vivas (la moneda, el impuesto, el registro notarial, el puerto autorizado); por otro, muestra el costo social de una economía construida sobre el <strong>trabajo obligatorio</strong> y el <strong>monopolio comercial</strong>. Entre ambas lecciones está la historia del Perú colonial: Potosí y Huancavelica, los obrajes, las haciendas y los pueblos que pagaban tributo.",
    ]
    proposito = [
        "Explicar la minería de Potosí y Huancavelica como base de la economía virreinal y del quinto real.",
        "Distinguir la encomienda, la mita minera, la hacienda y el obraje como formas de organización del trabajo.",
        "Describir el monopolio comercial y las rutas que conectaban el Perú con España y Asia.",
        "Comparar la economía colonial con la del Tahuantinsuyo y valorar la huella virreinal en Piura.",
    ]
    desarrollo = [
        ("3.1 La plata: Potosí y Huancavelica", [
            "La economía del Virreinato se levantó sobre la <strong>minería de la plata</strong>. El Cerro Rico de <strong>Potosí</strong> (actual Bolivia, entonces dentro del Virreinato del Perú) fue descubierto en 1545 y se convirtió en el corazón del sistema: de sus vetas salía la plata que alimentaba a la corona española. Para refinarla se necesitaba <strong>mercurio</strong>, que se extraía de la mina de <strong>Huancavelica</strong> (Perú), descubierta hacia mediados del siglo XVI. Potosí y Huancavelica funcionaban como una sola máquina económica: sin mercurio peruano, la plata boliviana no se procesaba con el método de la amalgamación.",
            "Sobre la producción minera se cobraba el <strong>quinto real</strong>: una quinta parte (el 20 %) de la plata extraída, que correspondía al rey de España. La plata se acuñaba en las Casas de Moneda —la de Lima funcionó desde el siglo XVI— en <strong>pesos de a ocho</strong>, la famosa moneda de plata que circuló por Europa, América y Asia: los historiadores la llaman la <strong>primera moneda global</strong>. Parte del tributo indígena y del comercio interno también se monetizó: por primera vez, la economía andina operaba con dinero, precios y registros contables europeos.",
        ]),
        ("3.2 Trabajo obligatorio: encomienda, mita minera, hacienda y obraje", [
            "Después de la conquista, los españoles recibieron el derecho de cobrar <strong>tributo y trabajo</strong> de las poblaciones indígenas asignadas: era la <strong>encomienda</strong>, entregada a un encomendero a cambio, en teoría, de protegerlos y evangelizarlos. La encomienda decayó durante el siglo XVI, y con ella creció la <strong>hacienda</strong>: la explotación agrícola-ganadera privada que ocupaba las tierras y demandaba trabajadores.",
            "Para sostener la minería, el virrey Francisco de Toledo organizó en la década de 1570 la <strong>mita minera</strong>: cada año, una fracción de los hombres adultos de las provincias asignadas debía servir por turnos en las minas de Potosí y Huancavelica, con salario obligatorio pero en condiciones extremadamente duras. Tomaba el nombre de la mita incaica, pero era otra cosa: el Estado inca alimentaba y redistribuía; el sistema colonial dirigía el trabajo indígena hacia la extracción de plata para España. Complementaban el cuadro los <strong>obrajes</strong>: talleres textiles —muchos con trabajo forzado— que producían paños y ropa para la colonia.",
        ]),
        ("3.3 El monopolio comercial y las rutas del imperio", [
            "España organizó su comercio americano como <strong>monopolio</strong>: solo los puertos autorizados podían exportar e importar, y solo con barcos y rutas aprobadas. El flujo principal partía de Sevilla (a través de la Casa de Contratación), cruzaba el Atlántico con flotas, pasaba por la feria de <strong>Portobelo</strong> (Panamá) y llegaba al Callao y a <strong>Lima</strong>, el centro comercial de la América del Sur virreinal. Desde Lima, la plata viajaba a Potosí y a España; por el <strong>galeón de Manila</strong>, la plata americana cruzaba el Pacífico para comprar bienes de Asia, en uno de los primeros grandes circuitos comerciales del mundo.",
            "El monopolio generó, por ley económica, un mercado paralelo: el <strong>contrabando</strong>. Mercancías más baratas entraban por puertos no autorizados —incluidos los de la costa norte— porque los precios del monopolio eran altos. La lección económica es directa: cuando un monopolio fija precios lejos de los del mercado, aparece la oferta informal; es la misma lógica que en 2.º de secundaria se estudió con la informalidad y que en este grado se lee en la historia.",
        ]),
        ("3.4 Impuestos y moneda colonial", [
            "El sistema fiscal colonial era variado: el <strong>quinto real</strong> sobre la plata; el <strong>tributo indígena</strong>, pago que los hombres indígenas adultos debían entregar anualmente en dinero o especies; la <strong>alcabala</strong>, impuesto sobre las ventas; y el <strong>diezmo</strong>, la décima parte de las cosechas para sostener a la Iglesia. Sobre ellos, la corona añadía estancos (monopolios estatales) sobre productos como el tabaco a fines del siglo XVIII.",
            "La <strong>moneda</strong> cambió la vida económica andina: salarios, ventas, tributos y deudas se registraban en pesos. Junto a la moneda venía el <strong>registro</strong>: escribanos, libros de cuentas, aduanas y cajas reales. En el Virreinato, la administración del imperio era una administración de papel: los impuestos que hoy se estudian en grados posteriores —el tributo sobre la renta, el consumo y las ventas— tienen ahí sus antecedentes directos.",
        ]),
        ("3.5 Reformas borbónicas y crisis final", [
            "En el siglo XVIII la corona española reformó su imperio para extraer más recursos: fueron las <strong>reformas borbónicas</strong>. El <strong>reglamento de comercio libre (1778)</strong> autorizó el comercio entre más puertos españoles y americanos, reduciendo el monopolio rígido; se crearon las <strong>intendencias</strong> (1784) para administrar con más control; se expulsó a los <strong>jesuitas (1767)</strong> y sus haciendas pasaron a la corona; y los corregidores extendieron el <strong>reparto de mercancías</strong>: la venta forzada de bienes a las familias indígenas a precios abusivos.",
            "Las reformas cobraron su precio. El <strong>alzamiento de Túpac Amaru II (1780)</strong> —contra los repartos y los abusos del sistema— marcó la crisis del orden colonial en los Andes, mientras la producción de Potosí y Huancavelica declinaba por el agotamiento de las vetas y la destrucción del ambiente minero. En 1776, la creación del Virreinato del Río de la Plata separó el Alto Perú (y Potosí) del Virreinato del Perú. A la llegada de la Independencia, la economía del Virreinato era una economía de plata cansada, haciendas extendidas y tributos que la población ya no soportaba.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Formas de trabajo y explotación colonial",
        ["Institución", "En qué consistía", "Quién se beneficiaba"],
        [20, 44, 36],
        [
            ("Encomienda", "Cobro de tributo y trabajo de las poblaciones asignadas a un encomendero.", "El encomendero y, en teoría, la evangelización."),
            ("Mita minera", "Turno anual obligatorio de trabajo en Potosí y Huancavelica, con salario forzoso.", "La corona y los dueños de las minas."),
            ("Hacienda", "Explotación agrícola-ganadera privada con trabajadores dependientes.", "El hacendado."),
            ("Obraje", "Taller textil con trabajo forzado o semilibre.", "El dueño del obraje y el mercado colonial."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Principales impuestos del Virreinato",
            ["Impuesto", "Sobre qué se cobraba", "Quién lo pagaba"],
            [24, 42, 34],
            [
                ("Quinto real", "La plata extraída de las minas (una quinta parte: 20 %).", "Los dueños de minas y la minería."),
                ("Tributo indígena", "Pago anual en dinero o especies.", "Los hombres indígenas adultos."),
                ("Alcabala", "Las ventas de bienes (impuesto al comercio).", "Comerciantes y compradores."),
                ("Diezmo", "La décima parte de las cosechas.", "Los agricultores (para la Iglesia)."),
                ("Estanco del tabaco", "La venta exclusiva estatal del tabaco.", "Los consumidores (fines del siglo XVIII)."),
            ]),
        (
            "Cuadro comparativo 3. Tahuantinsuyo y Virreinato frente a frente",
            ["Criterio", "Tahuantinsuyo", "Virreinato del Perú"],
            [20, 40, 40],
            [
                ("Meta económica", "Sostener y redistribuir para la comunidad.", "Extraer plata para la corona de España."),
                ("Moneda", "No existía.", "Peso de a ocho, de circulación mundial."),
                ("Trabajo", "Mita de turnos con sostén estatal y reciprocidad.", "Mita minera, encomienda y obrajes."),
                ("Comercio", "Reciprocidad y redistribución interna.", "Monopolio con puertos autorizados y contrabando."),
                ("Impuesto", "Tributo en trabajo.", "Quinto real, tributo indígena, alcabala, diezmo."),
            ]),
        (
            "Cuadro comparativo 4. Piura durante el Virreinato",
            ["Aspecto", "Qué ocurrió", "Huella económica"],
            [24, 40, 36],
            [
                ("Fundación", "San Miguel de Piura (1532), primera ciudad española del Perú, en el valle del Chira.", "Inicio de la vida urbana y administrativa."),
                ("Encomiendas", "Repartimiento de la población local entre vecinos de la ciudad.", "Tributo y trabajo para los conquistadores."),
                ("Puerto de Paita", "Escala del comercio del Pacífico sur.", "Exportación e importación; ataque del corsario Francis Drake (1578)."),
                ("Agricultura", "Valles del Piura y del Chira: algodón, tabaco y cultivos locales.", "Haciendas y estanco del tabaco a fines del siglo XVIII."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: la figura muestra la lógica central del Virreinato. La plata era el motor: las minas la producían con trabajo de mita, la corona tomaba el quinto (20 %), y el resto circulaba como moneda y comercio. Pero el circuito dependía de dos condiciones injustas: trabajo obligatorio y monopolio comercial. Cuando esas condiciones se rompieron —rebeliones, contrabando, vetas agotadas— el sistema entró en crisis.",
    ]
    peru = [
        "El Virreinato dejó en el Perú su arquitectura económica: la Casa de Moneda, las cajas reales, los libros de tributos y la estructura de haciendas que sobrevivió hasta el siglo XX. La investigación histórica peruana —Guillermo Céspedes del Castillo, Pablo Macera, María Rostworowski— reconstruyó el papel central de Potosí y Huancavelica: durante siglos, la plata andina fue la base monetaria del comercio mundial. El peso de a ocho que circuló en Europa y Asia nació de minas peruanas y bolivianas trabajadas con mita.",
    ]
    piura = [
        "Piura es el punto de partida de esa historia: <strong>San Miguel de Piura fue fundada en 1532 por Francisco Pizarro y es la primera ciudad española del Perú</strong>, asentada en el valle del Chira (Tangarará) antes de trasladarse a su sitio actual. Durante el Virreinato, la economía piurana giró en torno a las <strong>encomiendas</strong> del valle, la agricultura de algodón y tabaco y el <strong>puerto de Paita</strong>, escala del comercio del Pacífico que sufrió el ataque del corsario inglés Francis Drake en 1578.",
        "La huella colonial sigue visible: el nombre mismo de la ciudad, los templos y las haciendas de los valles, y en la memoria económica local el recuerdo de que el tabaco piurano llegó a estar bajo el estanco estatal a fines del siglo XVIII. El estudiante puede leer este tema como el nacimiento de la economía monetaria de su región: por primera vez, el valle pagaba tributo en dinero, vendía en mercados y exportaba por un puerto.",
    ]
    ejercicios = [
        ejercicio_res(1, "Calcular el quinto real",
                      "Una fundición colonial produce 800 pesos en plata en un mes. Calcula el quinto real y cuánto queda para el dueño de la mina.",
                      ["Quinto real = 20 % de 800 = 0.20 × 800 = 160 pesos.",
                       "Resto: 800 − 160 = 640 pesos."],
                      "El rey recibe 160 pesos y el dueño queda con 640, de donde pagaba costos y trabajadores: el impuesto minero era la columna fiscal del imperio."),
        ejercicio_res(2, "Clasificar instituciones coloniales",
                      "Clasifica cada enunciado como encomienda (E), mita minera (M), hacienda (H) u obraje (O): (a) turno anual en Potosí; (b) tributo cobrado por un vecino de San Miguel de Piura; (c) taller textil con trabajo forzado; (d) explotación agrícola-ganadera privada.",
                      ["(a) Mita minera: turno obligatorio en las minas.",
                       "(b) Encomienda: tributo de las poblaciones asignadas.",
                       "(c) Obraje: producción textil con trabajo forzado.",
                       "(d) Hacienda: unidad agrícola-ganadera privada."],
                      "(a) M; (b) E; (c) O; (d) H. Cada institución organizaba el trabajo hacia la extracción o la producción colonial."),
        ejercicio_res(3, "Comparar mita incaica y mita minera",
                      "Explica dos diferencias entre la mita del Tahuantinsuyo y la mita minera colonial.",
                      ["Finalidad: la mita incaica sostenía obras, tambos y redistribución para la comunidad; la mita minera extraía plata para España.",
                       "Condiciones: el Estado inca alimentaba y devolvía el trabajo con reciprocidad; la mita colonial imponía turnos anuales en minas con condiciones extremadamente duras y salario forzoso."],
                      "Mismo nombre, lógica opuesta: redistribución comunitaria frente a extracción imperial. Por eso los historiadores las distinguen con cuidado."),
        ejercicio_res(4, "Razonar: el contrabando como respuesta al monopolio",
                      "Los precios del monopolio comercial eran altos y la oferta limitada. Explica por qué el contrabando creció y qué concepto económico moderno lo explica.",
                      ["Un monopolio fija precios por encima de los del mercado y limita la oferta; aparece entonces un margen de ganancia para quien venda más barato por fuera de la ley.",
                       "El contrabando era la oferta no autorizada que ocupaba ese margen: puertos menores, incluidos los de la costa norte, participaban del mercado paralelo."],
                      "El contrabando es la respuesta de mercado al monopolio: la misma lógica que hoy explica la oferta informal frente a precios o barreras oficiales."),
    ]
    sintesis = [
        "La economía del Virreinato se levantó sobre la plata de Potosí y Huancavelica, unidas por el método de amalgamación y el quinto real (20 %).",
        "El peso de a ocho acuñado en el Perú circuló por el mundo: es considerada la primera moneda global.",
        "El trabajo colonial se organizó con encomienda, mita minera, hacienda y obrajes: formas de trabajo obligatorio o dependiente.",
        "El comercio era monopolio de puertos autorizados, con rutas Sevilla-Portobelo-Lima y el galeón de Manila; el contrabando creció como respuesta.",
        "Las reformas borbónicas (comercio libre de 1778, intendencias, estancos, repartos) y sus abusos llevaron al alzamiento de Túpac Amaru II (1780) y a la crisis del sistema.",
    ]
    glosario = [
        ("Virreinato del Perú", "División administrativa del Imperio español en América del Sur (1542-1824)."),
        ("Quinto real", "Impuesto real del 20 % sobre la plata extraída de las minas."),
        ("Potosí", "Cerro Rico de plata descubierto en 1545, corazón de la economía virreinal."),
        ("Huancavelica", "Mina peruana de mercurio (azogue) necesaria para refinar la plata."),
        ("Amalgamación", "Método de refinar plata con mercurio."),
        ("Peso de a ocho", "Moneda de plata colonial de circulación mundial; primera moneda global."),
        ("Casa de Moneda", "Establecimiento estatal donde se acuñaba la moneda."),
        ("Encomienda", "Derecho de cobrar tributo y trabajo de poblaciones indígenas asignadas a un encomendero."),
        ("Mita minera", "Turno anual obligatorio de trabajo indígena en las minas, organizado por el virrey Toledo."),
        ("Hacienda", "Explotación agrícola-ganadera privada del período colonial."),
        ("Obraje", "Taller textil colonial, muchos con trabajo forzado."),
        ("Monopolio comercial", "Exclusiva del comercio exterior en manos de España y sus puertos autorizados."),
        ("Casa de Contratación", "Institución de Sevilla que controlaba el comercio y la navegación con América."),
        ("Feria de Portobelo", "Gran mercado de intercambio en Panamá en la ruta del comercio colonial."),
        ("Galeón de Manila", "Ruta comercial que llevaba plata americana a Asia a cambio de bienes orientales."),
        ("Tributo indígena", "Pago anual que los hombres indígenas adultos debían al Estado colonial."),
        ("Alcabala", "Impuesto sobre las ventas de bienes."),
        ("Reparto de mercancías", "Venta forzada de bienes a las familias indígenas por parte de los corregidores."),
    ]
    biblio = [
        "Céspedes del Castillo, G. (1996). <em>América hispánica (1492-1898)</em>. Marcial Pons. Economía y administración del imperio español.",
        "Rostworowski, M. (2005). <em>Historia del Perú: el Perú en el siglo XVI y XVII</em>. Lima. Panorama económico del período colonial temprano.",
        "Macera, P. (1977). <em>Trabajos de historia</em>. Lima. Análisis de haciendas y estructura económica colonial peruana.",
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre impuestos y monopolio.",
        "Banco Central de Reserva del Perú. Material histórico sobre la moneda en el Perú (referencia institucional general).",
        "Ministerio de Cultura del Perú y BNP. Material divulgativo sobre el período colonial peruano (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Las rutas comerciales del imperio (esquema didáctico).</strong> El flujo autorizado: Sevilla → Portobelo → Lima → Potosí; el flujo del Pacífico: Lima → Acapulco → Manila con plata a cambio de bienes asiáticos. El contrabando circuló por fuera de estas rutas. Esquema elaborado para la clase.</figcaption>
      <svg width="780" height="330" viewBox="0 0 780 330" role="img" aria-label="Rutas comerciales del imperio">
        <defs>
          <marker id="m33b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="30" y="50" width="150" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="105" y="72" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">SEVILLA</text>
        <text x="105" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">Casa de Contratación</text>
        <line x1="180" y1="75" x2="268" y2="75" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m33b)"/>
        <text x="224" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">flotas del Atlántico</text>
        <rect x="270" y="50" width="150" height="50" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="345" y="72" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">PORTOBELO</text>
        <text x="345" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">feria de intercambio (Panamá)</text>
        <line x1="420" y1="75" x2="508" y2="75" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m33b)"/>
        <text x="464" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">Pacífico sur</text>
        <rect x="510" y="50" width="140" height="50" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="580" y="72" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">LIMA - CALLAO</text>
        <text x="580" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">centro comercial virreinal</text>
        <line x1="580" y1="100" x2="580" y2="150" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m33b)"/>
        <rect x="500" y="152" width="160" height="50" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="580" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">POTOSÍ</text>
        <text x="580" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">plata y moneda</text>
        <line x1="660" y1="75" x2="716" y2="75" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m33b)"/>
        <text x="688" y="62" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">Acapulco</text>
        <rect x="716" y="50" width="60" height="50" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="746" y="72" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">MANILA</text>
        <text x="746" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="8.5" fill="#20242c">galeón</text>
        <rect x="30" y="160" width="400" height="120" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="230" y="188" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#4a5361">Regla del monopolio</text>
        <text x="230" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Solo puertos autorizados y barcos aprobados.</text>
        <text x="230" y="232" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Precios altos y oferta limitada.</text>
        <text x="230" y="252" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Resultado: contrabando por puertos menores.</text>
        <rect x="450" y="230" width="300" height="60" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="600" y="254" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">Piura en el sistema: Paita como escala del Pacífico</text>
        <text x="600" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">ataque del corsario Drake (1578); contrabando costero</text>
        <text x="80" y="318" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema didáctico de estudio; no constituye mapa histórico oficial.</text>
      </svg>
    </figure>'''


CUE_A = [
    ("El Virreinato del Perú se estableció en:",
     "1492, con la llegada de Colón.",
     "1542, como división administrativa del Imperio español.",
     "1821, con la Independencia.",
     "1784, con las intendencias.", "A"),
    ("La base económica del Virreinato fue:",
     "la pesca artesanal.",
     "la minería de la plata de Potosí y Huancavelica.",
     "la industria automotriz.",
     "el comercio de esclavos.", "B"),
    ("El quinto real era:",
     "un baile ceremonial.",
     "el impuesto del 20 % sobre la plata extraída.",
     "el salario de los mineros.",
     "una moneda de cobre.", "C"),
    ("La mita minera organizada por el virrey Toledo consistía en:",
     "un festival religioso anual.",
     "turnos anuales obligatorios de trabajo indígena en las minas.",
     "una feria comercial en Panamá.",
     "un préstamo del Estado.", "D"),
    ("La encomienda consistía en:",
     "el derecho de un encomendero a cobrar tributo y trabajo de las poblaciones asignadas.",
     "la venta libre de tierras a los indígenas.",
     "un impuesto al consumo de tabaco.",
     "la acuñación de monedas en Potosí.", "B"),
    ("El mercurio (azogue) de Huancavelica era esencial para:",
     "construir los caminos del Qhapaq Ñan.",
     "refinar la plata de Potosí mediante la amalgamación.",
     "acuñar monedas de cobre.",
     "tejer los paños de los obrajes.", "C"),
    ("El peso de a ocho es considerado por los historiadores:",
     "una moneda de poco valor.",
     "la primera moneda global, por su circulación mundial.",
     "un impuesto colonial.",
     "una unidad de medida de grano.", "A"),
    ("El monopolio comercial español significaba:",
     "que cualquier puerto podía comerciar libremente.",
     "que solo los puertos y rutas autorizados podían comerciar con América.",
     "que España prohibió el comercio exterior.",
     "que las ferias se celebraban cada día.", "D"),
    ("La ruta autorizada del comercio colonial era:",
     "Sevilla → Portobelo → Lima → Potosí.",
     "Lima → Sevilla → Portobelo.",
     "Manila → Potosí → Sevilla.",
     "Portobelo → Manila → Lima.", "C"),
    ("El galeón de Manila conectaba:",
     "España con Italia.",
     "el Perú con Potosí.",
     "la plata americana con los bienes de Asia.",
     "Portobelo con Sevilla.", "A"),
    ("La alcabala era un impuesto:",
     "sobre la plata extraída.",
     "sobre las ventas de bienes.",
     "sobre los caminos.",
     "sobre los templos.", "D"),
    ("El reparto de mercancías de los corregidores:",
     "era una feria anual de productos.",
     "consistía en la venta forzada de bienes a precios abusivos.",
     "repartía tierras entre los ayllus.",
     "era el reparto del tributo entre provincias.", "B"),
    ("El reglamento de comercio libre (1778):",
     "prohibió el comercio con América.",
     "amplió los puertos autorizados y flexibilizó el monopolio.",
     "creó la Casa de Contratación.",
     "estableció el estanco del tabaco.", "A"),
    ("En Piura, el punto de partida de la vida colonial fue:",
     "la fundación de San Miguel de Piura en 1532, primera ciudad española del Perú.",
     "la llegada del ferrocarril.",
     "la creación del Banco Central.",
     "la feria de Portobelo.", "C"),
]

FILAS_B = [
    ("Potosí y Huancavelica funcionaban como una sola máquina económica: plata y mercurio.", "V"),
    ("La mita minera colonial fue idéntica a la mita del Tahuantinsuyo.", "F"),
    ("El tributo indígena se pagaba anualmente en dinero o especies.", "V"),
    ("El contrabando disminuyó porque el monopolio ofrecía precios bajos.", "F"),
    ("Los obrajes eran talleres textiles, muchos con trabajo forzado.", "V"),
    ("El diezmo era la décima parte de las cosechas destinada a la Iglesia.", "V"),
    ("Las reformas borbónicas aumentaron el control fiscal y crearon las intendencias en 1784.", "V"),
    ("San Miguel de Piura fue fundada después de la Independencia del Perú.", "F"),
]

JUST_B = {
    1: ("V", "Sin mercurio de Huancavelica no se refinaba la plata de Potosí: eran un sistema minero único."),
    2: ("F", "Tomaba el nombre pero no la lógica. Corrección: la mita colonial dirigía el trabajo a extraer plata para España, con condiciones duras."),
    3: ("V", "El tributo indígena se cobraba anualmente a los hombres adultos, en dinero o especies."),
    4: ("F", "El monopolio fijaba precios altos y oferta limitada. Corrección: el contrabando creció como respuesta de mercado."),
    5: ("V", "El obraje producía paños y ropa para la colonia; el trabajo forzado o semilibre era común."),
    6: ("V", "El diezmo sostenía a la Iglesia: una décima parte de la producción agrícola."),
    7: ("V", "Las reformas borbónicas: control fiscal, intendencias (1784), comercio libre (1778) y estancos."),
    8: ("F", "Fue fundada en 1532 por Francisco Pizarro. Corrección: es la primera ciudad española del Perú."),
}

ITEMS_C = [
    "El impuesto del 20 % sobre la plata extraída se llamaba ____________________.",
    "La mina peruana de ____________________ suministraba el mercurio para refinar la plata.",
    "El derecho de cobrar tributo y trabajo de poblaciones asignadas a un conquistador se llamaba ____________________.",
    "La ____________________ era la explotación agrícola-ganadera privada del período colonial.",
    "El impuesto colonial sobre las ventas se llamaba ____________________.",
    "La venta forzada de mercancías a las familias indígenas por los corregidores se llamaba ____________________.",
]

JUST_C = [
    ("quinto real", "Una quinta parte de la producción minera correspondía al rey."),
    ("Huancavelica", "Su azogue era indispensable para el método de amalgamación."),
    ("encomienda", "Institución temprana de la conquista; decayó durante el siglo XVI."),
    ("hacienda", "Unidad agrícola-ganadera que dominó el mundo rural colonial."),
    ("alcabala", "Impuesto al comercio: gravaba las ventas de bienes."),
    ("reparto de mercancías", "Práctica abusiva de los corregidores a fines del siglo XVIII."),
]

PARES_D = [
    ("Quinto real", "A. Impuesto del 20 % sobre la plata."),
    ("Mita minera", "B. Turno anual obligatorio en las minas."),
    ("Encomienda", "C. Tributo y trabajo de poblaciones asignadas."),
    ("Peso de a ocho", "D. Moneda de plata de circulación mundial."),
    ("Obraje", "E. Taller textil colonial."),
    ("Alcabala", "F. Impuesto sobre las ventas."),
]

D_RESP = ("1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
          "Quinto real (A), mita minera (B), encomienda (C), peso de a ocho (D), obraje (E) y alcabala (F). Cada letra se usa una sola vez.")

BLOQUE_E = (
    "Impuestos coloniales: quién pagaba y sobre qué (datos de estudio)",
    ["Impuesto", "Sobre qué", "Quién lo pagaba", "Destino"],
    [("Quinto real", "Plata extraída", "Dueños de minas", "La corona de España"),
     ("Tributo indígena", "Pago anual", "Hombres indígenas adultos", "Cajas reales coloniales"),
     ("Alcabala", "Ventas de bienes", "Comerciantes", "Administración colonial"),
     ("Diezmo", "Cosechas", "Agricultores", "La Iglesia")],
    ["¿Qué impuesto gravaba directamente la producción minera y en qué porcentaje?",
     "¿Qué impuesto pagaban los comerciantes por vender y cuál era su destino?",
     "¿Qué dos impuestos recaían sobre la producción agropecuaria y quién los recibía?",
     "Explica por qué el sistema fiscal colonial se concentraba en la minería."])

JUST_E = {
    1: ("El quinto real, 20 %", "Gravaba la plata extraída: una quinta parte correspondía al rey de España."),
    2: ("La alcabala; la administración colonial", "Era el impuesto al comercio; financiaba la administración."),
    3: ("El diezmo; la Iglesia", "El diezmo tomaba la décima parte de las cosechas para la Iglesia; el tributo indígena podía pagarse también en especies."),
    4: ("Respuesta esperada",
        "Porque la plata era la riqueza principal y el motor fiscal: el quinto real alimentaba a la corona, y la moneda acuñada sostenía el comercio y la administración. El sistema se organizó para extraer y administrar plata."),
}

ITEMS_F = [
    "Un dueño de mina produce 1 500 pesos en plata. Calcula el quinto real y explica para qué lo usaba la corona.",
    "Caso: una familia indígena de la sierra debe pagar el tributo indígena y trabajar una mita minera, y además le venden mercancías forzadas. Identifica el problema económico, las instituciones involucradas y una conclusión razonada.",
    "Un mercader de Lima vende telas por 900 pesos y paga alcabala del 2 % sobre la venta. Calcula el impuesto y explica qué función cumple este tipo de impuesto al consumo.",
    "¿Por qué el contrabando creció a lo largo del período colonial? Usa la lógica económica del monopolio para responder.",
    "Compara el objetivo económico del Tahuantinsuyo con el del Virreinato a partir de la meta, el trabajo y la moneda.",
    "¿Qué lecciones deja la economía virreinal para entender los impuestos y la moneda actuales del Perú?",
]

JUST_F = {
    1: ("Respuesta esperada",
        "Quinto real = 20 % de 1 500 = 300 pesos. La corona lo usaba para financiar guerras, administración y el envío de plata a España."),
    2: ("Respuesta esperada",
        "Problema: triple carga sobre la misma familia (tributo, mita y reparto forzado). Instituciones: tributo indígena, mita minera y reparto de mercancías. Conclusión: la acumulación de cargas explica el descontento y las rebeliones del siglo XVIII, incluido el alzamiento de Túpac Amaru II (1780)."),
    3: ("18 pesos", "Alcabala = 2 % de 900 = 18 pesos. Los impuestos al consumo financian al Estado de forma estable porque gravan muchas operaciones pequeñas."),
    4: ("Respuesta esperada",
        "El monopolio fijaba precios altos y limitaba la oferta; ese margen atraía oferta no autorizada. Puertos menores y rutas informales —incluida la costa norte— participaban del mercado paralelo: es la respuesta de mercado a una barrera oficial."),
    5: ("Respuesta esperada",
        "Tahuantinsuyo: sostener y redistribuir para la comunidad, trabajo por reciprocidad, sin moneda. Virreinato: extraer plata para España, trabajo obligatorio, economía monetaria con impuestos y monopolio. Mismo territorio, lógica económica opuesta."),
    6: ("Respuesta esperada",
        "Que el impuesto se adapta a la riqueza que se extrae (antes la plata; hoy renta, ventas y consumo), que la moneda estable facilita el comercio y que el registro (cajas reales, libros) es la base de la administración fiscal moderna."),
}


def sol_cuest():
    return sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C, D_RESP,
                          JUST_E, JUST_F)


def cuestionario_body():
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (la minería de Potosí y Huancavelica y el quinto real, las instituciones del trabajo colonial, el monopolio comercial y las rutas, los impuestos y la moneda colonial, las reformas borbónicas y las huellas virreinales en Piura) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los cálculos son ejemplos de estudio; los referentes históricos (Toledo, Portobelo, galeón de Manila, comercio libre de 1778, Túpac Amaru II 1780, Drake 1578) son de carácter general según la bibliografía. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir la mita incaica con la mita minera colonial, creer que el quinto real era el salario del minero, ubicar Potosí fuera del sistema económico peruano, pensar que el monopolio evitaba el contrabando y olvidar que San Miguel de Piura fue la primera ciudad española del Perú.")
    return tpl.cuestionario_body(CUE_A, FILAS_B, ITEMS_C, PARES_D, BLOQUE_E,
                                ITEMS_F, sol_cuest(), obs)
