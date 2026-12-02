#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 02 de 3.º de secundaria — Economía del Tahuantinsuyo: separata y
cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "02"
NOMBRE = "Economía del Tahuantinsuyo"
CARPETA = "02_ECONOMIA_DEL_TAHUANTINSUYO"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La organización económica del Tahuantinsuyo.</strong> El Estado inca administraba el territorio a través del ayllu; el ayllu explotaba varios pisos ecológicos a la vez; el trabajo colectivo alimentaba almacenes estatales que redistribuían la producción. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="330" viewBox="0 0 780 330" role="img" aria-label="Organización económica del Tahuantinsuyo">
        <defs>
          <marker id="m32a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="290" y="16" width="200" height="46" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="36" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">ESTADO INCA</text>
        <text x="390" y="52" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">planifica, almacena y redistribuye</text>
        <line x1="390" y1="62" x2="390" y2="96" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32a)"/>
        <rect x="290" y="98" width="200" height="44" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="390" y="118" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">CUATRO SUYOS</text>
        <text x="390" y="132" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Chinchaysuyu · Antisuyu · Contisuyu · Collasuyu</text>
        <line x1="390" y1="142" x2="390" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32a)"/>
        <rect x="290" y="178" width="200" height="44" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="390" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">AYLLU</text>
        <text x="390" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">comunidad con tierras y antepasados comunes</text>
        <line x1="290" y1="200" x2="232" y2="200" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32a)"/>
        <rect x="30" y="178" width="200" height="44" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="130" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">PISOS ECOLÓGICOS</text>
        <text x="130" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">costa, yunga, quechua, suni, puna</text>
        <line x1="490" y1="200" x2="548" y2="200" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32a)"/>
        <rect x="550" y="178" width="200" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="650" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">TRABAJO COLECTIVO</text>
        <text x="650" y="212" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">ayni · minka · mita</text>
        <line x1="650" y1="222" x2="650" y2="258" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32a)"/>
        <line x1="130" y1="222" x2="130" y2="258" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32a)"/>
        <line x1="390" y1="222" x2="390" y2="258" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32a)"/>
        <rect x="90" y="260" width="600" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">QULLQAS Y TAMBOS → RECIPROCIDAD Y REDISTRIBUCIÓN</text>
        <text x="390" y="299" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">el almacén estatal reparte en fiestas, campañas y años de mala cosecha, con registro en quipus</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema anterior terminó con la secuencia andina iniciada en Caral. Este tema estudia su eslabón más alto: el <strong>Tahuantinsuyo</strong>, el Estado inca que organizó el territorio más extenso de la América antigua y que desarrolló una forma de economía muy distinta de la nuestra: <strong>sin mercado, sin moneda y sin comercio de especulación</strong>, pero capaz de alimentar a millones de personas, sostener ejércitos, construir caminos y proteger a las comunidades en los años de mala cosecha.",
        "Para el estudiante peruano, este tema es el corazón de la historia económica nacional: el Tahuantinsuyo demuestra que una economía puede organizarse sobre la <strong>reciprocidad</strong> (dar y recibir entre familias), la <strong>redistribución</strong> (almacenar y repartir desde el Estado) y el <strong>trabajo colectivo</strong> (ayni, minka y mita). Esas instituciones sobreviven en formas de ayuda comunal que aún se practican en la sierra piurana y en todo el Perú andino.",
    ]
    proposito = [
        "Describir el ayllu como unidad económica básica del Tahuantinsuyo y su uso de los pisos ecológicos.",
        "Distinguir el ayni, la minka y la mita como formas de trabajo colectivo y obligatorio.",
        "Explicar la reciprocidad y la redistribución como alternativa a la economía de mercado sin moneda.",
        "Valorar el Qhapaq Ñan, los tambos y los quipus como infraestructura económica y registro del Estado inca.",
    ]
    desarrollo = [
        ("3.1 El Tahuantinsuyo y el ayllu", [
            "El <strong>Tahuantinsuyo</strong> —«el territorio de las cuatro partes», en quechua— fue el Estado que los incas organizaron desde el Cusco a partir del siglo XV, con los cuatro suyos (Chinchaysuyu, Antisuyu, Contisuyu y Collasuyu). Su unidad económica básica no era la empresa ni el individuo, sino el <strong>ayllu</strong>: la comunidad de familias que se reconocían un antepasado común, poseían las tierras en común y se ayudaban entre sí. Cada ayllu era dirigido por un <strong>curaca</strong>, que organizaba el trabajo, repartía las tierras y actuaba como enlace con el Estado.",
            "El ayllu tenía tres funciones económicas: asignar las tierras de cultivo a cada familia según sus necesidades, organizar el trabajo colectivo y cuidar el cumplimiento de las obligaciones con el Estado. Por eso los historiadores económicos —John Murra, María Rostworowski, Waldemar Espinoza Soriano— lo llaman la <strong>célula de la economía andina</strong>: el Tahuantinsuyo entero se sostenía sobre millones de ayllus que producían, almacenaban y trabajaban en colectivo.",
        ]),
        ("3.2 Los pisos ecológicos y el archipiélago vertical", [
            "El territorio andino es una escalera de <strong>pisos ecológicos</strong>: la costa (pescado, sal, algodón, ají y frutales), la yunga (frutas y coca), la quechua (maíz de las laderas templadas), la suni y la puna (papa, quinua, pastos y camélidos). Ningún piso produce todo; por eso los ayllus practicaron el que John Murra llamó <strong>control vertical de un máximo de pisos ecológicos</strong> o <strong>archipiélago vertical</strong>: una misma comunidad mantenía colonos y chacras en varios pisos a la vez, y su producción se reunía como si fuera un archipiélago de islas productivas.",
            "Esta estrategia explicaba la variedad sin necesidad de mercados: el ayllu que controlaba costa y puna tenía pescado, algodón, papa y carne sin comprar nada. El intercambio entre pisos se daba dentro del propio ayllu o por <strong>reciprocidad</strong> entre comunidades vecinas, y los camélidos (llamas) servían como animales de carga para mover los productos entre pisos. La economía andina resolvía el problema de la variedad con la <strong>geografía administrada</strong>, no con el precio.",
        ]),
        ("3.3 Tierras y trabajo: ayni, minka, mita y mitmac", [
            "Las tierras se dividían en tres categorías: las del <strong>Sol</strong> (para sostener al culto y a los sacerdotes), las del <strong>Inca</strong> (para el Estado y sus campañas) y las del <strong>ayllu</strong> (para las familias). Todos cultivaban primero las tierras del Sol y del Inca con fiestas y trabajo colectivo, y después las propias; ese orden era la forma que tomaba el tributo andino: un <strong>impuesto pagado en trabajo</strong>, no en dinero.",
            "El trabajo tenía instituciones propias. El <strong>ayni</strong> es la ayuda recíproca entre familias: hoy siembro contigo, mañana tú siembras conmigo; se devuelve en la misma forma. La <strong>minka</strong> es el trabajo comunal para un beneficio de todos: limpiar un canal, construir una casa para una familia necesitada o mantener el camino. La <strong>mita</strong> es el turno de trabajo que cada ayllu enviaba al Estado, por rotación, para construir caminos, servir en los tambos o trabajar las tierras estatales; los trabajadores de la mita eran alimentados y vestidos por el Estado. Finalmente, el <strong>mitmac</strong> (o mitimaes) trasladaba familias enteras de un territorio a otro para poblar zonas nuevas, reforzar la producción de un piso ecológico o consolidar el control político.",
        ]),
        ("3.4 Reciprocidad y redistribución: una economía sin mercado ni moneda", [
            "El Tahuantinsuyo <strong>no usaba moneda</strong> y <strong>no tenía mercados</strong> en el sentido que se estudia en 2.º de secundaria: no había precios que fluctuaran ni comerciantes profesionales que especularan. El intercambio funcionaba mediante <strong>reciprocidad</strong>: quien recibía ayuda o bienes estaba obligado a devolverlos en la misma forma y magnitud, y el Estado recompensaba el trabajo con festines, alimentos, tejidos y chicha. La reciprocidad no era caridad: era una <strong>obligación económica</strong> que ataba a las familias, a los curacas y al Estado.",
            "La segunda institución era la <strong>redistribución</strong>. La producción de las tierras del Inca y del Sol, y los tributos en trabajo, se guardaban en los <strong>qullqas</strong> (almacenes estatales) repartidos por el territorio. Desde allí el Estado redistribuía: alimentaba al ejército en campaña, sostenía a los trabajadores de la mita, financiaba las fiestas y, sobre todo, <strong>protegía a las comunidades en los años de mala cosecha</strong>: abrir un qullqa era la política económica contra el hambre. Para los historiadores, el Tahuantinsuyo es el ejemplo más grande de planificación estatal de la América antigua.",
        ]),
        ("3.5 Infraestructura y registro: Qhapaq Ñan, tambos, chasquis y quipus", [
            "Nada de esto funcionaría sin <strong>infraestructura y registro</strong>. El <strong>Qhapaq Ñan</strong> (camino principal andino) unía el territorio con más de 30 000 kilómetros de caminos, puentes y escalinatas, y fue declarado Patrimonio Mundial por la Unesco en 2014. A lo largo del camino se ubicaban los <strong>tambos</strong>: depósitos con alimentos y alojamiento para el ejército, los funcionarios y los viajeros oficiales, cada uno a un día de marcha del siguiente.",
            "La información viajaba a pie: los <strong>chasquis</strong> eran corredores de relevo que transmitían mensajes de memoria y movían los quipus de estación en estación a gran velocidad. El <strong>quipu</strong> —cuerdas con nudos de distintos tipos y colores— era el <strong>registro contable del Estado inca</strong>: censos de población, conteos de rebaños de llamas y alpacas, inventarios de los qullqas y cuentas de los tributos en trabajo. Los administradores incas, los <strong>quipucamayos</strong>, eran los contadores oficiales del imperio. Completaban el sistema las obras hidráulicas: <strong>andenes</strong> (terrazas de cultivo en las laderas), canales y los <strong>waru waru</strong> (camellones de cultivo rodeados de agua que protegían de las heladas alrededor del lago Titicaca).",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Las tres formas de trabajo colectivo",
        ["Aspecto", "Ayni", "Minka", "Mita"],
        [18, 27, 27, 28],
        [
            ("Quién participa", "Familias que se ayudan entre sí.", "Miembros del ayllu y vecinos.", "Turnos rotativos de cada ayllu."),
            ("A quién beneficia", "A las dos familias ayudadas.", "A toda la comunidad.", "Al Estado (camino, tambo, tierras)."),
            ("Qué obligación genera", "Devolver la ayuda en la misma forma.", "Participación por compromiso comunal.", "Servicio por rotación, alimentado por el Estado."),
            ("Ejemplo", "Hoy siembro contigo; mañana tú conmigo.", "Limpiar el canal o el camino del ayllu.", "Construir un tramo del Qhapaq Ñan."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Pisos ecológicos y producción",
            ["Piso ecológico", "Productos típicos", "Estrategia del ayllu"],
            [22, 40, 38],
            [
                ("Costa", "Pescado, sal, algodón, ají, frutales.", "Colonias de pescadores y campos costeros."),
                ("Yunga", "Frutas y coca.", "Chacras de altura templada baja."),
                ("Quechua", "Maíz de laderas templadas.", "Tierras de cultivo principal del ayllu."),
                ("Suni y puna", "Papa, quinua, pastos.", "Camélidos: llamas y alpacas para carga, carne y lana."),
            ]),
        (
            "Cuadro comparativo 3. Economía inca y economía de mercado actual",
            ["Criterio", "Tahuantinsuyo", "Economía actual"],
            [20, 40, 40],
            [
                ("Moneda", "No existía.", "Sol peruano y dinero electrónico."),
                ("Intercambio", "Reciprocidad y redistribución.", "Compra y venta con precios."),
                ("Trabajo", "Ayni, minka y mita por rotación.", "Empleo con salario."),
                ("Almacén", "Qullqas y tambos estatales.", "Empresas, mercados y reservas."),
                ("Registro", "Quipus y quipucamayos.", "Boletas, libros y estadística."),
            ]),
        (
            "Cuadro comparativo 4. Piura y el Tahuantinsuyo",
            ["Aspecto", "Qué ocurrió", "Huella económica"],
            [22, 39, 39],
            [
                ("Anexión tardía", "El Estado inca integró la región en la época de Huayna Cápac.", "Organización del trabajo y control de los valles."),
                ("Pueblos locales", "Los Tallán de la costa y las comunidades de la sierra.", "Agricultura de valle, pesca y trueque."),
                ("Qhapaq Ñan en Piura", "Ramales altos en Ayabaca y Huancabamba.", "Caminos, tambos y conexión con el norte."),
                ("Mitmac", "Colonias trasladadas para poblar y producir.", "Mezcla de poblaciones y técnica agrícola andina."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: la figura muestra el ciclo completo de la economía inca. La producción de los pisos ecológicos entraba a los qullqas; de allí salían tres flujos: el sostén del ejército y del trabajo estatal, el abastecimiento de fiestas y reciprocidades y la protección en los años de mala cosecha. El quipu cerraba el ciclo registrando entradas y salidas. Sin almacenes ni registro, la redistribución sería imposible: el almacén es la política económica del Estado inca.",
    ]
    peru = [
        "El Qhapaq Ñan fue declarado Patrimonio Mundial de la Unesco en 2014 como «Qhapaq Ñan, sistema vial andino», y el Ministerio de Cultura mantiene programas de investigación y puesta en valor de sus tramos. La investigación académica peruana —en especial los trabajos de John Murra, María Rostworowski y Waldemar Espinoza Soriano— reconstruyó la lógica económica andina: reciprocidad, redistribución, archipiélago vertical y trabajo por mita. El ayni y la minka siguen practicándose en muchas comunidades campesinas del Perú, lo que convierte este tema en historia económica viva.",
    ]
    piura = [
        "En Piura la huella inca es la más reciente de las culturas prehispánicas: la región fue incorporada al Tahuantinsuyo en la época de Huayna Cápac, en las últimas campañas de expansión hacia el norte. Los <strong>Tallán</strong> de la costa piurana y las comunidades de la sierra conservaban su economía de valle, pesca y trueque, ahora integrada a la organización imperial: tierras y trabajo organizados, caminos y tambos.",
        "El legado más visible está en la sierra: los ramales del <strong>Qhapaq Ñan en las provincias de Ayabaca y Huancabamba</strong> —tramos de camino, escalinatas y asientos de tambos— conectaban la costa piurana con la sierra norte y con el corazón del imperio. El estudiante piurano puede leer este tema como un mapa: el ayni de las chacras, la minka que abre un canal en las comunidades altoandinas y el respeto por los caminos antiguos son la continuidad local de las instituciones económicas del Tahuantinsuyo.",
    ]
    ejercicios = [
        ejercicio_res(1, "Clasificar trabajos: ayni, minka o mita",
                      "Clasifica cada situación como ayni (A), minka (M) o mita (T): (a) dos familias se ayudan a cosechar y se devuelven la ayuda; (b) el ayllu envía un turno de trabajadores a construir un tramo de camino; (c) toda la comunidad limpia el canal de riego; (d) un turno de servidores sostiene los abastecimientos de un tambo.",
                      ["(a) Ayni: ayuda recíproca entre familias que se devuelve.",
                       "(b) Mita: turno enviado al Estado para una obra pública.",
                       "(c) Minka: trabajo comunal para el beneficio de todos.",
                       "(d) Mita: el tambo es infraestructura del Estado."],
                      "(a) A; (b) T; (c) M; (d) T. El criterio: quién se beneficia y quién devuelve el trabajo."),
        ejercicio_res(2, "El ayllu y los pisos ecológicos",
                      "Un ayllu mantiene colonias en la costa, la quechua y la puna. Enumera tres productos que obtiene de cada piso y explica qué ventaja tiene el archipiélago vertical frente a depender de un solo piso.",
                      ["Costa: pescado, sal y algodón. Quechua: maíz de laderas. Puna: papa, quinua, carne y lana de camélidos.",
                       "Ventaja: el ayllu reúne la variedad sin comprarla; si un piso falla por sequía o helada, los otros sostienen a la comunidad."],
                      "Con tres pisos el ayllu obtiene pescado, maíz y papa sin mercado ni moneda: la geografía administrada reemplaza al intercambio de compra y venta."),
        ejercicio_res(3, "La redistribución con cifras de estudio",
                      "Un qullqa recibe en la temporada 400 unidades de papa y entrega 120 al ejército en campaña, 80 a los trabajadores de la mita y 60 a familias afectadas por heladas. ¿Cuántas unidades quedan almacenadas y qué función cumple la reserva?",
                      ["Entregas: 120 + 80 + 60 = 260 unidades.",
                       "Reserva: 400 − 260 = 140 unidades."],
                      "Quedan 140 unidades: la reserva protege contra el hambre en el siguiente año malo y sostiene nuevos turnos de trabajo. El almacén es la política económica del Estado inca."),
        ejercicio_res(4, "Razonar: ¿cómo funcionaba una economía sin moneda?",
                      "Explica por qué el Tahuantinsuyo pudo funcionar sin moneda y sin mercados, y qué instituciones reemplazaban al precio y al dinero.",
                      ["El precio lo reemplazaba la obligación recíproca: cada trabajo y cada entrega generaban una devolución equivalente, medida por costumbre.",
                       "El dinero lo reemplazaban el almacenamiento y la redistribución: el qullqa era el «tesoro» del Estado y el tributo se pagaba en trabajo.",
                       "El registro en quipus hacía auditable el sistema: entradas, salidas y obligaciones quedaban anotadas."],
                      "La reciprocidad (con su obligación de devolver), la redistribución (almacenar y repartir) y el registro (quipus) cumplieron las funciones del dinero y del precio: coordinar la producción y el consumo sin mercado."),
    ]
    sintesis = [
        "El Tahuantinsuyo fue un Estado planificador sin moneda ni mercados: coordinaba la economía con reciprocidad, redistribución y trabajo colectivo.",
        "El ayllu era la célula económica: tierras comunes, ayuda mutua, curacas y colonias en varios pisos ecológicos (archipiélago vertical).",
        "El ayni (reciprocidad familiar), la minka (trabajo comunal) y la mita (turno para el Estado) eran las instituciones del trabajo andino.",
        "Los qullqas y tambos, abastecidos por el tributo en trabajo, permitían redistribuir en fiestas, campañas y años de mala cosecha.",
        "El Qhapaq Ñan, los chasquis y los quipus eran la infraestructura y el registro contable del Estado; en Piura quedan ramales en Ayabaca y Huancabamba.",
    ]
    glosario = [
        ("Tahuantinsuyo", "Territorio de las cuatro partes: el Estado inca con centro en el Cusco."),
        ("Ayllu", "Comunidad de familias con antepasado y tierras comunes; unidad económica básica andina."),
        ("Curaca", "Autoridad del ayllu que organizaba el trabajo y actuaba como enlace con el Estado."),
        ("Piso ecológico", "Cada franja del territorio andino con clima y productos propios."),
        ("Archipiélago vertical", "Estrategia de un ayllu de explotar varios pisos ecológicos a la vez (concepto de John Murra)."),
        ("Ayni", "Ayuda recíproca entre familias que se devuelve en la misma forma."),
        ("Minka", "Trabajo comunal para un beneficio de todos."),
        ("Mita", "Turno rotativo de trabajo que cada ayllu enviaba al Estado, alimentado por este."),
        ("Mitmac", "Traslado de familias enteras a otros territorios para poblar y producir."),
        ("Reciprocidad", "Obligación económica de devolver en la misma forma lo recibido."),
        ("Redistribución", "Almacenar la producción en el Estado y repartirla según necesidades y campañas."),
        ("Qullqa", "Almacén estatal de alimentos y bienes del Tahuantinsuyo."),
        ("Tambo", "Depósito y alojamiento del Qhapaq Ñan, a un día de marcha del siguiente."),
        ("Chasqui", "Corredor de relevo que transmitía mensajes y quipus a gran velocidad."),
        ("Quipu", "Cuerdas con nudos usadas como registro contable del Estado inca."),
        ("Quipucamayo", "Administrador oficial encargado de llevar y leer los quipus."),
        ("Qhapaq Ñan", "Red vial andina de más de 30 000 kilómetros, Patrimonio Mundial de la Unesco (2014)."),
        ("Andenes", "Terrazas de cultivo construidas en las laderas andinas."),
    ]
    biblio = [
        "Murra, J. V. (1975). <em>Formaciones económicas y políticas del mundo andino</em>. Instituto de Estudios Peruanos. Concepto de control vertical de pisos ecológicos.",
        "Rostworowski, M. (2001). <em>Historia del Tahuantinsuyo</em>. Instituto de Estudios Peruanos. Organización económica y política del Estado inca.",
        "Espinoza Soriano, W. (1987). <em>Los incas: economía, sociedad y Estado</em>. Amaru Editores. Panorama de la economía del Tahuantinsuyo.",
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulo introductorio sobre las formas de organizar una economía.",
        "Ministerio de Cultura del Perú. Programa Qhapaq Ñan — Sistema Vial Andino (referencia institucional general).",
        "Unesco (2014). Ficha de «Qhapaq Ñan, sistema vial andino», Patrimonio Mundial (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El ciclo de la redistribución inca (esquema didáctico).</strong> La producción entra al qullqa y sale hacia tres usos; el quipu registra cada flujo. Esquema elaborado para la clase; los montos son datos de estudio, no estadística oficial.</figcaption>
      <svg width="780" height="340" viewBox="0 0 780 340" role="img" aria-label="Ciclo de la redistribución inca">
        <defs>
          <marker id="m32b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="40" y="40" width="200" height="54" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="140" y="62" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">PRODUCCIÓN</text>
        <text x="140" y="80" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">tierras del Sol, del Inca y del ayllu</text>
        <line x1="240" y1="67" x2="310" y2="67" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m32b)"/>
        <rect x="312" y="34" width="180" height="66" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="2"/>
        <text x="402" y="56" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#8a5a13">QULLQA</text>
        <text x="402" y="74" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">almacén estatal</text>
        <text x="402" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">registro en quipus</text>
        <line x1="492" y1="55" x2="562" y2="30" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m32b)"/>
        <line x1="492" y1="67" x2="562" y2="67" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m32b)"/>
        <line x1="492" y1="80" x2="562" y2="106" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m32b)"/>
        <rect x="564" y="12" width="200" height="40" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="664" y="30" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">1. Ejército y mita</text>
        <text x="664" y="45" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">sostiene campañas y turnos de trabajo</text>
        <rect x="564" y="50" width="200" height="40" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="664" y="68" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">2. Fiestas y reciprocidades</text>
        <text x="664" y="83" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">devuelve el trabajo de los ayllus</text>
        <rect x="564" y="88" width="200" height="40" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="664" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">3. Años de mala cosecha</text>
        <text x="664" y="121" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">protege a las comunidades del hambre</text>
        <path d="M664 128 L664 176 L420 176 L420 132" fill="none" stroke="#3c6e3c" stroke-width="1.6" stroke-dasharray="5,4" marker-end="url(#m32b)"/>
        <rect x="230" y="150" width="190" height="52" rx="8" fill="#eef2f7" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="325" y="170" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">REGISTRO EN QUIPUS</text>
        <text x="325" y="186" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">entradas, salidas y obligaciones</text>
        <rect x="60" y="210" width="660" height="100" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="390" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#4a5361">Ciclo de la redistribución: producir → almacenar → repartir → registrar.</text>
        <text x="390" y="260" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Ejemplo con datos de estudio: entra 400; salen 120 al ejército, 80 a la mita y 60 a las heladas; quedan 140 de reserva.</text>
        <text x="390" y="284" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
        <text x="80" y="332" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">El qullqa abierto en un año malo era la política económica contra el hambre: almacén y registro son la base de la redistribución.</text>
      </svg>
    </figure>'''


# =====================================================================
# CUESTIONARIO
# =====================================================================
CUE_A = [
    ("El Tahuantinsuyo significa «territorio de las cuatro partes» y estuvo organizado en:",
     "cuatro imperios rivales.",
     "cuatro provincias con centro en Piura.",
     "cuatro Estados con centro en Lima.",
     "cuatro suyos con centro en el Cusco.", "D"),
    ("La unidad económica básica del mundo andino era:",
     "la empresa individual.",
     "el banco del Estado.",
     "el ayllu.",
     "la encomienda.", "C"),
    ("El «archipiélago vertical» descrito por John Murra consiste en:",
     "construir islas artificiales en el Titicaca.",
     "explotar varios pisos ecológicos a la vez desde el mismo ayllu.",
     "comerciar por mar entre islas.",
     "dividir el ayllu en cuatro partes.", "B"),
    ("El ayni es:",
     "el turno de trabajo para el Estado.",
     "el impuesto pagado en monedas.",
     "la ayuda recíproca entre familias que se devuelve en la misma forma.",
     "el traslado de familias a otro territorio.", "C"),
    ("La mita incaica se caracterizaba por:",
     "pagar un salario en moneda de plata.",
     "ser un turno rotativo de trabajo al servicio del Estado, alimentado por este.",
     "solo aplicarse a la pesca.",
     "ser voluntaria y sin registro.", "B"),
    ("El mitmac (mitimaes) consistió en:",
     "trasladar familias enteras a otros territorios para poblar y producir.",
     "enviar jóvenes a estudiar al Cusco.",
     "intercambiar esposas entre ayllus.",
     "pagar tributo con tejidos.", "A"),
    ("Las tierras en el Tahuantinsuyo se dividían en:",
     "tierras privadas, tierras fiscales y tierras extranjeras.",
     "tierras de venta, de alquiler y de regalo.",
     "tierras urbanas, rurales y mineras.",
     "tierras del Sol, del Inca y del ayllu.", "D"),
    ("La redistribución inca se sostenía sobre:",
     "los mercados de Lima y Portobelo.",
     "los qullqas (almacenes estatales) y los tambos.",
     "las monedas depositadas en templos.",
     "los préstamos bancarios.", "B"),
    ("El quipu era:",
     "un instrumento musical ceremonial.",
     "una cuerda para tejer tocados.",
     "el registro contable del Estado inca: censos, rebaños y almacenes.",
     "una moneda de cuerdas tejidas.", "C"),
    ("Los chasquis:",
     "eran sacerdotes del Sol.",
     "guardaban los qullqas.",
     "corrieron el Qhapaq Ñan transmitiendo mensajes y quipus por relevos.",
     "eran artesanos de oro.", "C"),
    ("El Qhapaq Ñan, red vial andina declarada Patrimonio Mundial en 2014, supera los:",
     "30 000 kilómetros de caminos.",
     "300 kilómetros de caminos.",
     "3 000 metros de altura.",
     "30 puertos de mar.", "A"),
    ("Los andenes y los waru waru eran:",
     "terrazas de cultivo y camellones rodeados de agua contra las heladas.",
     "plazas ceremoniales de la costa.",
     "tumbas de los curacas.",
     "monedas de piedra.", "A"),
    ("En la economía inca, el intercambio entre familias y el Estado se regulaba principalmente por:",
     "precios fluctuantes fijados por comerciantes.",
     "subastas públicas.",
     "contratos escritos en tablillas.",
     "la obligación recíproca de devolver en la misma forma.", "D"),
    ("En Piura, la huella del Tahuantinsuyo incluye:",
     "una capital imperial en Paita.",
     "ramales del Qhapaq Ñan en Ayabaca y Huancabamba.",
     "qullqas de oro fundidos por los españoles.",
     "ninguna huella, porque el inca no llegó al norte.", "B"),
]

FILAS_B = [
    ("El Tahuantinsuyo usaba moneda de cobre para sus intercambios internos.", "F"),
    ("El ayllu poseía las tierras en común y se ayudaba mediante la reciprocidad.", "V"),
    ("La minka era el trabajo comunal para un beneficio de todos, como limpiar un canal.", "V"),
    ("En el Tahuantinsuyo los trabajadores de la mita pagaban por trabajar.", "F"),
    ("Los qullqas permitían al Estado proteger a las comunidades en los años de mala cosecha.", "V"),
    ("El quipucamayo era el administrador oficial encargado de los quipus.", "V"),
    ("La economía inca dependía de mercados con precios que fluctuaban.", "F"),
    ("En Piura, los ramales del Qhapaq Ñan en Ayabaca y Huancabamba conectaban la costa con la sierra.", "V"),
]

JUST_B = {
    1: ("F", "El Tahuantinsuyo no usaba moneda. Corrección: coordinaba la economía con reciprocidad, redistribución y tributo en trabajo."),
    2: ("V", "El ayllu es la comunidad de familias con antepasado y tierras comunes; la ayuda mutua es su norma."),
    3: ("V", "La minka reúne al ayllu para obras de beneficio común: canales, caminos, casas."),
    4: ("F", "El Estado alimentaba y vestía a los trabajadores de la mita. Corrección: servían por turno rotativo y recibían sostén estatal."),
    5: ("V", "Abrir los qullqas en los años malos era la política económica contra el hambre."),
    6: ("V", "El quipucamayo llevaba y leía los quipus: era el contador oficial del imperio."),
    7: ("F", "No existían mercados ni precios fluctuantes. Corrección: el intercambio se regulaba por reciprocidad y redistribución."),
    8: ("V", "Los ramales altoandinos de Piura formaban parte de la red vial imperial hacia el norte."),
}

ITEMS_C = [
    "La comunidad de familias con tierras y antepasado comunes se llama ____________________.",
    "El turno rotativo de trabajo enviado al Estado se llama ____________________.",
    "El almacén estatal de alimentos del Tahuantinsuyo se llama ____________________.",
    "Las cuerdas con nudos usadas como registro contable se llaman ____________________.",
    "La ayuda recíproca entre familias que se devuelve en la misma forma se llama ____________________.",
    "La red vial andina se llama ____________________ y fue declarada Patrimonio Mundial en 2014.",
]

JUST_C = [
    ("ayllu", "Unidad económica básica andina: tierras comunes, ayuda mutua y curaca."),
    ("mita", "Turno rotativo al servicio del Estado, alimentado y vestido por este."),
    ("qullqa", "Almacén estatal desde el que el Estado redistribuía la producción."),
    ("quipus", "Registro contable andino: censos, rebaños, inventarios y tributos."),
    ("ayni", "Reciprocidad entre familias: hoy siembro contigo, mañana tú conmigo."),
    ("Qhapaq Ñan", "Red vial de más de 30 000 kilómetros; Patrimonio Mundial de la Unesco (2014)."),
]

PARES_D = [
    ("Ayni", "A. Ayuda recíproca entre familias que se devuelve."),
    ("Minka", "B. Trabajo comunal para beneficio de todos."),
    ("Mita", "C. Turno rotativo de trabajo al servicio del Estado."),
    ("Qullqa", "D. Almacén estatal de alimentos."),
    ("Chasqui", "E. Corredor de relevo del Qhapaq Ñan."),
    ("Quipu", "F. Registro contable de cuerdas con nudos."),
]

D_RESP = ("1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
          "Ayni (A), minka (B), mita (C), qullqa (D), chasqui (E) y quipu (F). Cada letra se usa una sola vez.")

BLOQUE_E = (
    "Producción por piso ecológico de un ayllu (datos de estudio)",
    ["Piso ecológico", "Producto", "Unidades en la temporada", "Destino"],
    [("Costa", "Pescado seco", "300", "Consumo del ayllu y qullqa"),
     ("Quechua", "Maíz", "500", "Consumo, qullqa y fiestas"),
     ("Suni", "Papa", "400", "Consumo y qullqa"),
     ("Puna", "Lana de alpaca", "120", "Tejidos estatales y trueque")],
    ["¿Qué piso aporta el producto que sostiene a los tejedores del Estado?",
     "¿Cuántas unidades de alimentos (pescado, maíz y papa) produce el ayllu en la temporada?",
     "Si la cosecha de papa cae a la mitad por una helada, ¿de qué piso puede venir el alimento de reemplazo?",
     "Explica por qué el ayllu con cuatro pisos es más seguro que uno con un solo piso."])

JUST_E = {
    1: ("La puna", "La lana de alpaca (120 unidades) va a los tejidos estatales: sostiene la actividad textil del Estado."),
    2: ("1 200 unidades", "300 + 500 + 400 = 1 200 unidades de alimentos entre pescado seco, maíz y papa."),
    3: ("De la costa y la quechua", "El pescado seco (300) y el maíz (500) pueden reemplazar parte de la papa perdida: el archipiélago vertical distribuye el riesgo."),
    4: ("Respuesta esperada",
        "Porque la diversidad de pisos protege contra sequías y heladas: si un piso falla, los otros sostienen al ayllu; además reúne variedad de productos sin mercado ni moneda."),
}

ITEMS_F = [
    "Un curaca organiza la siembra del año. Explica qué decisión tomaría el ayllu sobre las tierras del Sol y del Inca y qué orden de cultivo seguiría, según lo estudiado.",
    "Caso: una helada destruye la cosecha de papa de un ayllu. Identifica el problema económico, las alternativas que ofrece la organización estatal inca y una conclusión razonada.",
    "El Estado inca debe construir un tramo del Qhapaq Ñan y ampliar un qullqa. ¿Qué institución del trabajo usaría y cómo aseguraría que los turnos se sostengan mientras trabajan?",
    "Un quipucamayo anuncia que un qullqa recibe 600 unidades y entrega 150 al ejército, 90 a la mita y 110 a comunidades afectadas por sequía. Calcula la reserva restante y explica su función.",
    "¿Por qué se puede afirmar que el quipu cumplió en los Andes la función que la escritura contable cumplió en Mesopotamia?",
    "El ayni y la minka se practican aún en comunidades del Perú. Explica qué concepto económico moderno conserva el ayni y qué diferencia hay con un empleo asalariado.",
]

JUST_F = {
    1: ("Respuesta esperada",
        "El ayllu cultivaría primero las tierras del Sol y del Inca, con trabajo colectivo y fiestas, y después las tierras propias: ese orden era el tributo andino pagado en trabajo."),
    2: ("Respuesta esperada",
        "Problema: la pérdida de la cosecha amenaza el consumo del año. Alternativas: abrir los qullqas estatales, pedir apoyo recíproco a ayllus vecinos y reubicar colonos en otros pisos. Conclusión: la redistribución convierte la helada de una catástrofe en un riesgo administrable; el Estado planifica el seguro."),
    3: ("Respuesta esperada",
        "Usaría la mita: turnos rotativos de los ayllus, alimentados y vestidos por el Estado, con registro de turnos en quipus; la minka podría reforzar tramos locales de beneficio común."),
    4: ("250 unidades", "600 − (150 + 90 + 110) = 600 − 350 = 250 unidades; la reserva sostiene nuevos turnos, fiestas y el siguiente año malo."),
    5: ("Respuesta esperada",
        "Ambos convierten la administración del excedente en información precisa y auditable: la tablilla cuneiforme registró granos y deudas en Mesopotamia; el quipu registró censos, rebaños y almacenes en los Andes; ambos sostienen el tributo y la planificación."),
    6: ("Respuesta esperada",
        "El ayni conserva la reciprocidad: la ayuda se devuelve en la misma forma, sin salario ni contrato. En un empleo asalariado existe contrato, salario en moneda y jerarquía de empresa; el ayni funciona por compromiso comunal y obligación de devolver."),
}


def sol_cuest():
    return sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C, D_RESP,
                          JUST_E, JUST_F)


def cuestionario_body():
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (el ayllu y los pisos ecológicos, las instituciones del trabajo ayni-minka-mita, la reciprocidad y la redistribución, la infraestructura y el registro con Qhapaq Ñan, tambos y quipus, y las huellas del Tahuantinsuyo en Piura) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los datos de qullqas y pisos ecológicos son cifras de estudio para la clase, no estadísticas ni arqueología oficial; los referentes históricos (Murra, Rostworowski, Espinoza Soriano, Unesco 2014) son de carácter general según la bibliografía. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir ayni con mita (la devolución recíproca frente al turno estatal), creer que existió moneda inca, suponer que la mita incaica y la mita minera colonial son lo mismo, olvidar el registro en quipus y pensar que la redistribución era caridad y no una obligación económica.")
    return tpl.cuestionario_body(CUE_A, FILAS_B, ITEMS_C, PARES_D, BLOQUE_E,
                                ITEMS_F, sol_cuest(), obs)
