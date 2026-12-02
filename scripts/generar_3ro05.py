#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 05 de 3.º de secundaria — Revolución Industrial y transformación
económica mundial: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "05"
NOMBRE = "Revolución Industrial y transformación económica mundial"
CARPETA = "05_REVOLUCION_INDUSTRIAL_Y_TRANSFORMACION_ECONOMICA_MUNDIAL"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Del taller a la fábrica: el circuito de la Revolución Industrial.</strong> El carbón alimenta la máquina de vapor; la máquina concentra obreros y fases en la fábrica; la producción en serie abarata los precios; los ferrocarriles amplían los mercados; las ganancias reinvierten en más máquinas. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="320" viewBox="0 0 780 320" role="img" aria-label="Circuito de la Revolución Industrial">
        <defs>
          <marker id="m05a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="30" y="40" width="170" height="70" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="115" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">CARBÓN</text>
        <text x="115" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">energía de la era industrial</text>
        <text x="115" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">(Inglaterra, siglo XVIII)</text>
        <line x1="200" y1="75" x2="268" y2="75" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m05a)"/>
        <rect x="270" y="40" width="180" height="70" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="360" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">MÁQUINA DE VAPOR</text>
        <text x="360" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">mejorada por Watt (1769)</text>
        <text x="360" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">libera la fábrica de los ríos</text>
        <line x1="450" y1="75" x2="518" y2="75" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m05a)"/>
        <rect x="520" y="40" width="230" height="70" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="635" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">FÁBRICA</text>
        <text x="635" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">máquinas + obreros + división del trabajo</text>
        <text x="635" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">producción en serie</text>
        <line x1="635" y1="110" x2="635" y2="148" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m05a)"/>
        <rect x="520" y="150" width="230" height="70" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="635" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">FERROCARRIL</text>
        <text x="635" y="194" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">transporte barato · mercados amplios</text>
        <text x="635" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Liverpool-Manchester (1830)</text>
        <line x1="520" y1="185" x2="452" y2="185" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m05a)"/>
        <rect x="250" y="150" width="200" height="70" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="350" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PRECIO MENOR</text>
        <text x="350" y="194" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">más ventas · más ganancias</text>
        <text x="350" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">reinversión en máquinas</text>
        <line x1="250" y1="185" x2="182" y2="185" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m05a)"/>
        <rect x="30" y="150" width="150" height="70" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="105" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">EL MUNDO</text>
        <text x="105" y="194" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">compra manufacturas</text>
        <text x="105" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">vende materias primas</text>
        <rect x="30" y="250" width="720" height="54" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="390" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#4a5361">División internacional del trabajo: países industriales venden manufacturas · países andinos venden guano, salitre, algodón y azúcar</text>
        <text x="390" y="292" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">Esquema didáctico de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema anterior terminó con el Perú buscando su lugar en el mundo: desde 1841, la gran renta era el guano y los cultivos de exportación crecían en los valles. ¿Y quién compraba esos productos? Un planeta que se estaba transformando: desde la segunda mitad del siglo XVIII, la <strong>Revolución Industrial</strong> había cambiado en Gran Bretaña la manera de producir, de trabajar, de vender y de vivir, y desde ahí se extendió por Europa y por Norteamérica.",
        "Este tema estudia esa transformación porque explica la posición económica del Perú y de Piura en el siglo XIX: los países industrializados compraban materias primas —abonos, fibras, minerales— y vendían manufacturas. Entender la fábrica, la máquina de vapor y la división del trabajo es entender por qué el mundo andino se volvió exportador de materias primas, la pregunta central de este grado.",
    ]
    proposito = [
        "Explicar qué fue la Revolución Industrial y por qué la máquina de vapor y el carbón la hicieron posible.",
        "Comparar el taller artesanal con la fábrica: máquinas, división del trabajo y producción en serie.",
        "Describir las consecuencias sociales de la industrialización: clases sociales, jornadas y respuesta obrera.",
        "Relacionar la división internacional del trabajo con la posición exportadora del Perú y los productos de Piura.",
    ]
    desarrollo = [
        ("3.1 ¿Qué fue la Revolución Industrial?", [
            "La Revolución Industrial fue el cambio de la <strong>producción artesanal</strong> —el taller, la mano, la herramienta— a la <strong>producción mecanizada en fábrica</strong>. Comenzó en <strong>Gran Bretaña en la segunda mitad del siglo XVIII</strong>, primero en la industria textil, y se extendió después por Europa y Norteamérica. No fue solo un cambio de máquinas: fue un cambio completo en cómo se produce, dónde se trabaja, cuánto se vende y cómo se organiza la sociedad.",
            "La clave energética fue el <strong>carbón</strong>, que alimentó la <strong>máquina de vapor</strong> mejorada por James Watt en 1769. La vapor liberó a la fábrica de depender de los ríos para mover sus máquinas: podía instalarse en las ciudades, junto a trabajadores, bancos y mercados. Cuando la energía se abarata y se puede transportar, la producción puede concentrarse y multiplicarse: esa es la lógica económica de la revolución.",
        ]),
        ("3.2 La fábrica, la división del trabajo y el ferrocarril", [
            "La <strong>fábrica</strong> concentró máquinas, obreros y fases del proceso bajo un mismo techo. Dentro de ella se aplicó la <strong>división del trabajo</strong>: cada obrero ejecuta una parte del proceso en lugar del producto completo, lo que multiplica la productividad. Adam Smith, en <em>La riqueza de las naciones</em> (1776), explicó con ejemplos célebres cuánto aumenta la producción cuando el trabajo se especializa: es una de las ideas fundacionales de la economía.",
            "La segunda pata del cambio fue el <strong>transporte</strong>: el ferrocarril (la línea Liverpool-Manchester abrió en 1830) redujo drásticamente el costo y el tiempo de mover mercancías. Un transporte barato <strong>amplía los mercados</strong>: una fábrica puede vender más lejos, comprar insumos de más zonas y producir en mayor escala. Por eso ferrocarril y fábrica crecieron juntos, y por eso los ferrocarriles que el Perú construiría después con la renta del guano se consideraban inversiones de progreso.",
        ]),
        ("3.3 Clases sociales y condiciones de trabajo", [
            "La industrialización reordenó la sociedad: creció la <strong>burguesía industrial</strong> (dueña de fábricas y capitales) y se multiplicó el <strong>proletariado</strong> (la clase que no posee más que su trabajo y lo vende a cambio de un salario). Las ciudades crecieron rápido con el éxodo rural, muchas veces en hacinamiento: la fábrica atrajo a millones de campesinos con promesas de salario.",
            "Las condiciones iniciales fueron duras: jornadas larguísimas, salarios bajos y trabajo infantil. La respuesta obrera fue la <strong>organización</strong>: surgieron los <strong>sindicatos</strong> para negociar salarios y jornadas, y poco a poco las leyes sociales acotaron los abusos. En 1848, Karl Marx y Friedrich Engels publicaron el <em>Manifiesto Comunista</em>, la crítica más influyente al capitalismo industrial: el debate sobre justicia y productividad en el trabajo nació en la fábrica y sigue vivo hoy.",
        ]),
        ("3.4 La Segunda Revolución Industrial", [
            "A finales del siglo XIX, una segunda ola multiplicó el cambio: la <strong>electricidad</strong> como nueva energía, el <strong>acero</strong> barato gracias al proceso Bessemer (1856), el <strong>petróleo</strong>, la química y la construcción de grandes redes ferroviarias y marítimas. En esta ola nacen las grandes empresas modernas y la investigación aplicada a la producción.",
            "El símbolo final del proceso fue <strong>Henry Ford</strong>: su <strong>cadena de montaje</strong> (aplicada al automóvil Modelo T entre 1908 y 1913) organizó la producción por fases con piezas estándar y bajó el precio del auto hasta ponerlo al alcance del obrero. La producción en serie es la versión industrial de la división del trabajo: la misma lógica de Smith, llevada al extremo por la máquina.",
        ]),
        ("3.5 El mundo se divide en industrial y exportador de materias primas", [
            "La Revolución Industrial reordenó la economía mundial como una <strong>división internacional del trabajo</strong>: unos países producían manufacturas (telas, máquinas, ferrocarriles) y los demás les vendían materias primas y les compraban productos. El valor agregado —la ganancia mayor— quedaba en quien transformaba: exportar algodón crudo pagaba menos que exportar telas.",
            "El Perú entró en ese esquema como <strong>exportador de materias primas</strong>: guano y salitre para abonar los campos europeos, algodón y azúcar para sus industrias textiles y alimentarias. Piura participó con <strong>sombreros de paja toquilla de Catacaos</strong>, <strong>jabón de algarrobo</strong> de sus jabonerías y <strong>algodón</strong> de sus valles; el petróleo de Talara, que llegaría en el siglo XX, es el capítulo siguiente de esa conexión. Esta posición —vender sin transformar— es la característica estructural que el resto del grado estudia: sus ventajas, sus riesgos y su dependencia.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Taller artesanal frente a fábrica industrial",
        ["Criterio", "Taller artesanal", "Fábrica industrial"],
        [22, 39, 39],
        [
            ("Máquinas", "Herramientas manuales del artesano.", "Máquinas movidas por vapor o electricidad."),
            ("Organización", "Un artesano domina el proceso completo.", "División del trabajo: cada obrero hace una fase."),
            ("Producción", "Baja y lenta, piezas singulares.", "Alta y en serie, piezas estándar."),
            ("Precio unitario", "Alto.", "Menor: la escala abarata."),
            ("Trabajador", "Gremio y aprendizaje largo.", "Asalariado, muchas veces sin dominar el proceso."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Primera y Segunda Revolución Industrial",
            ["Criterio", "Primera (desde 1760-1780)", "Segunda (finales del siglo XIX)"],
            [22, 39, 39],
            [
                ("Energía", "Carbón y vapor.", "Electricidad, petróleo y química."),
                ("Industria símbolo", "Textil.", "Acero, química y automóvil."),
                ("Transporte", "Ferrocarril y barco a vapor.", "Grandes redes ferroviarias y marítimas."),
                ("Organización", "Fábrica y división del trabajo.", "Cadena de montaje y grandes empresas."),
                ("Figura", "James Watt, Adam Smith.", "Bessemer, Ford."),
            ]),
        (
            "Cuadro comparativo 3. País industrial y país exportador de materias primas",
            ["Criterio", "País industrializado", "País exportador de materias primas"],
            [22, 39, 39],
            [
                ("Qué vende", "Manufacturas: telas, máquinas, ferrocarriles.", "Abonos, fibras, minerales sin transformar."),
                ("Qué recibe", "Materias primas baratas y mercados.", "Manufacturas caras."),
                ("Valor agregado", "Se queda en la industria local.", "Se queda en el comprador industrial."),
                ("Ingresos", "Estables y diversificados.", "Volátiles: dependen del precio del producto."),
                ("Ejemplo del siglo XIX", "Gran Bretaña.", "Perú: guano, salitre, algodón, azúcar."),
            ]),
        (
            "Cuadro comparativo 4. Piura frente a la industrialización",
            ["Producto piurano", "Quién lo demandaba", "Rol económico"],
            [26, 37, 37],
            [
                ("Sombreros de paja toquilla (Catacaos)", "Mercados regionales y externos.", "Artesanía con fama exportadora."),
                ("Jabón de algarrobo", "Ciudades del norte y del litoral.", "Pequeña industria local de jabonerías."),
                ("Algodón de los valles", "Textiles nacionales y extranjeros.", "Materia prima para fábricas lejanas."),
                ("Petróleo de Talara (siglo XX)", "Mercados energéticos.", "Capítulo siguiente de la conexión exportadora."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: la figura muestra el circuito que cambió el mundo. La energía barata (carbón) alimenta la máquina; la máquina permite la fábrica; la fábrica produce en serie y abarata; el ferrocarril lleva los productos lejos y trae ganancias que se reinvierten. Obsérvese el último bloque: los países que solo vendían materias primas quedaban fuera de la parte del circuito donde se genera el mayor valor. El Perú del guano y del algodón se movía en ese borde: vendía la entrada del circuito y compraba su salida.",
    ]
    peru = [
        "Los historiadores económicos peruanos —Carlos Contreras y Marcos Cueto en su panorama del país contemporáneo, y los estudios de Heraclio Bonilla sobre guano y burguesía— analizan el siglo XIX peruano leyéndolo desde la Revolución Industrial: la demanda europea de abono y fibras creó nuestras rentas y también nuestra dependencia. La discusión peruana sobre industrialización —cómo pasar de vender materias primas a fabricar— nació en esa época y atraviesa la historia económica del país hasta hoy.",
    ]
    piura = [
        "Piura se conectó con la era industrial desde su taller y su campo: los <strong>sombreros de paja toquilla de Catacaos</strong> —teñidos, finos, famosos— se vendían en mercados regionales y externos; las <strong>jabonerías</strong> convertían el algarrobo del bosque seco en jabón para las ciudades del norte; y los valles sembraban <strong>algodón</strong> que alimentaría el gran boom exportador de los años 1860.",
        "La lección local es la del tema completo: cuando la fábrica es ajena, la región vende lo que la tierra da y compra lo que la máquina hace. Piura experimentó ambas caras: ganó mercados para sus productos, pero siguió dependiendo de compradores industriales. El estudiante puede leer en Catacaos, en las jabonerías y en los valles la versión piurana de la división internacional del trabajo.",
    ]
    ejercicios = [
        ejercicio_res(1, "Medir el efecto de la división del trabajo",
                      "En un taller, cada artesano produce 8 telas por día. En la fábrica con división del trabajo, cada obrero produce 14 telas por día. Calcula la producción diaria de 10 trabajadores en cada caso y el aumento porcentual.",
                      ["Taller: 10 × 8 = 80 telas por día.",
                       "Fábrica: 10 × 14 = 140 telas por día.",
                       "Aumento: (140 − 80) ÷ 80 = 75 %."],
                      "La especialización multiplica la productividad: es la explicación económica central de la fábrica."),
        ejercicio_res(2, "Clasificar hitos de cada revolución",
                      "Clasifica cada hito como Primera (P) o Segunda (S) Revolución Industrial: (a) máquina de vapor de Watt; (b) proceso Bessemer del acero; (c) cadena de montaje de Ford; (d) industria textil con carbón.",
                      ["(a) Máquina de vapor: Primera.",
                       "(b) Bessemer (1856): Segunda.",
                       "(c) Ford: Segunda.",
                       "(d) Textil con carbón: Primera."],
                      "(a) P; (b) S; (c) S; (d) P. Las dos olas comparten la lógica: más energía, más mecanización, más escala."),
        ejercicio_res(3, "Calcular el ahorro del transporte",
                      "Mover una tonelada costaba 30 pesos en carreta y 6 pesos en ferrocarril. Calcula el ahorro porcentual y explica qué significa para el alcance de los mercados.",
                      ["Ahorro = 30 − 6 = 24 pesos.",
                       "Porcentaje = 24 ÷ 30 = 80 %."],
                      "Un transporte 80 % más barato permite vender más lejos: el ferrocarril amplió los mercados de la fábrica y abarató los insumos."),
        ejercicio_res(4, "Razonar: ¿por qué el Perú vendía abono y compraba telas?",
                      "Con la lógica de la división internacional del trabajo, explica por qué el Perú exportaba guano y algodón e importaba telas y máquinas.",
                      ["El Perú tenía renta abundante en materias primas (guano, algodón) pero poca industria de transformación.",
                       "Los países industrializados transformaban y vendían manufacturas: el mayor valor se quedaba en la fábrica."],
                      "Vender sin transformar deja el margen mayor fuera del país: de ahí la discusión peruana sobre industrialización que continúa hasta hoy."),
    ]
    sintesis = [
        "La Revolución Industrial (Gran Bretaña, segunda mitad del siglo XVIII) cambió el taller por la fábrica y la mano por la máquina.",
        "El carbón y la máquina de vapor (Watt, 1769) dieron la energía; el ferrocarril (1830) amplió los mercados.",
        "La división del trabajo (Adam Smith, 1776) y la producción en serie (Ford, 1908-1913) multiplicaron la productividad.",
        "Burguesía y proletariado, jornadas duras y sindicatos: la fábrica reordenó la sociedad y creó el debate sobre justicia laboral.",
        "La división internacional del trabajo puso al Perú como exportador de materias primas: guano, salitre, algodón y azúcar; en Piura, sombreros de Catacaos, jabón de algarrobo y algodón.",
    ]
    glosario = [
        ("Revolución Industrial", "Cambio de la producción artesanal a la producción mecanizada en fábrica; comenzó en Gran Bretaña a fines del siglo XVIII."),
        ("Máquina de vapor", "Motor movido por vapor de agua con carbón; mejorada por James Watt en 1769."),
        ("Fábrica", "Establecimiento que concentra máquinas y obreros para producir en gran escala."),
        ("División del trabajo", "Especialización de cada trabajador en una fase del proceso; idea central de Adam Smith."),
        ("La riqueza de las naciones", "Obra de Adam Smith (1776), fundamento de la economía moderna."),
        ("Proletariado", "Clase social que vende su trabajo a cambio de salario."),
        ("Burguesía industrial", "Clase dueña de las fábricas y de los capitales."),
        ("Sindicato", "Organización de trabajadores para defender salarios y condiciones."),
        ("Ferrocarril", "Transporte mecanizado que abarató el movimiento de mercancías; Liverpool-Manchester, 1830."),
        ("Proceso Bessemer", "Método (1856) que abarató el acero, materia de la Segunda Revolución Industrial."),
        ("Electricidad", "Energía central de la Segunda Revolución Industrial."),
        ("Cadena de montaje", "Producción por fases con piezas estándar, aplicada por Ford al Modelo T."),
        ("Producción en serie", "Fabricar muchas unidades idénticas para abaratar el precio unitario."),
        ("Productividad", "Producción por unidad de trabajo o de recurso; crece con la especialización."),
        ("Manifiesto Comunista", "Texto de Marx y Engels (1848), crítica al capitalismo industrial."),
        ("División internacional del trabajo", "Reparto mundial: países industrializados venden manufacturas; otros exportan materias primas."),
        ("Materia prima", "Recurso natural que sirve de insumo a la industria."),
        ("Paja toquilla", "Fibra con la que Catacaos teje sus sombreros de fama exportadora."),
    ]
    biblio = [
        "Hobsbawm, E. (1968). <em>Industria e imperio</em>. Barcelona. La Revolución Industrial británica y sus efectos mundiales.",
        "Landes, D. (1999). <em>La riqueza y la pobreza de las naciones</em>. Barcelona. Causas económicas de la industrialización.",
        "Smith, A. (1776). <em>La riqueza de las naciones</em>. Capítulo sobre la división del trabajo (fuente clásica).",
        "Contreras, C. y Cueto, M. (2000). <em>Historia del Perú contemporáneo</em>. Lima, Fondo Editorial PUCP. El Perú en la economía mundial del siglo XIX.",
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre productividad y comercio.",
        "Biblioteca Nacional del Perú y Ministerio de Cultura. Material divulgativo sobre la artesanía y la economía regional piurana (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Productividad: taller y fábrica comparados (esquema didáctico).</strong> Barras de producción diaria con 10 trabajadores: el taller alcanza 80 piezas (8 por artesano); la fábrica con división del trabajo alcanza 140 (14 por obrero). La diferencia es el 75 % de aumento que explica la fábrica. Esquema elaborado para la clase con cifras de estudio.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Comparación de productividad">
        <defs>
          <marker id="m05b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="280" x2="655" y2="280" stroke="#20242c" stroke-width="1.6" marker-end="url(#m05b)"/>
        <line x1="70" y1="280" x2="70" y2="60" stroke="#20242c" stroke-width="1.6" marker-end="url(#m05b)"/>
        <text x="80" y="72" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">producción diaria (piezas)</text>
        <rect x="150" y="180" width="150" height="100" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="225" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">Taller: 80</text>
        <text x="225" y="200" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">10 × 8 piezas</text>
        <rect x="380" y="120" width="150" height="160" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="455" y="112" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">Fábrica: 140</text>
        <text x="455" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">10 × 14 piezas</text>
        <line x1="300" y1="180" x2="380" y2="150" stroke="#8a5a13" stroke-width="1.6" stroke-dasharray="4,3"/>
        <rect x="330" y="228" width="200" height="34" rx="6" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.4"/>
        <text x="430" y="250" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">Aumento: +75 %</text>
        <rect x="60" y="296" width="580" height="26" rx="6" fill="#ffffff" stroke="#4a5361" stroke-width="1.2"/>
        <text x="76" y="314" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">La división del trabajo multiplica la producción con el mismo número de trabajadores: esa es la lógica de la fábrica.</text>
        <text x="76" y="328" text-anchor="start" font-family="Segoe UI, Arial" font-size="9.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


CUE_A = [
    ("La Revolución Industrial comenzó en la segunda mitad del siglo XVIII en:",
     "Gran Bretaña.",
     "España.",
     "Perú.",
     "Rusia.", "A"),
    ("La máquina de vapor mejorada por Watt (1769) permitió:",
     "ahorrar tinta en las oficinas.",
     "sustituir la fuerza de agua y animales por la energía del carbón.",
     "producir autos en serie.",
     "eliminar las aduanas.", "B"),
    ("La fábrica sustituyó al taller porque:",
     "concentraba máquinas y trabajadores con división del trabajo.",
     "no necesitaba energía.",
     "prohibía la especialización.",
     "distribuía el trabajo entre aldeas.", "C"),
    ("Adam Smith, en La riqueza de las naciones (1776), explicó:",
     "cómo la división del trabajo aumenta la productividad.",
     "el funcionamiento del galeón de Manila.",
     "el quinto real colonial.",
     "la amalgamación de la plata.", "D"),
    ("El ferrocarril transformó la economía porque:",
     "encareció el transporte de mercancías.",
     "redujo costos y tiempos, ampliando los mercados.",
     "eliminó los puertos.",
     "sustituyó a las fábricas.", "A"),
    ("El proletariado era la clase que:",
     "poseía las fábricas.",
     "vendía su trabajo a cambio de un salario.",
     "cobraba el diezmo.",
     "dirigía los sindicatos patronales.", "B"),
    ("La respuesta obrera a las duras condiciones de trabajo fue:",
     "comprar fábricas.",
     "organizar sindicatos y exigir leyes sociales.",
     "volver al trueque.",
     "abandonar las ciudades definitivamente.", "C"),
    ("La Segunda Revolución Industrial (finales del siglo XIX) se apoyó en:",
     "molinos de viento.",
     "velas de barco.",
     "el trueque.",
     "electricidad, acero, petróleo y química.", "D"),
    ("La cadena de montaje de Henry Ford:",
     "produjo autos en serie a menor costo (Modelo T).",
     "inventó el ferrocarril.",
     "mejoró la máquina de vapor.",
     "creó el guano artificial.", "A"),
    ("En la división internacional del trabajo del siglo XIX:",
     "todos los países fabricaban autos.",
     "unos países vendían manufacturas y otros exportaban materias primas.",
     "se prohibió el comercio exterior.",
     "las materias primas valían más que las manufacturas.", "B"),
    ("El Perú se insertó en la economía mundial industrial como:",
     "fabricante de locomotoras.",
     "exportador de manufacturas.",
     "exportador de materias primas (guano, salitre, algodón, azúcar).",
     "banco del mundo.", "C"),
    ("En Piura, productos ligados a los mercados de la época fueron:",
     "sombreros de paja toquilla de Catacaos, jabón de algarrobo y algodón.",
     "autos y electrodomésticos.",
     "acero Bessemer.",
     "locomotoras de vapor.", "D"),
    ("La energía que movió la Primera Revolución Industrial fue:",
     "el carbón.",
     "el uranio.",
     "el sol fotovoltaico.",
     "el gas natural.", "A"),
    ("Una consecuencia urbana de la industrialización fue:",
     "el vaciamiento de la producción mundial.",
     "el éxodo rural y el hacinamiento en ciudades fabriles.",
     "el cierre de las capitales.",
     "la desaparición del salario.", "B"),
]

FILAS_B = [
    ("La Revolución Industrial reemplazó la producción artesanal por la producción en fábricas.", "V"),
    ("La Primera Revolución Industrial se basó principalmente en la electricidad.", "F"),
    ("Adam Smith publicó La riqueza de las naciones en 1776.", "V"),
    ("El ferrocarril encareció el transporte de mercancías y encogió los mercados.", "F"),
    ("La fábrica concentró máquinas, trabajadores y división del trabajo en un solo lugar.", "V"),
    ("El proletariado era dueño de las fábricas y de los capitales.", "F"),
    ("Los sindicatos surgieron para negociar salarios y defender a los trabajadores.", "V"),
    ("El Perú del siglo XIX exportaba manufacturas industriales al mundo.", "F"),
]

JUST_B = {
    1: ("V", "Del taller artesanal a la fábrica mecanizada: ese es el corazón del proceso."),
    2: ("F", "Su energía central fue el carbón. Corrección: la electricidad pertenece a la Segunda Revolución Industrial."),
    3: ("V", "Es la obra fundacional de la economía moderna, con la división del trabajo como idea central."),
    4: ("F", "Ocurrió lo contrario. Corrección: el ferrocarril abarató el transporte y amplió los mercados."),
    5: ("V", "Máquinas, obreros y fases del proceso bajo un mismo techo: la definición de fábrica."),
    6: ("F", "Vendía su trabajo por salario. Corrección: la dueña de fábricas y capitales era la burguesía industrial."),
    7: ("V", "Negociar salarios y jornadas, y empujar leyes sociales, fue su función histórica."),
    8: ("F", "Exportaba materias primas. Corrección: el Perú vendía guano, salitre, algodón y azúcar sin transformar."),
}

ITEMS_C = [
    "La energía central de la Primera Revolución Industrial fue el ____________________.",
    "James Watt mejoró la ____________________ de vapor en 1769.",
    "En ____________________ de las naciones (1776), Adam Smith analizó la división del trabajo.",
    "La organización de los trabajadores para negociar salarios y condiciones se llama ____________________.",
    "Henry Ford aplicó la ____________________ de montaje para producir autos en serie.",
    "En el siglo XIX, el Perú exportaba ____________________ primas como guano, salitre y algodón.",
]

JUST_C = [
    ("carbón", "Alimentó la máquina de vapor que movió las fábricas."),
    ("máquina", "El motor de vapor liberó a la fábrica de depender de los ríos."),
    ("La riqueza", "Obra de 1776: la especialización multiplica la producción."),
    ("sindicato", "Negociar colectivamente salarios y jornadas fue su función."),
    ("cadena", "Fases encadenadas con piezas estándar: producción en serie."),
    ("materias", "Materia prima sin transformar: la posición andina en el comercio mundial."),
]

PARES_D = [
    ("Máquina de vapor", "A. Energía del carbón para la fábrica."),
    ("División del trabajo", "B. Cada obrero realiza una fase del proceso."),
    ("Ferrocarril", "C. Abarató el transporte y amplió los mercados."),
    ("Sindicato", "D. Organización obrera para defender derechos."),
    ("Cadena de montaje", "E. Producción en serie de Ford."),
    ("Proletariado", "F. Clase que vende su trabajo por salario."),
]

D_RESP = ("1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
          "Máquina de vapor (A), división del trabajo (B), ferrocarril (C), sindicato (D), cadena de montaje (E) y proletariado (F). Cada letra se usa una sola vez.")

BLOQUE_E = (
    "Economías en la era industrial (datos de estudio)",
    ["Tipo de economía", "Qué vende al mundo", "Ejemplo del siglo XIX", "Resultado"],
    [("País industrializado", "Manufacturas: telas, máquinas", "Gran Bretaña", "Acumulación de capital e industria"),
     ("País exportador de materias primas", "Abonos, fibras, minerales", "Perú: guano, algodón, salitre", "Ingresos volátiles, poca industria"),
     ("Economía regional artesanal", "Productos locales de calidad", "Piura: sombreros de Catacaos, jabón", "Mercados regionales activos"),
     ("Producción en serie", "Bienes estandarizados", "Estados Unidos tras Ford", "Precio unitario menor")],
    ["¿Qué vendían los países industrializados y qué conseguían a cambio?",
     "¿Qué posición ocupó el Perú en la división internacional del trabajo?",
     "¿Qué productos piuranos conectaron la región con los mercados de la época?",
     "Explica por qué exportar materias primas deja menos beneficios que exportar manufacturas."])

JUST_E = {
    1: ("Manufacturas", "Vendían telas y máquinas; recibían materias primas baratas y dinero: el valor agregado quedaba en su industria."),
    2: ("Exportador de materias primas", "Guano, salitre, algodón y azúcar salían sin transformar hacia las industrias europeas."),
    3: ("Sombreros de paja toquilla de Catacaos y jabón de algarrobo", "Artesanía y pequeña industria local que alcanzaron mercados regionales y externos."),
    4: ("Respuesta esperada",
        "La materia prima se vende barata porque no incorpora transformación; la manufactura incorpora trabajo, máquinas y diseño, y se vende cara. El margen mayor se queda en quien transforma: por eso los países industrializados acumulaban capital y los exportadores de materias primas quedaban con ingresos menores y volátiles."),
}

ITEMS_F = [
    "Un taller produce 80 telas al día con 10 artesanos (8 cada uno); la fábrica con división del trabajo produce 140 con los mismos 10 trabajadores (14 cada uno). Calcula el aumento porcentual y explica en dos pasos por qué ocurre.",
    "Caso: un país exporta guano y compra telas importadas; en un año el precio del guano cae y el de las telas sube. Identifica el problema económico, evalúa las consecuencias para el presupuesto y las familias, y concluye qué debería hacer el país.",
    "Mover una tonelada de mercancía costaba 30 pesos en carreta y 6 pesos en ferrocarril. Calcula el ahorro porcentual y explica qué significa para el alcance de los mercados de una fábrica.",
    "¿Por qué la máquina de vapor liberó a la fábrica de depender de los ríos y permitió instalarla en las ciudades?",
    "Compara el taller artesanal con la fábrica industrial en máquinas, organización del trabajo y precio unitario.",
    "¿Qué lecciones de la Revolución Industrial sirven para pensar la productividad de las empresas peruanas actuales?",
]

JUST_F = {
    1: ("Respuesta esperada",
        "Aumento = (140 − 80) ÷ 80 = 75 %. Paso 1: la división del trabajo especializa a cada obrero en una fase, que aprende y ejecuta más rápido. Paso 2: la máquina y la producción continua eliminan los tiempos muertos del artesano que cambiaba de tarea."),
    2: ("Respuesta esperada",
        "Problema: ingresos que dependen del precio de un producto (renta volátil) mientras se compra lo esencial. Consecuencias: menos ingresos fiscales, encarecimiento de las importaciones, posible déficit. Conclusión razonada: el país debería diversificar su producción y avanzar en la transformación local para no depender de un solo precio."),
    3: ("Respuesta esperada",
        "Ahorro = 30 − 6 = 24 pesos; 24 ÷ 30 = 80 %. Con transporte 80 % más barato, la fábrica puede vender más lejos y comprar insumos de más zonas: el mercado geográfico se amplía y la escala aumenta."),
    4: ("Respuesta esperada",
        "Antes las máquinas se movían con ruedas hidráulicas: la fábrica debía estar junto a un río. El vapor, alimentado por carbón transportable, funciona en cualquier lugar: por eso las fábricas se instalaron en las ciudades, cerca de trabajadores, bancos y clientes."),
    5: ("Respuesta esperada",
        "Taller: herramientas manuales, un artesano domina todo el proceso, piezas singulares y precio alto. Fábrica: máquinas de vapor o electricidad, división del trabajo por fases, producción en serie y precio unitario menor. La escala y la especialización son la diferencia decisiva."),
    6: ("Respuesta esperada",
        "Que la especialización y la buena organización multiplican la productividad sin contratar más gente, que abaratar el transporte abre mercados (por eso las carreteras y puertos importan) y que una economía que solo vende lo sin transformar se queda con la parte menor del valor."),
}


def sol_cuest():
    return sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C, D_RESP,
                          JUST_E, JUST_F)


def cuestionario_body():
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (la máquina de vapor y el carbón como energía de la Primera Revolución Industrial, la fábrica y la división del trabajo frente al taller artesanal, el ferrocarril y los mercados, las clases sociales y los sindicatos, la Segunda Revolución Industrial con electricidad y cadena de montaje, y la división internacional del trabajo que puso al Perú y a Piura como exportadores de materias primas) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los cálculos son ejemplos de estudio; los referentes históricos (Watt 1769, Smith 1776, Liverpool-Manchester 1830, Bessemer 1856, Marx y Engels 1848, Ford 1908-1913) son de carácter general según la bibliografía. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: atribuir la electricidad a la Primera Revolución Industrial, creer que el proletariado era dueño de las fábricas, olvidar que el ferrocarril abarató el transporte, pensar que el Perú exportaba manufacturas y desconocer los productos piuranos de la época (sombreros de Catacaos, jabón de algarrobo, algodón).")
    return tpl.cuestionario_body(CUE_A, FILAS_B, ITEMS_C, PARES_D, BLOQUE_E,
                                ITEMS_F, sol_cuest(), obs)
