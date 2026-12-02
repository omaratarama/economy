#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 01 de 3.º de secundaria — Economía de las primeras civilizaciones:
separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "01"
NOMBRE = "Economía de las primeras civilizaciones"
CARPETA = "01_ECONOMIA_DE_LAS_PRIMERAS_CIVILIZACIONES"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La cadena económica de la primera civilización.</strong> La revolución agrícola produce un excedente; el excedente permite alimentar a personas que ya no cultivan; esas personas se especializan; la ciudad concentra el intercambio; el Estado cobra tributo y lo registra. Cada eslabón depende del anterior. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="320" viewBox="0 0 780 320" role="img" aria-label="Cadena económica de la primera civilización">
        <defs>
          <marker id="m31a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="30" y="24" width="180" height="52" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="120" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">REVOLUCIÓN AGRÍCOLA</text>
        <text x="120" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">siembra, domesticación, irrigación</text>
        <line x1="210" y1="50" x2="268" y2="50" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31a)"/>
        <rect x="270" y="24" width="180" height="52" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="360" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">EXCEDENTE</text>
        <text x="360" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">producir más de lo que se consume</text>
        <line x1="450" y1="50" x2="508" y2="50" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31a)"/>
        <rect x="510" y="24" width="200" height="52" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="610" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">DIVISIÓN DEL TRABAJO</text>
        <text x="610" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">artesanos, comerciantes, escribas</text>
        <line x1="610" y1="76" x2="610" y2="122" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31a)"/>
        <rect x="510" y="124" width="200" height="52" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="610" y="146" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#8a5a13">CIUDAD</text>
        <text x="610" y="164" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">centro del intercambio y del poder</text>
        <line x1="510" y1="150" x2="452" y2="150" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31a)"/>
        <rect x="270" y="124" width="180" height="52" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="360" y="146" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">TRIBUTO</text>
        <text x="360" y="164" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">pago de los productores al Estado</text>
        <line x1="270" y1="150" x2="212" y2="150" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31a)"/>
        <rect x="30" y="124" width="180" height="52" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="120" y="146" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">REGISTRO CONTABLE</text>
        <text x="120" y="164" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">tablillas cuneiformes, quipus</text>
        <rect x="30" y="210" width="720" height="76" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="390" y="234" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#4a5361">Idea central: sin excedente no hay especialistas; sin especialistas no hay ciudad;</text>
        <text x="390" y="252" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#4a5361">sin ciudad ni Estado no hay tributo ni contabilidad.</text>
        <text x="390" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">La economía de las primeras civilizaciones nace de la agricultura y se organiza con el registro.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "En 2.º de secundaria se estudió la evolución histórica del intercambio: del trueque al dinero electrónico, y cómo las actividades económicas pasaron de la agricultura a la industria y los servicios. En este grado se estudia la historia económica y la economía peruana, y el camino comienza en el origen mismo de la economía organizada: las <strong>primeras civilizaciones</strong>, las sociedades que, al aprender a producir sus alimentos, transformaron la vida humana para siempre.",
        "Durante casi toda su historia, el ser humano vivió de la recolección y de la caza, trasladándose tras los alimentos. Hace unos diez mil años, en varias regiones del planeta, comunidades humanas comenzaron a <strong>sembrar y domesticar</strong> plantas y animales: fue la revolución agrícola. Ese cambio produjo algo decisivo para la economía: alimentos <strong>suficientes y almacenables</strong>, es decir, un excedente. El excedente alimentó a personas que dejaron de cultivar para dedicarse a otras tareas: tejer, modelar cerámica, comerciar, dirigir, contar y escribir. Así nacieron la división del trabajo, la ciudad, el tributo y la contabilidad.",
    ]
    proposito = [
        "Explicar la revolución agrícola como el origen de la economía organizada y del excedente de alimentos.",
        "Describir cómo el excedente originó la división del trabajo, la especialización y la ciudad.",
        "Comparar la economía de Mesopotamia, Egipto y Caral: ríos, irrigación, tributo y registro contable.",
        "Clasificar ejemplos peruanos y piuranos (Caral, Vicús) dentro de las bases económicas estudiadas.",
    ]
    desarrollo = [
        ("3.1 La revolución agrícola: de recolectar a producir", [
            "Durante milenios el ser humano fue <strong>recolector y cazador</strong>: tomaba de la naturaleza lo que esta ofrecía, sin producirla. La <strong>revolución agrícola</strong> —también llamada neolítica— consistió en aprender a <strong>sembrar</strong> las semillas útiles, <strong>domesticar</strong> animales y conservar la cosecha para el año. En el Creciente Fértil (Mesopotamia, entre los ríos Tigris y Éufrates) se domesticaron el trigo y la cebada; en China, el arroz; en Mesoamérica, el maíz; y en los Andes centrales, la papa, el maíz, el algodón y camélidos como la llama y la alpaca.",
            "Producir alimentos cambió todo: los grupos dejaron de moverse y fundaron <strong>asentamientos permanentes</strong> junto a los ríos y valles, donde construyeron canales de <strong>irrigación</strong> para regar los campos. Con mejores herramientas y agua controlada, una familia podía cosechar más de lo que consumía. Esa diferencia —lo que sobra después de comer y sembrar de nuevo— es el <strong>excedente</strong>, y es la primera gran cifra de la historia económica.",
        ]),
        ("3.2 El excedente y la división del trabajo", [
            "Mientras cada familia producía apenas para sí misma, todos debían ser agricultores. Con el excedente, por primera vez, parte de la comunidad podía <strong>dejar de cultivar</strong> y dedicarse a otras actividades, porque los agricultores la alimentaban. Apareció la <strong>división del trabajo</strong>: unos modelaban cerámica, otros tejían, otros trabajaban los metales, otros intercambiaban productos con aldeas lejanas (comerciantes), otros dirigían los canales y las cosechas (autoridades) y otros registraban lo producido (escribas y contadores).",
            "Esta <strong>especialización</strong> hizo mejores los productos: quien teje todos los días teje mejor que quien teje a veces. Pero también creó la <strong>estratificación social</strong>: no todos poseían tierras ni almacenaban excedente, y los que dirigían y registraban se volvieron grupos con poder. La economía, desde su origen, tiene dos caras: produce riqueza nueva y al mismo tiempo organiza cómo se distribuye y quién la administra.",
        ]),
        ("3.3 Mesopotamia y Egipto: ríos, tributo y escritura contable", [
            "En <strong>Mesopotamia</strong> (actual Irak, entre los ríos Tigris y Éufrates) la irrigación exigía coordinar a miles de personas: de esa necesidad nacieron los <strong>templos y el palacio</strong> como centros económicos, que almacenaban el grano recibido como <strong>tributo</strong> y lo repartían entre artesanos y funcionarios. Para no perder la cuenta, los <strong>escribas</strong> inventaron la <strong>escritura cuneiforme</strong> sobre tablillas de arcilla: las tablillas más antiguas no son poemas, sino <strong>registros contables</strong> de granos, animales, deudas y pagos. El Código de Hammurabi (aproximadamente siglo XVIII a. C.) fijó incluso salarios y condiciones de préstamos: es una de las primeras normativas económicas de la historia.",
            "En <strong>Egipto</strong>, las crecidas del Nilo fertilizaban los campos y el <strong>Estado del faraón</strong> organizaba la producción, cobraba el tributo en granos y lo almacenaba en graneros estatales. El grano funcionaba casi como dinero: trabajadores y funcionarios eran pagados con entregas de trigo, pan y cerveza. Las grandes construcciones —graneros, templos y pirámides— fueron <strong>obras públicas</strong> financiadas con ese tributo y con trabajo organizado por turnos: la historia muestra que el Estado egipcio administraba la economía casi en su totalidad.",
        ]),
        ("3.4 El mundo andino: Caral y la civilización del Norte Chico", [
            "El Perú no quedó fuera de este proceso. En el <strong>valle de Supe</strong>, en la costa central del Perú, se desarrolló <strong>Caral</strong> (aproximadamente 2600 a. C.), considerada la <strong>ciudad más antigua de América</strong>. Sus investigadoras, encabezadas por Ruth Shady, mostraron un caso singular: Caral levantó pirámides y plazas <strong>sin cerámica ni metales</strong>, y su base económica fue la combinación del <strong>algodón</strong> —con el que se tejieron redes de pesca— y el <strong>trueque</strong>: las comunidades del valle intercambiaban su producción con pescadores de la costa y con poblaciones de la sierra.",
            "Caral demuestra que la <strong>irrigación</strong>, el <strong>excedente agrícola</strong>, la <strong>división del trabajo</strong> y la <strong>arquitectura monumental</strong> financiada con tributo y trabajo organizado también se dieron muy temprano en los Andes. Después de Caral, la secuencia andina (Chavín, Paracas, Nazca, Moche, Wari, Tiahuanaco, Chimú y, finalmente, el Tahuantinsuyo, que se estudia en el siguiente tema) mantuvo esas mismas bases: agricultura irrigada de valles, almacenamiento y trabajo colectivo organizado.",
        ]),
        ("3.5 Tributo, registro y las primeras instituciones económicas", [
            "Las primeras civilizaciones inventaron instituciones que siguen vivas. El <strong>tributo</strong> —entrega de parte de la cosecha al Estado o al templo— es el antecedente directo del impuesto que se estudia en grados posteriores. El <strong>registro contable</strong> —tablillas cuneiformes, listas de granos y de deudas, y en los Andes los quipus de cuerdas anudadas— es el antecedente de la boleta, del libro de ventas y de la estadística. El <strong>almacén estatal</strong> (graneros egipcios, depósitos andinos) es el antecedente de la reserva y de la planificación.",
            "La lección de este tema es histórica y económica a la vez: la economía organizada no nació con el dinero ni con las fábricas, sino con la <strong>agricultura y su excedente</strong>; y desde entonces, toda civilización necesita <strong>producir, almacenar, repartir, tributar y registrar</strong>. Quien entienda esos cinco verbos entenderá por qué las sociedades posteriores —el Tahuantinsuyo, el Virreinato y el Perú republicano— son eslabones de una misma historia económica.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. De la recolección a la agricultura",
        ["Aspecto", "Sociedad recolectora y cazadora", "Sociedad agrícola"],
        [22, 39, 39],
        [
            ("Obtención del alimento", "Recolecta, caza y pesca del entorno.", "Siembra, domesticación y cosecha."),
            ("Vivienda", "Migración constante tras los recursos.", "Asentamiento permanente junto al valle y al río."),
            ("Cantidad de alimento", "Justo para el día; sin almacén.", "Cosecha almacenable: hay excedente."),
            ("Ocupaciones", "Todos buscan alimentos.", "División del trabajo: artesanos, comerciantes, escribas."),
            ("Registro", "Memoria oral.", "Contabilidad: tablillas, listas y quipus."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Mesopotamia, Egipto y Caral (bases económicas)",
            ["Aspecto", "Mesopotamia", "Egipto", "Caral (Perú)"],
            [16, 28, 28, 28],
            [
                ("Río base", "Tigris y Éufrates.", "Nilo.", "Río Supe (costa central)."),
                ("Base económica", "Irrigación, grano y templos.", "Crecidas del Nilo y grano estatal.", "Agricultura y algodón con trueque pesquero."),
                ("Registro", "Escritura cuneiforme en tablillas.", "Listas y escribas del faraón.", "Sociedades sin escritura; quipus llegarán después."),
                ("Obra pública", "Canales, templos y murallas.", "Graneros, templos y pirámides.", "Pirámides y plazas monumentales."),
                ("Pago del trabajo", "Raciones repartidas por el templo.", "Grano, pan y cerveza.", "Reciprocidad y festines comunitarios."),
            ]),
        (
            "Cuadro comparativo 3. La división del trabajo en una civilización",
            ["Especialista", "Actividad", "Aporte económico"],
            [24, 38, 38],
            [
                ("Agricultor", "Siembra, riega y cosecha.", "Produce el alimento y el excedente."),
                ("Artesano", "Modela cerámica, teje, trabaja metales.", "Transforma materias primas en bienes."),
                ("Comerciante", "Transporta e intercambia productos.", "Conecta aldeas y valles; mueve el trueque."),
                ("Escriba y contador", "Registra granos, deudas y tributo.", "Crea la información que permite administrar."),
                ("Autoridad o sacerdote", "Organiza canales, cosechas y cultos.", "Coordina el trabajo colectivo y el almacén."),
            ]),
        (
            "Cuadro comparativo 4. Piura prehispánica: la economía de Vicús",
            ["Actividad", "Dónde se practicaba", "Producto o aporte"],
            [26, 37, 37],
            [
                ("Agricultura irrigada", "Valles del Piura y del Chira.", "Maíz, frijoles, calabazas y frutales."),
                ("Pesca y marisqueo", "Costa de Paita y Talara.", "Pescado para el trueque con los valles."),
                ("Cerámica y metalurgia", "Talleres de Vicús (zona de Chulucanas).", "Cerámica con rasgos propios y adornos de cobre y oro."),
                ("Trueque a distancia", "Caminos hacia la sierra (Ayabaca) y hacia el sur.", "Intercambio de productos de valle, mar y sierra."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: la figura muestra el despegue económico original. Con solo producción de subsistencia (cuando la cosecha apenas cubre el consumo), nadie puede dedicarse a otra tarea. El excedente —la franja entre producción y consumo— es lo que paga a los artesanos, a los comerciantes y a los escribas. Por eso la primera pregunta de todo historiador económico es: ¿cuánto se producía y cuánto de eso se podía guardar?",
    ]
    peru = [
        "El Perú es un país donde la historia económica tiene casi cinco mil años de continuidad. La <strong>domesticación andina</strong> aportó al mundo la papa, el maíz, el algodón Pima peruano y los camélidos; <strong>Caral</strong>, declarada Patrimonio Cultural de la Humanidad por la Unesco en 2009, puede visitarse hoy en el valle de Supe y demuestra irrigación, excedente y arquitectura monumental desde aproximadamente 2600 a. C. El Ministerio de Cultura y la Zona Arqueológica Caral difunden estos hallazgos, y los textos escolares de Historia, Geografía y Economía los presentan como el punto de partida de la historia económica peruana.",
    ]
    piura = [
        "En Piura, la historia económica prehispánica tiene nombre propio: la cultura <strong>Vicús</strong>, que floreció en el norte de la región (zona de Chulucanas y valles del Piura y el Chira) entre aproximadamente el año 700 a. C. y el 1400 d. C. Vicús combinó <strong>agricultura irrigada de valle</strong>, pesca costera, <strong>cerámica</strong> de rasgos propios —hoy inspiración del estilo cerámico de Chulucanas— y <strong>metalurgia</strong> de cobre y oro para adornos. Su economía fue de <strong>trueque</strong>: conectó el mar de Paita, los valles piuranos y la sierra de Ayabaca.",
        "El estudiante piurano puede leer este tema con orgullo local: las mismas bases económicas de Mesopotamia y Egipto —excedente, división del trabajo, irrigación, registro y trueque— funcionaron también en los valles y en el desierto de Sechura, mucho antes de que existieran monedas, fábricas o computadoras.",
    ]
    ejercicios = [
        ejercicio_res(1, "Calcular el excedente de una aldea",
                      "En una aldea agrícola se cosechan 1 000 unidades de maíz al año y la población consume 800 unidades para comer y sembrar. ¿Cuánto es el excedente y a quién puede alimentar?",
                      ["Excedente = producción − consumo = 1 000 − 800 = 200 unidades.",
                       "Con 200 unidades se puede alimentar, por ejemplo, a dos familias enteras de artesanos o a un grupo de escribas y autoridades.",
                       "Sin ese excedente, todos tendrían que dedicarse a cultivar."],
                      "Excedente de 200 unidades: es el alimento disponible para los primeros especialistas; por eso el excedente es la condición de la división del trabajo."),
        ejercicio_res(2, "Clasificar ocupaciones por especialización",
                      "Clasifica cada ocupación de una civilización antigua según su función económica: (a) modelar vasijas; (b) llevar la cuenta del grano en tablillas; (c) regar los canales de la aldea; (d) intercambiar sal por maíz con otra aldea; (e) dirigir la construcción de un granero.",
                      ["(a) Artesanía: transforma materias primas en bienes.",
                       "(b) Registro contable: produce información para administrar.",
                       "(c) Producción agrícola: genera el alimento y el excedente.",
                       "(d) Comercio: conecta y mueve bienes entre comunidades.",
                       "(e) Organización y obra pública: coordina el trabajo colectivo."],
                      "(a) artesano; (b) escriba-contador; (c) agricultor; (d) comerciante; (e) autoridad. La división del trabajo distingue funciones, no jerarquías de importancia."),
        ejercicio_res(3, "Comparar Mesopotamia y Caral",
                      "Explica una semejanza y una diferencia entre la economía de Mesopotamia y la de Caral.",
                      ["Semejanza: ambas nacieron de la agricultura irrigada junto a un río, generaron excedente y levantaron arquitectura monumental con trabajo organizado.",
                       "Diferencia: Mesopotamia inventó la escritura contable (tablillas cuneiformes) y administraba por templo y palacio; Caral, mucho antes de la escritura andina, organizó su economía con el algodón, el trueque con pescadores y la reciprocidad."],
                      "Ambas son civilizaciones hidráulicas con excedente y obra pública; difieren en el registro (escritura cuneiforme frente a organización sin escritura) y en la forma de administrar."),
        ejercicio_res(4, "Razonar: ¿qué pasaría sin excedente?",
                      "Una sequía reduce la cosecha de una civilización antigua al mínimo necesario para comer y sembrar. Explica qué consecuencias económicas prevees.",
                      ["El excedente desaparece: no hay granos para almacenar ni para tributar.",
                       "Los especialistas (artesanos, comerciantes, escribas) deben volver al campo, porque nadie puede alimentarlos.",
                       "Se detienen las obras públicas y el registro se reduce; la ciudad pierde población y poder."],
                      "Sin excedente se deshace la cadena completa: división del trabajo, ciudad, tributo y registro. El excedente es la base económica de toda civilización."),
    ]
    sintesis = [
        "La revolución agrícola —sembrar y domesticar— reemplazó la recolección y creó asentamientos permanentes junto a ríos y valles.",
        "El excedente (producción mayor que el consumo) es la primera condición de la economía organizada: sin excedente no hay especialistas.",
        "La división del trabajo generó especialización (artesanos, comerciantes, escribas, autoridades) y también estratificación social.",
        "Mesopotamia y Egipto administraron la economía con tributo, almacenes y escritura contable; en los Andes, Caral logró lo mismo con algodón, trueque y reciprocidad.",
        "Tributo, registro contable, almacén estatal y obra pública son las primeras instituciones económicas y son antecedentes directos del impuesto, la boleta, la reserva y la planificación actuales.",
    ]
    glosario = [
        ("Revolución agrícola", "Cambio decisivo consistente en sembrar y domesticar plantas y animales en lugar de recolectarlos."),
        ("Recolector y cazador", "Persona de sociedades que obtenían el alimento directamente del entorno, sin producirlo."),
        ("Domesticación", "Proceso de adaptar plantas y animales a las necesidades humanas: papa, maíz, algodón, llama."),
        ("Irrigación", "Conducción de agua por canales para regar los campos de cultivo."),
        ("Excedente", "Parte de la producción que sobra después del consumo y de la semilla; base de la economía organizada."),
        ("División del trabajo", "Reparto de tareas económicas entre personas y grupos especializados."),
        ("Especialización", "Dedicarse a una sola actividad, que se ejecuta con mayor destreza y calidad."),
        ("Estratificación social", "Organización de la sociedad en niveles con distinto acceso a la riqueza y al poder."),
        ("Civilización", "Sociedad con agricultura, ciudades, división del trabajo, Estado y registro."),
        ("Ciudad", "Centro poblado concentrador del intercambio, la administración y la obra pública."),
        ("Tributo", "Entrega obligatoria de parte de la producción al Estado o al templo; antecedente del impuesto."),
        ("Escritura contable", "Uso inicial de la escritura para registrar granos, animales, deudas y pagos."),
        ("Tablilla cuneiforme", "Soporte mesopotámico de arcilla con escritura en cuña; muchas eran registros económicos."),
        ("Código de Hammurabi", "Normativa mesopotámica antigua que fijaba salarios y condiciones de préstamos."),
        ("Granero estatal", "Almacén del Estado para guardar el tributo en grano y repartirlo cuando correspondía."),
        ("Obra pública", "Construcción colectiva financiada y organizada por el Estado: canales, templos, pirámides."),
        ("Caral", "Ciudad más antigua de América, en el valle de Supe, Perú, con base económica en algodón y trueque."),
        ("Vicús", "Cultura prehispánica del norte de Piura: agricultura de valle, cerámica, metalurgia y trueque."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos de introducción: escasez, especialización e intercambio.",
        "Shady Solís, R. (2004). <em>Caral, la ciudad más antigua de América</em>. Universidad Nacional Mayor de San Marcos. Estudio de la economía de la civilización de Caral.",
        "Rostworowski, M. (2007). <em>Historia del Perú: los primeros pobladores y la formación de las culturas andinas</em>. Lima. Panorama de las bases económicas prehispánicas.",
        "Céspedes del Castillo, G. (1996). <em>América hispánica (1492-1898)</em>. Marcial Pons. Antecedentes generales de las economías antiguas y americanas.",
        "Ministerio de Cultura del Perú. Material divulgativo sobre Caral, Vicús y las culturas prehispánicas (referencia institucional general).",
        "Unesco. Ficha de la Ciudad Sagrada de Caral-Supe, Patrimonio Cultural de la Humanidad (2009) (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Producción, consumo y excedente de una aldea (datos de estudio).</strong> Cada barra mide la cosecha anual; la línea marca el consumo mínimo para comer y sembrar. La diferencia entre ambos es el excedente que alimenta a los especialistas. Esquema didáctico con cifras de estudio, no estadística oficial.</figcaption>
      <svg width="740" height="330" viewBox="0 0 740 330" role="img" aria-label="Producción, consumo y excedente de una aldea">
        <defs>
          <marker id="m31b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="280" x2="700" y2="280" stroke="#20242c" stroke-width="1.6" marker-end="url(#m31b)"/>
        <line x1="70" y1="280" x2="70" y2="40" stroke="#20242c" stroke-width="1.6" marker-end="url(#m31b)"/>
        <text x="60" y="302" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">años</text>
        <text x="46" y="45" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">maíz (unidades)</text>
        <rect x="110" y="205" width="70" height="75" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="145" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">600</text>
        <text x="145" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">año 1</text>
        <rect x="230" y="170" width="70" height="110" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="265" y="161" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">800</text>
        <text x="265" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">año 2</text>
        <rect x="350" y="125" width="70" height="155" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="385" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">1 000</text>
        <text x="385" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">año 3</text>
        <rect x="470" y="170" width="70" height="110" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="505" y="161" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">800</text>
        <text x="505" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">año 4</text>
        <rect x="590" y="125" width="70" height="155" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="625" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">1 000</text>
        <text x="625" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">año 5</text>
        <line x1="60" y1="170" x2="700" y2="170" stroke="#7a1e1e" stroke-width="1.8" stroke-dasharray="6,4"/>
        <text x="76" y="164" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">consumo mínimo: 800 unidades (comer y sembrar)</text>
        <rect x="110" y="60" width="290" height="44" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.4"/>
        <text x="255" y="78" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">barras por debajo de la línea: no hay excedente</text>
        <text x="255" y="95" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">la aldea solo sobrevive; nadie puede especializarse</text>
        <rect x="430" y="60" width="250" height="44" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.4"/>
        <text x="555" y="78" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">barras por encima: hay excedente</text>
        <text x="555" y="95" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">ese sobrante paga artesanos, comerciantes y escribas</text>
        <text x="80" y="322" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


# =====================================================================
# CUESTIONARIO
# =====================================================================
CUE_A = [
    ("La revolución agrícola consistió en:",
     "cazar animales más grandes.",
     "construir ciudades amuralladas.",
     "inventar el dinero metálico.",
     "sembrar y domesticar plantas y animales en lugar de recolectarlos.", "D"),
    ("El excedente económico es:",
     "el alimento que sobra después del consumo y de la semilla.",
     "el impuesto que se paga al Estado.",
     "el trueque entre dos aldeas.",
     "el registro del grano en tablillas.", "A"),
    ("La división del trabajo surgió porque:",
     "los ríos dividían los territorios.",
     "el excedente permitía alimentar a personas que dejaban de cultivar.",
     "los Estados prohibieron la recolección.",
     "el grano era difícil de almacenar.", "B"),
    ("La primera civilización mesopotámica se desarrolló entre los ríos:",
     "Nilo y Jordán.",
     "Indo y Ganges.",
     "Tigris y Éufrates.",
     "Amarillo y Azul.", "C"),
    ("Las tablillas cuneiformes más antiguas registraban principalmente:",
     "poemas y canciones.",
     "granos, animales, deudas y pagos.",
     "mapas de constelaciones.",
     "leyendas de reyes.", "B"),
    ("En el antiguo Egipto, los trabajadores de las grandes obras eran pagados principalmente con:",
     "monedas de plata.",
     "tierras de cultivo.",
     "entregas de grano, pan y cerveza.",
     "permisos de pesca.", "C"),
    ("Caral, la ciudad más antigua de América, se ubica en:",
     "el valle de Supe, costa central del Perú.",
     "el valle del Vilcanota, Cusco.",
     "el desierto de Sechura, Piura.",
     "la meseta del Collao, Puno.", "A"),
    ("Una singularidad económica de Caral fue:",
     "acuñar las primeras monedas de América.",
     "producir hierro para sus herramientas.",
     "acumular oro y plata a gran escala.",
     "levantar arquitectura monumental sin cerámica ni metales.", "D"),
    ("El tributo en las primeras civilizaciones era:",
     "un préstamo entre templos.",
     "una entrega obligatoria de parte de la producción al Estado o al templo.",
     "un premio a los mejores agricultores.",
     "el salario de los escribas.", "B"),
    ("El Código de Hammurabi es importante para la historia económica porque:",
     "prohibió el comercio a distancia.",
     "abolió el tributo en Mesopotamia.",
     "fijó salarios y reguló préstamos y pagos.",
     "inventó la moneda de cobre.", "C"),
    ("La irrigación fue decisiva en las primeras civilizaciones porque:",
     "permitía viajar por los ríos más rápido.",
     "evitaba todas las sequías de la historia.",
     "servía para defender las ciudades.",
     "hacía posible la agricultura en zonas áridas y de estación seca.", "D"),
    ("En la cultura Vicús (Piura prehispánica), la cerámica y los adornos metálicos demuestran:",
     "que existió dinero metálico en circulación.",
     "la ausencia total de agricultura.",
     "especialización artesanal y metalurgia.",
     "que Vicús fue una colonia egipcia.", "C"),
    ("La estratificación social en las primeras civilizaciones se relaciona con la economía porque:",
     "todos los niveles tenían las mismas tierras.",
     "quienes dirigían y registraban el excedente concentraban poder y riqueza.",
     "los agricultores eran siempre la minoría rica.",
     "la escritura se prohibió a los artesanos.", "B"),
    ("El registro contable (tablillas, listas, quipus) es el antecedente directo de:",
     "la boleta y el libro de ventas actuales.",
     "la moneda electrónica.",
     "las fábricas modernas.",
     "el canal de irrigación.", "A"),
]

FILAS_B = [
    ("Antes de la revolución agrícola, el ser humano producía sus propios alimentos mediante la siembra.", "F"),
    ("El excedente es la diferencia entre la producción total y el consumo más la semilla.", "V"),
    ("Las tablillas cuneiformes mesopotámicas se usaban sobre todo para registrar operaciones económicas.", "V"),
    ("En Egipto, el tributo en grano se almacenaba en graneros del Estado.", "V"),
    ("Caral construyó pirámides gracias a la abundancia de monedas de oro.", "F"),
    ("El algodón de la costa central peruana sirvió para tejer las redes de pesca del trueque con los pescadores.", "V"),
    ("La división del trabajo redujo la calidad de los productos artesanales.", "F"),
    ("La cultura Vicús practicó el trueque entre el mar de Paita, los valles piuranos y la sierra de Ayabaca.", "V"),
]

JUST_B = {
    1: ("F", "Antes de la revolución agrícola el ser humano era recolector y cazador. Corrección: producía alimentos solo después de aprender a sembrar y domesticar."),
    2: ("V", "Excedente = producción − (consumo + semilla); es la base de la división del trabajo."),
    3: ("V", "Las tablillas más antiguas son registros contables de granos, animales, deudas y pagos, no obras literarias."),
    4: ("V", "El Estado del faraón cobraba el tributo en granos y lo guardaba en graneros estatales para repartirlo y financiar obras."),
    5: ("F", "Caral levantó su arquitectura monumental sin cerámica ni metales. Corrección: su base fue el algodón, la agricultura irrigada y el trueque."),
    6: ("V", "Ruth Shady mostró que Caral tejía redes de pesca con algodón y las intercambiaba con las comunidades costeras y de sierra."),
    7: ("F", "La especialización mejora la destreza y la calidad. Corrección: quien realiza una actividad todos los días la ejecuta mejor."),
    8: ("V", "Vicús conectó tres pisos productivos: pesca costera, agricultura de valle y sierra, mediante el trueque."),
}

ITEMS_C = [
    "El cambio de la recolección a la siembra y la domesticación se llama revolución ____________________.",
    "Lo que sobra de la cosecha después de comer y sembrar se llama ____________________.",
    "La primera civilización se desarrolló en Mesopotamia, entre los ríos Tigris y ____________________.",
    "En Egipto, el tributo en grano se guardaba en ____________________ del Estado.",
    "La ciudad más antigua de América es ____________________, en el valle de Supe.",
    "En Piura prehispánica, la cultura ____________________ destacó por su cerámica y su metalurgia.",
]

JUST_C = [
    ("agrícola", "Revolución agrícola (o neolítica): sembrar y domesticar en lugar de recolectar."),
    ("excedente", "Producción mayor que el consumo y la semilla: alimento disponible para los especialistas."),
    ("Éufrates", "Mesopotamia nació entre el Tigris y el Éufrates, en el Creciente Fértil."),
    ("graneros", "El Estado egipcio almacenaba el grano tributado en graneros estatales."),
    ("Caral", "Caral, valle de Supe, aproximadamente 2600 a. C., Patrimonio Cultural de la Humanidad."),
    ("Vicús", "Vicús: agricultura de valle, pesca, cerámica propia y adornos de cobre y oro."),
]

PARES_D = [
    ("Revolución agrícola", "A. Sembrar y domesticar en lugar de recolectar."),
    ("Excedente", "B. Producción que sobra tras el consumo y la semilla."),
    ("Tributo", "C. Entrega obligatoria de parte de la cosecha al Estado o al templo."),
    ("Escritura contable", "D. Registro de granos, deudas y pagos en tablillas o listas."),
    ("Irrigación", "E. Conducción de agua por canales para regar los campos."),
    ("Granero estatal", "F. Almacén del Estado para guardar y repartir el grano tributado."),
]

D_RESP = ("1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
          "Revolución agrícola (A), excedente (B), tributo (C), escritura contable (D), irrigación (E) y granero estatal (F). Cada letra se usa una sola vez.")

BLOQUE_E = (
    "Producción y excedente de cuatro aldeas agrícolas (datos de estudio)",
    ["Aldea", "Cosecha anual", "Consumo y semilla", "Excedente"],
    [("A", "500 unidades", "500 unidades", "0 unidades"),
     ("B", "700 unidades", "500 unidades", "200 unidades"),
     ("C", "900 unidades", "500 unidades", "400 unidades"),
     ("D", "500 unidades", "600 unidades", "−100 unidades")],
    ["¿Qué aldea no tiene excedente y por qué no puede mantener especialistas?",
     "¿Qué aldea registra un déficit y qué significa económicamente ese resultado?",
     "¿Cuántas unidades de excedente reunirían las aldeas B y C si las unieran?",
     "Con el excedente de la aldea C, ¿a qué ocupaciones nuevas se podría dedicar a personas de la aldea?"])

JUST_E = {
    1: ("Aldea A", "Su cosecha (500) iguala al consumo y la semilla (500): excedente cero; todos deben cultivar y no puede mantener artesanos ni escribas."),
    2: ("Aldea D", "Su consumo (600) supera la cosecha (500): déficit de 100 unidades; la aldea pierde reservas o pasa hambre."),
    3: ("600 unidades", "200 + 400 = 600 unidades; juntas, las dos aldeas pueden mantener más especialistas que separadas."),
    4: ("Artesanos, comerciantes y escribas", "Con 400 unidades se alimenta a personas dedicadas a la artesanía, el comercio y el registro; también a autoridades que organizen canales y almacenes."),
}

ITEMS_F = [
    "Un agricultor de una civilización antigua dice: «cultivo 10 unidades y como 10». Explica por qué su aldea no puede tener escribas ni comerciantes, y qué le recomendarías para cambiar esa situación.",
    "Caso: en un valle costero antiguo, las aldeas del valle cultivan maíz y algodón y las familias de la costa pescan. ¿Cómo resolverían económicamente sus necesidades mediante el trueque? Identifica el problema (necesidades distintas), las alternativas de intercambio y una conclusión razonada.",
    "En Mesopotamia un templo recibe como tributo 300 unidades de grano y reparte 120 entre artesanos y funcionarios. ¿Cuántas unidades quedan almacenadas y para qué podría usarlas el templo?",
    "El Código de Hammurabi fijaba salarios máximos del artesano y condiciones de los préstamos. Explica con ideas económicas por qué un Estado antiguo necesita normas para precios, salarios y deudas.",
    "¿Por qué la escritura cuneiforme nació primero como registro económico y no como literatura? Razona a partir de las necesidades de administrar un excedente.",
    "Vicús conectaba el mar, el valle y la sierra mediante el trueque. Explica qué problema económico del trueque (la doble coincidencia de necesidades) debieron resolver sus comerciantes y cómo lo hicieron.",
]

JUST_F = {
    1: ("Respuesta esperada",
        "Si cultiva lo que come, no genera excedente: nadie puede dejar de cultivar porque no habría alimento para dedicarse a otra tarea. Recomendación: mejorar la irrigación y las herramientas para producir más del consumo y crear excedente."),
    2: ("Respuesta esperada",
        "Problema: los pescadores necesitan maíz y los agricultores necesitan pescado, con temporadas y cantidades distintas. Alternativa: intercambio directo pescado por maíz y por algodón para redes; el trueque funciona si las necesidades coinciden. Conclusión: el trueque entre pisos productivos (mar, valle, sierra) aprovecha las ventajas de cada zona y aumenta la variedad de alimentos."),
    3: ("180 unidades", "300 − 120 = 180 unidades almacenadas; con ellas el templo puede financiar obras, repartir en años de mala cosecha y préstamos de semilla."),
    4: ("Respuesta esperada",
        "Porque sin normas, cada transacción se vuelve disputa: salarios y deudas sin límites generan conflictos y abandono del trabajo. Las normas estabilizan las expectativas, permiten planear y reducen el costo de las transacciones: la primera función de la ley económica."),
    5: ("Respuesta esperada",
        "Porque administrar un excedente exige recordar con precisión: cuánto entró, cuánto salió, quién debe y a quién. La memoria escrita supera la memoria oral y permite cobrar tributo, planear y auditar; la literatura surgió después, cuando la escritura ya era una herramienta madura."),
    6: ("Respuesta esperada",
        "El trueque exige que cada parte desee lo que la otra ofrece; en la ruta Vicús había tres zonas con necesidades complementarias: pescadores que querían maíz, agricultores que querían sal y pescado, y sierra que quería algodón y cerámica. Los comerciantes hicieron circuitos de intercambio en cadena, cumpliendo la doble coincidencia en cada escala."),
}


def sol_cuest():
    return sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C, D_RESP,
                          JUST_E, JUST_F)


def cuestionario_body():
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (revolución agrícola y excedente, división del trabajo y especialización, bases económicas de Mesopotamia, Egipto y Caral, tributo y registro contable, y ejemplos de Vicús y de Piura prehispánica) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los datos de aldeas y cosechas son cifras de estudio para la clase, no estadísticas ni arqueología oficial; los referentes históricos (Mesopotamia, Egipto, Hammurabi, Caral, Vicús) son de carácter general según las fuentes citadas en la bibliografía. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir la revolución agrícola con la revolución industrial, creer que Caral acumuló oro, ubicar a Caral fuera del Perú, pensar que el tributo era un premio y olvidar que el excedente es la condición de la división del trabajo.")
    return tpl.cuestionario_body(CUE_A, FILAS_B, ITEMS_C, PARES_D, BLOQUE_E,
                                ITEMS_F, sol_cuest(), obs)
