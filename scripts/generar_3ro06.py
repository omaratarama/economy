#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 06 de 3.º de secundaria — Auge del guano y modelo exportador:
separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "06"
NOMBRE = "Auge del guano y modelo exportador"
CARPETA = "06_AUGE_DEL_GUANO_Y_MODELO_EXPORTADOR"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El circuito del guano.</strong> Las aves guaneras acumulan el abono en las islas; contratistas y consignatarias lo cargan y lo venden en Europa; la renta entra al Estado peruano; el presupuesto la gasta en deudas, reformas, ferrocarriles y sueldos. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="320" viewBox="0 0 780 320" role="img" aria-label="Circuito del guano">
        <defs>
          <marker id="m06a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="30" y="40" width="180" height="80" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="120" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">ISLAS GUANERAS</text>
        <text x="120" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Chincha · Lobos · Foca (Paita)</text>
        <text x="120" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">aves que se alimentan del mar</text>
        <line x1="210" y1="80" x2="288" y2="80" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m06a)"/>
        <rect x="290" y="40" width="170" height="80" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="375" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">CARGA Y VENTA</text>
        <text x="375" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">contratistas y consignatarias</text>
        <text x="375" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">exportación desde 1841</text>
        <line x1="460" y1="80" x2="528" y2="80" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m06a)"/>
        <rect x="530" y="40" width="220" height="80" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="640" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">AGRICULTURA EUROPEA</text>
        <text x="640" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">demanda de abono natural</text>
        <text x="640" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">pagos al Perú</text>
        <line x1="640" y1="120" x2="640" y2="158" stroke="#3c6e3c" stroke-width="2" marker-end="url(#m06a)"/>
        <rect x="460" y="160" width="290" height="90" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="605" y="184" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">RENTA DEL ESTADO</text>
        <text x="605" y="204" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">1. Consolidación de la deuda interna (1849)</text>
        <text x="605" y="222" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">2. Abolición de la esclavitud con bonos (1854)</text>
        <text x="605" y="240" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">3. Ferrocarriles (Lima-Callao, 1851) y sueldos</text>
        <line x1="460" y1="205" x2="392" y2="205" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m06a)"/>
        <rect x="180" y="160" width="210" height="90" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="285" y="184" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#4a5361">Riesgos del modelo</text>
        <text x="285" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">monoproducto · precios volátiles</text>
        <text x="285" y="224" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">poca industria · deuda al final</text>
        <line x1="180" y1="205" x2="112" y2="205" stroke="#8a5a13" stroke-width="2" marker-end="url(#m06a)"/>
        <rect x="30" y="170" width="80" height="70" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="70" y="200" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">EL MAR</text>
        <text x="70" y="218" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">renueva las aves</text>
        <rect x="30" y="266" width="720" height="40" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="390" y="291" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">En muchos años del auge, el guano aportó más de la mitad de los ingresos del Estado peruano. Esquema didáctico de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema anterior explicó quién demandaba las materias primas peruanas: las fábricas y los campos de una Europa industrializada. Este tema estudia el primero y más espectacular de esos ciclos: el <strong>auge del guano</strong> (1840-1870), cuando el excremento acumulado de las aves marinas se convirtió en la gran renta del Estado peruano y financió sus decisiones más importantes. Es también la lección más dura del modelo exportador: la renta que llega del mar sin esfuerzo productivo interno puede financiar mucho… y enseñar poco.",
        "Para el estudiante, el guano es el ejemplo perfecto de los conceptos que este grado practica: <strong>renta natural, presupuesto público, deuda, diversificación</strong>. Lo que el Perú hizo con esa renta —y lo que dejó de hacer— explica en gran parte el desenlace del siglo XIX y ofrece lecciones directas para entender las rentas mineras del Perú actual.",
    ]
    proposito = [
        "Explicar el circuito del guano: islas guaneras, exportación, demanda europea y renta fiscal.",
        "Describir el modelo exportador primario y su característica central: vender materias primas sin transformar.",
        "Evaluar qué financió y qué no financió la renta del guano (deudas, reformas, ferrocarriles, industria).",
        "Valorar las lecciones del ciclo guanero y su huella en Piura (isla Foca, boom del algodón).",
    ]
    desarrollo = [
        ("3.1 Una riqueza que venía del mar", [
            "A lo largo de la costa peruana, millones de aves guaneras —que se alimentan de la anchoveta y otros peces del mar frío— depositan excremento que se acumula durante decenios en las islas. Con el clima seco del litoral, ese guano se guarda como un abono natural extraordinario: rico en nutrientes para la agricultura. Cuando la agricultura europea se intensificó y sus suelos pedían más abono, las islas peruanas —las <strong>Chincha</strong> frente a Pisco, los <strong>Lobos</strong>, y en el norte, frente a Paita, la isla <strong>Foca</strong>— se volvieron una mina de superficie.",
            "La exportación comercial a gran escala comenzó hacia <strong>1841</strong>, con casas comerciales que gestionaron la carga y la venta en Europa a cambio de comisión (las <strong>consignatarias</strong>). El Perú no necesitaba transformar nada: se cargaba el abono directo de la isla. En pocos años, el guano se volvió el principal producto de exportación del país.",
        ]),
        ("3.2 La renta del guano en el presupuesto público", [
            "El Estado cobraba por la venta al exterior una <strong>renta extraordinaria</strong>: en muchos años del auge, el guano aportó <strong>más de la mitad de los ingresos del presupuesto nacional</strong>. Nunca antes una renta tan grande había entrado a la caja pública peruana. La palabra clave para entenderlo es <strong>renta</strong>: un ingreso que fluye sin exigir una estructura productiva interna —fábricas, escuelas, técnicos— para existir.",
            "Esa renta cambió la vida fiscal del país: sueldos que se pagaban, deudas que se refinanciaban, obras que se iniciaban. Pero tenía una sombra estructural: dependía del <strong>precio internacional</strong> y del <strong>agotamiento del recurso</strong>. Una renta volátil exige presupuesto prudente; lo que ocurrió fue, en gran parte, lo contrario.",
        ]),
        ("3.3 Qué financió la renta del guano", [
            "La renta del guano hizo posibles decisiones históricas. El presidente <strong>Ramón Castilla</strong> ordenó en <strong>1849 la consolidación de la deuda interna</strong>, es decir, el ordenamiento de las deudas que el Estado arrastraba desde la Independencia; en <strong>1854 decretó la abolición de la esclavitud</strong>, compensando a los dueños con bonos pagados con la renta guanera; y en <strong>1857</strong> llegó la primera ley de convertibilidad del billete bancario. Los <strong>ferrocarriles</strong> empezaron con la línea <strong>Lima-Callao (1851)</strong>, la primera del Perú, y continuaron con las grandes líneas del sur construidas por Henry Meiggs en los años de mayor renta.",
            "También se modernizó Lima y se sostuvo el aparato del Estado. Pero obsérvese el detalle: se financió <strong>gasto y ordenamiento</strong>, y muy poco <strong>desarrollo productivo</strong>. Nacieron pocas fábricas, pocos técnicos, poca transformación. La renta se consumió en presente; el país siguió sin estructura económica propia.",
        ]),
        ("3.4 Las sombras del modelo exportador", [
            "El modelo tenía tres debilidades visibles. Primera: el <strong>monoproducto</strong>. Cuando una sola fuente domina el presupuesto, cualquier caída del precio o del recurso golpea todo el Estado a la vez. Segunda: la <strong>concentración</strong>. El circuito del guano benefició a comerciantes, consignatarias y grupos de Lima mucho más que al campesinado o a la economía regional. Tercera: la <strong>volatilidad</strong>. El guano competía con el salitre y, más adelante, con los abonos químicos; su recurso, además, no era infinito.",
            "La historia confirmó las advertencias: en <strong>1864</strong> una escuadra española <strong>ocupó las islas Chincha</strong>, mostrando el valor estratégico del guano (el conflicto terminó con el combate del 2 de mayo de 1866 en el Callao); hacia fines de los años 1870 el guano declinaba, el Estado estaba endeudado y la dependencia se había trasladado al salitre de Tarapacá. El desenlace de esa cadena —la <strong>Guerra del Pacífico de 1879</strong>— cierra el ciclo y abre la historia del siglo XX peruano.",
        ]),
        ("3.5 El ciclo alternativo: algodón y azúcar, y la lección para hoy", [
            "Mientras el guano brillaba, la costa peruana construía el segundo pilar del modelo exportador: el <strong>algodón</strong> y el <strong>azúcar</strong> de los grandes fundos. En <strong>Piura</strong>, el boom llegó con un golpe externo: la <strong>Guerra de Secesión de Estados Unidos (1861-1865)</strong> cortó el algodón del sur norteamericano, subió el precio mundial y disparó la siembra en los valles piuranos. Cuando la guerra terminó, el precio bajó: otra vez el ciclo volátil del producto primario.",
            "La lección económica del ciclo guanero es la que los economistas repiten hoy con las rentas mineras: <strong>las rentas naturales no son desarrollo</strong>. Sirven si se ahorran en tiempos de auge, se invierten en infraestructura, educación y transformación, y se diversifica la economía antes de que el ciclo termine. El tema 10 de este grado (PBI y crecimiento) y el tema 13 (economía contemporánea) retomarán esta comparación con el Perú actual.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. El circuito del guano",
        ["Eslabón", "Actores", "Función económica"],
        [26, 37, 37],
        [
            ("Islas guaneras", "Aves marinas; islas Chincha, Lobos y Foca.", "Fuente natural del abono exportado."),
            ("Carga y contratos", "Contratistas y consignatarias.", "Gestionar carga y venta a cambio de comisión."),
            ("Comprador", "Agricultura europea.", "Demanda que fija el precio del guano."),
            ("Estado peruano", "Ministerio y tesorería.", "Recepta la renta y decide su destino."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Usos de la renta del guano",
            ["Uso", "Año", "Qué buscaba", "Resultado"],
            [30, 12, 30, 28],
            [
                ("Consolidación de la deuda interna", "1849", "Ordenar las deudas del Estado", "Finanzas más claras"),
                ("Abolición de la esclavitud", "1854", "Terminar la esclavitud compensando a los dueños", "Libertad legal con costo fiscal"),
                ("Ferrocarril Lima-Callao", "1851", "Abaratar el transporte", "Primera línea ferroviaria del Perú"),
                ("Gasto corriente y deuda", "años de auge", "Sostener sueldos y compromisos", "Poca industria; deuda al final del ciclo"),
            ]),
        (
            "Cuadro comparativo 3. Renta natural frente a desarrollo productivo",
            ["Criterio", "Renta del guano", "Desarrollo productivo"],
            [24, 38, 38],
            [
                ("Origen del ingreso", "Recurso natural vendido sin transformar.", "Producción organizada: industria, técnicas, servicios."),
                ("Dependencia", "Del precio internacional y del recurso.", "De la capacidad interna (personas, instituciones)."),
                ("Duración", "Ciclo: sube, auge y agotamiento.", "Perdurable si se renueva con educación e inversión."),
                ("Lección", "Es una oportunidad, no una garantía.", "Es el fin: usar la renta para construirla."),
            ]),
        (
            "Cuadro comparativo 4. Piura en la era del guano",
            ["Aspecto", "Qué ocurrió", "Huella económica"],
            [24, 40, 36],
            [
                ("Islas guaneras", "La isla Foca, frente a Paita, participó del circuito guanero del norte.", "Renta de exportación en pequeña escala."),
                ("Boom del algodón", "La Guerra de Secesión (1861-1865) elevó el precio mundial.", "Expansión de la siembra en los valles."),
                ("Fin del boom", "Terminada la guerra, el precio bajó.", "Ciclo volátil del producto primario."),
                ("Producción local", "Sombreros de Catacaos y jabón de algarrobo.", "Complementos artesanales del modelo exportador."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: la figura muestra un circuito completo —recurso natural, comercio, renta pública y gasto— con su par de riesgos. El mar renueva a las aves, pero el guano acumulado en las islas es finito; la demanda europea fija el precio; el Estado recibe una renta enorme y decide su destino. El bloque de riesgos es la clave: monoproducto, volatilidad, poca industria. Donde el destino del gasto fue ordenamiento e infraestructura, quedaron instituciones y ferrocarriles; donde fue gasto corriente, quedó solo la deuda.",
    ]
    peru = [
        "La historiografía económica peruana estudió el guano como el laboratorio del modelo exportador: Heraclio Bonilla analizó el vínculo entre el guano y la burguesía comercial limeña; Paul Gootenberg examinó las ideas económicas de la «prosperidad falaz»; Jorge Basadre narró la era como el tránsito de la caótica república temprana al Estado rentista. La conclusión de esa investigación es la lección del tema: la renta del guano financió la fundación fiscal del Perú moderno y, al mismo tiempo, aplazó su transformación productiva.",
    ]
    piura = [
        "Piura participó del ciclo guanero en dos frentes. El primero es marítimo: la <strong>isla Foca</strong>, frente a Paita, fue parte del circuito de islas guaneras del norte, con embarques de abono natural hacia los mercados externos; el puerto de Paita, ya reactivado por la libertad de comercio, tocó la bonanza del ciclo.",
        "El segundo es agrícola: cuando la <strong>Guerra de Secesión de Estados Unidos (1861-1865)</strong> cortó el algodón sureño, el precio mundial subió y los valles piuranos expandieron su siembra para los mercados textiles; terminada la guerra, el precio cayó y el boom se apagó. La doble experiencia piurana —isla y valle— resume el tema: rentas que llegan del mercado mundial y se van con él. La diversificación (sombreros de Catacaos, jabonerías, ganadería) fue siempre el seguro local frente al ciclo.",
    ]
    ejercicios = [
        ejercicio_res(1, "Calcular el peso del guano en el presupuesto",
                      "En un año de auge, el Estado peruano recauda 5 000 000 de pesos en total y el guano aporta 3 000 000. Calcula el porcentaje del presupuesto que depende del guano y qué riesgo implica esa proporción.",
                      ["Proporción = 3 000 000 ÷ 5 000 000 = 60 %.",
                       "Riesgo: si el precio o el recurso cae, más de la mitad del presupuesto se derrumba."],
                      "Con el guano aportando la mayoría del ingreso, el Estado entero quedaba expuesto a la volatilidad de un solo producto."),
        ejercicio_res(2, "Clasificar usos de la renta",
                      "Clasifica cada uso de la renta del guano como ordenamiento (O), inversión (I) o gasto corriente (G): (a) consolidación de la deuda interna de 1849; (b) ferrocarril Lima-Callao de 1851; (c) sueldos de la administración; (d) abolición de la esclavitud con bonos.",
                      ["(a) Consolidación: ordenamiento fiscal.",
                       "(b) Ferrocarril: inversión en infraestructura.",
                       "(c) Sueldos: gasto corriente.",
                       "(d) Abolición: reformación social con costo fiscal (bonos)."],
                      "(a) O; (b) I; (c) G; (d) reforma social (bonos de compensación). El mismo peso de renta deja herencias distintas según su destino."),
        ejercicio_res(3, "Comparar dos ciclos piuranos",
                      "La isla Foca aporta renta guanera y los valles siembran algodón en el boom de 1861-1865. Explica qué tienen en común ambas rentas y por qué ambas son volátiles.",
                      ["Ambas vienen del mercado mundial: el abono europeo compra el guano y las textiles compran el algodón.",
                       "Ambas dependen de precios externos y de recursos finitos o estacionales; cuando cambia el mercado (abono químico, fin de la Guerra de Secesión), la renta cae."],
                      "El destino de una renta externa se decide afuera: por eso la diversificación local es el seguro."),
        ejercicio_res(4, "Razonar: renta no es desarrollo",
                      "El guano aportó más de la mitad del presupuesto por decenios. Explica por qué, aun así, se dice que «renta no es desarrollo», y qué debió hacer el Estado para convertir la renta en desarrollo.",
                      ["La renta fluye sin estructura productiva interna: cuando el ciclo termina, lo único que queda es lo que se construyó con ella.",
                       "Debió ahorrar parte en el auge, invertir en educación, técnica e industria, y diversificar las exportaciones antes del agotamiento."],
                      "El desarrollo se construye con capacidad interna; la renta es una oportunidad que se gasta o se transforma, según el destino que el Estado le dé."),
    ]
    sintesis = [
        "El guano —excremento de aves guaneras acumulado en las islas— se exportó comercialmente desde 1841 hacia la agricultura europea.",
        "La renta del guano aportó en muchos años más de la mitad de los ingresos del Estado peruano.",
        "Financió la consolidación de la deuda interna (1849), la abolición de la esclavitud con bonos (1854) y los primeros ferrocarriles (Lima-Callao, 1851).",
        "Sus sombras: monoproducto, concentración de beneficios, volatilidad y poca industria; la ocupación española de las Chinchas (1864) mostró su valor estratégico.",
        "En Piura, la isla Foca participó del circuito y el algodón tuvo su boom con la Guerra de Secesión (1861-1865): lección de ciclos que llegan y se van.",
    ]
    glosario = [
        ("Guano", "Excremento acumulado de las aves guaneras; abono natural exportado por el Perú desde 1841."),
        ("Aves guaneras", "Aves marinas que se alimentan del mar frío peruano y depositan el guano en las islas."),
        ("Islas Chincha", "Islas guaneras frente a Pisco; ocupadas por España en 1864."),
        ("Isla Foca", "Isla guanera frente a Paita, parte del circuito del norte."),
        ("Auge del guano", "Período (1840-1870) en que el guano fue la gran renta del Estado peruano."),
        ("Renta", "Ingreso que fluye de un recurso sin exigir estructura productiva interna."),
        ("Modelo exportador primario", "Vender materias primas sin transformar e importar manufacturas."),
        ("Consignatarias", "Casas comerciales que vendían el guano en el exterior a cambio de comisión."),
        ("Presupuesto público", "Plan de ingresos y gastos del Estado."),
        ("Consolidación de la deuda", "Ordenamiento y unificación de las deudas del Estado (1849)."),
        ("Abolición de la esclavitud", "Decreto de 1854; los dueños fueron compensados con bonos."),
        ("Bonos", "Documentos de deuda que comprometen pagos futuros."),
        ("Ferrocarril Lima-Callao", "Primera línea ferroviaria del Perú, inaugurada en 1851."),
        ("Monoproducto", "Dependencia del presupuesto o de las exportaciones de un solo producto."),
        ("Volatilidad", "Variación fuerte e imprevisible de los precios o los ingresos."),
        ("Salitre", "Abono mineral competidor del guano; centro de la Guerra del Pacífico."),
        ("Guerra de Secesión", "Guerra civil de Estados Unidos (1861-1865); elevó el precio del algodón."),
        ("Fondo de ahorro", "Reserva de la renta de los auges para los tiempos de caída."),
    ]
    biblio = [
        "Bonilla, H. (1974). <em>El guano y el desarrollo histórico andino</em> / <em>Guano y burguesía en el Perú</em>. Lima. El ciclo guanero y sus beneficiarios.",
        "Gootenberg, P. (1993). <em>Imagining Development: Economic Ideas in Peru's «Fictitious Prosperity» of Guano, 1840-1880</em>. University of California Press. Las ideas económicas de la era del guano.",
        "Basadre, J. (1968). <em>Historia de la República del Perú</em>. Lima. Narración clásica de la era del guano y de Castilla.",
        "Contreras, C. y Cueto, M. (2000). <em>Historia del Perú contemporáneo</em>. Lima, Fondo Editorial PUCP. Panorama del modelo exportador.",
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre rentas, presupuesto y volatilidad.",
        "Banco Central de Reserva del Perú. Material institucional sobre la historia económica del Perú (referencia general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El presupuesto en dos años del ciclo (esquema didáctico).</strong> Barras comparadas con cifras de estudio: en el año de auge el guano aporta 3 000 de un total de 5 000 (60 %); en el año de caída aporta 1 200 de un total de 3 200 (37.5 %) y aparece el déficit. La misma renta, dos presupuestos: la lección de la volatilidad. Esquema elaborado para la clase.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Presupuesto en dos años del ciclo">
        <defs>
          <marker id="m06b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="280" x2="655" y2="280" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06b)"/>
        <line x1="70" y1="280" x2="70" y2="60" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06b)"/>
        <text x="80" y="72" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">ingresos del Estado (cifras de estudio)</text>
        <rect x="140" y="130" width="120" height="150" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="200" y="122" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">AUGE 5 000</text>
        <rect x="140" y="130" width="120" height="90" fill="#cfe3cf" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="200" y="182" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">guano 3 000 (60 %)</text>
        <text x="200" y="260" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">otras rentas 2 000</text>
        <rect x="420" y="176" width="120" height="104" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="480" y="168" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">CAÍDA 3 200</text>
        <rect x="420" y="240" width="120" height="40" fill="#f3d9d9" stroke="#7a1e1e" stroke-width="1.4"/>
        <text x="480" y="266" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">guano 1 200 (37.5 %)</text>
        <text x="480" y="222" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">otras rentas 2 000</text>
        <line x1="260" y1="200" x2="420" y2="230" stroke="#8a5a13" stroke-width="1.6" stroke-dasharray="4,3"/>
        <rect x="560" y="120" width="110" height="60" rx="6" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.5"/>
        <text x="615" y="142" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">gasto fijo</text>
        <text x="615" y="160" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8a5a13">no baja igual</text>
        <rect x="60" y="296" width="580" height="26" rx="6" fill="#ffffff" stroke="#4a5361" stroke-width="1.2"/>
        <text x="76" y="314" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">Cuando la renta cae pero el gasto fijo no, aparece el déficit: por eso los auges exigen ahorrar.</text>
        <text x="76" y="328" text-anchor="start" font-family="Segoe UI, Arial" font-size="9.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


CUE_A = [
    ("El guano peruano es:",
     "el excremento acumulado de las aves guaneras, usado como abono.",
     "un mineral de cobre de la costa.",
     "una tela de exportación.",
     "una moneda colonial.", "A"),
    ("Las islas guaneras más famosas del circuito fueron las:",
     "islas Galápagos.",
     "islas Chincha.",
     "islas del Callao.",
     "islas del Titicaca.", "B"),
    ("La exportación comercial del guano a gran escala comenzó hacia:",
     "1821.",
     "1863.",
     "1841.",
     "1879.", "C"),
    ("El guano se vendía principalmente a:",
     "las fábricas de autos de Detroit.",
     "los galeones de Manila.",
     "los obrajes coloniales.",
     "la agricultura europea.", "D"),
    ("El modelo exportador primario consiste en:",
     "vender materias primas sin transformar al exterior.",
     "producir manufacturas para el mundo.",
     "prohibir el comercio exterior.",
     "importar abonos.", "A"),
    ("La renta del guano fue fundamentalmente:",
     "un impuesto interno cobrado a los campesinos.",
     "un ingreso extraordinario del Estado por la venta al exterior.",
     "un préstamo de bancos europeos.",
     "un tributo de los consignatarios.", "B"),
    ("La abolición de la esclavitud (1854) se financió:",
     "con oro de Potosí.",
     "con el galeón de Manila.",
     "con bonos compensatorios pagados con la renta guanera.",
     "con préstamos de España.", "C"),
    ("La consolidación de la deuda interna la ordenó:",
     "Ramón Castilla, en 1849.",
     "José de San Martín, en 1821.",
     "Francisco Pizarro, en 1532.",
     "Henry Meiggs, en 1851.", "D"),
    ("El primer ferrocarril del Perú (1851) unió:",
     "Arequipa y Mollendo.",
     "Piura y Paita.",
     "Cusco y Puno.",
     "Lima y el Callao.", "D"),
    ("Una debilidad estructural del modelo guanero fue:",
     "demasiadas fábricas.",
     "depender de un solo producto sin diversificar.",
     "el exceso de ahorro público.",
     "el exceso de consignatarios.", "B"),
    ("La guerra con España (1864-1866) estalló cuando una escuadra española ocupó:",
     "el Callao.",
     "la isla Foca.",
     "las islas Chincha.",
     "el puerto de Paita.", "C"),
    ("En Piura, la demanda internacional de algodón subió durante:",
     "las reformas borbónicas.",
     "el galeón de Manila.",
     "la Independencia.",
     "la Guerra de Secesión de Estados Unidos (1861-1865).", "D"),
    ("Las consignatarias eran:",
     "casas comerciales que vendían el guano en el exterior a cambio de comisión.",
     "obreros de las islas.",
     "impuestos sobre las ventas.",
     "naves de guerra españolas.", "A"),
    ("La lección económica central del ciclo del guano es:",
     "las rentas naturales no reemplazan al desarrollo productivo y diversificado.",
     "las rentas naturales garantizan el desarrollo para siempre.",
     "el comercio exterior debe prohibirse.",
     "ahorrar es siempre un error.", "B"),
]

FILAS_B = [
    ("El guano de las islas peruanas era un abono natural muy demandado por la agricultura europea.", "V"),
    ("La renta del guano era un impuesto interno cobrado a los campesinos.", "F"),
    ("En muchos años del auge, el guano aportó más de la mitad de los ingresos del Estado.", "V"),
    ("El guano se agotó porque las aves se multiplicaron cada año en exceso.", "F"),
    ("La renta del guano financió ferrocarriles como la línea Lima-Callao (1851).", "V"),
    ("El modelo exportador primario transformó el guano en productos industriales peruanos.", "F"),
    ("El Estado ahorró prudentemente toda la renta del guano en un fondo para el futuro.", "F"),
    ("Piura aumentó su producción de algodón cuando subió el precio mundial durante la Guerra de Secesión.", "V"),
]

JUST_B = {
    1: ("V", "La agricultura europea intensiva demandaba abonos naturales: el guano peruano era el mejor."),
    2: ("F", "Era un ingreso por la venta al exterior. Corrección: la renta guanera venía del comercio de exportación, no de impuestos internos."),
    3: ("V", "En muchos años del auge, el guano representó más de la mitad del presupuesto nacional."),
    4: ("F", "El recurso era finito y la extracción intensiva. Corrección: el guano declinó por agotamiento y competencia del salitre y los abonos químicos."),
    5: ("V", "Lima-Callao (1851) fue la primera línea ferroviaria del Perú, financiada con la renta guanera."),
    6: ("F", "Salía sin transformar. Corrección: el guano se cargaba directo de las islas; la transformación quedaba para los compradores."),
    7: ("F", "Se gastó en presente. Corrección: gran parte de la renta se consumió en sueldos, obras y deudas sin fondo de ahorro; al final del ciclo quedó endeudamiento."),
    8: ("V", "La Guerra de Secesión (1861-1865) elevó el precio mundial del algodón y disparó la siembra en los valles piuranos."),
}

ITEMS_C = [
    "El abono natural exportado por el Perú desde 1841 se llama ____________________.",
    "Las ____________________ fueron las islas guaneras más famosas, ocupadas por España en 1864.",
    "Vender materia prima sin transformar al exterior es el modelo ____________________.",
    "La ____________________ de la deuda interna (1849) ordenó las deudas del Estado.",
    "El primer ____________________ del Perú unió Lima y el Callao en 1851.",
    "Las casas ____________________ vendían el guano en el exterior a cambio de una comisión.",
]

JUST_C = [
    ("guano", "Abono natural de las aves marinas: la gran renta del período."),
    ("Chincha", "Frente a Pisco; su ocupación por España (1864) mostró el valor estratégico del guano."),
    ("exportador primario", "Materia prima sale; manufactura entra: la posición del Perú en el siglo XIX."),
    ("consolidación", "Obra de Ramón Castilla: deudas ordenadas con la renta del auge."),
    ("ferrocarril", "Lima-Callao, 1851: infraestructura financiada por el guano."),
    ("consignatarias", "Intermediarios del circuito: carga y venta a cambio de comisión."),
]

PARES_D = [
    ("Guano", "A. Abono natural de las aves guaneras."),
    ("Islas Chincha", "B. Fuente principal del guano exportado."),
    ("Ramón Castilla", "C. Consolidó la deuda interna y abolió la esclavitud."),
    ("Ferrocarril Lima-Callao", "D. Primera línea ferroviaria del Perú (1851)."),
    ("Consignatarias", "E. Casas que vendían el guano a cambio de comisión."),
    ("Isla Foca", "F. Isla guanera frente a Paita."),
]

D_RESP = ("1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
          "Guano (A), islas Chincha (B), Ramón Castilla (C), ferrocarril Lima-Callao (D), consignatarias (E) e isla Foca (F). Cada letra se usa una sola vez.")

BLOQUE_E = (
    "Usos de la renta del guano (datos de estudio)",
    ["Uso de la renta", "Año", "Qué buscaba", "Resultado"],
    [("Consolidación de la deuda interna", "1849", "Ordenar las deudas del Estado", "Finanzas más claras"),
     ("Ferrocarril Lima-Callao", "1851", "Abaratar el transporte", "Primera línea del Perú"),
     ("Abolición de la esclavitud", "1854", "Terminar la esclavitud compensando a los dueños", "Libertad legal con costo fiscal"),
     ("Gasto corriente y endeudamiento", "años de auge", "Sostener sueldos y compromisos", "Poca industria; deuda al final")],
    ["¿Qué uso de la renta buscó ordenar las deudas internas y en qué año?",
     "¿Qué reforma social se financió en 1854 y con qué método?",
     "¿Qué uso dejó infraestructura y cuál dejó poca industria?",
     "Explica por qué la renta del guano no se convirtió automáticamente en desarrollo."])

JUST_E = {
    1: ("La consolidación de la deuda interna", "Castilla la ordenó en 1849: unificar y ordenar las deudas para dar claridad fiscal."),
    2: ("La abolición de la esclavitud", "En 1854, con bonos de compensación a los dueños pagados con la renta guanera."),
    3: ("Los ferrocarriles dejaron infraestructura", "Lima-Callao y las grandes líneas del sur; el gasto corriente dejó poca industria."),
    4: ("Respuesta esperada",
        "Porque se gastó en consumo, sueldos y deuda en lugar de construir industria, técnica y educación diversificadas. La renta fluye sin exigir estructura interna; si no se convierte en capacidad productiva, al terminar el ciclo el país vuelve a su base débil."),
}

ITEMS_F = [
    "El Estado recibe 2 000 000 de pesos por el guano en un año de auge; gasta 1 200 000 en deuda y sueldos y 300 000 en ferrocarriles. Calcula cuánto queda y qué porcentaje del gasto se destinó a infraestructura.",
    "Caso: un país con una sola renta (el guano) decide entre ahorrarla en un fondo para el futuro o gastarla toda en el presente. Identifica el problema económico, evalúa las dos alternativas y entrega una conclusión razonada.",
    "El precio de un abono químico sustituto cae 30 % y la demanda de guano baja con él. Explica el efecto sobre el presupuesto público usando el concepto de renta volátil.",
    "¿Por qué las islas guaneras eran tan valiosas y, al mismo tiempo, tan frágiles como fuente de ingresos?",
    "Compara la renta minera colonial (quinto real) con la renta del guano en origen, destino e impacto.",
    "¿Qué lecciones del ciclo del guano aplican hoy a las rentas mineras del Perú?",
]

JUST_F = {
    1: ("Respuesta esperada",
        "Total gastado = 1 200 000 + 300 000 = 1 500 000; queda 500 000. Infraestructura = 300 000 ÷ 1 500 000 = 20 % del gasto: solo una quinta parte de la renta se convirtió en obra duradera."),
    2: ("Respuesta esperada",
        "Problema: renta única, finita y volátil. Ahorrarla (fondo): beneficia a generaciones futuras, pero exige disciplina política y cuesta en el presente. Gastarla: beneficios inmediatos, nada cuando el ciclo termine. Conclusión razonada: la opción prudente combina gasto productivo (infraestructura, educación) con ahorro; la historia del guano mostró el costo de elegir solo el gasto."),
    3: ("Respuesta esperada",
        "Si la demanda baja, caen ventas y precio, y con ellos los ingresos del Estado: como el gasto fijo no baja igual, aparece el déficit. Esa es la renta volátil: el presupuesto entero oscila con el precio de un producto que el país no controla."),
    4: ("Respuesta esperada",
        "Valiosas: concentraban un abono natural escaso y demandado por la agricultura europea, sin costo de producción interna. Frágiles: el recurso es finito, depende de las aves y del mar, y del precio internacional; cualquier sustituto (salitre, abono químico) la derrumba."),
    5: ("Respuesta esperada",
        "Quinto real: renta colonial que salía para España; extraía plata con trabajo forzado. Renta del guano: renta republicana que entraba al presupuesto propio. Ambas dependen de un recurso natural y de un mercado externo; la diferencia es que la del guano permitió financiar reformas propias, aunque no desarrollo duradero."),
    6: ("Respuesta esperada",
        "Ahorrar en tiempos de auge (fondos que hoy existen en varios países), invertir la renta en educación, infraestructura y transformación, diversificar la economía antes del fin del ciclo y no comprometer el presupuesto a ingresos volátiles."),
}


def sol_cuest():
    return sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C, D_RESP,
                          JUST_E, JUST_F)


def cuestionario_body():
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (el circuito del guano: islas, consignatarias y demanda europea, la renta del guano en el presupuesto y sus usos de 1849, 1851 y 1854, las sombras del modelo exportador primario con la ocupación de las Chinchas de 1864, el ciclo alternativo del algodón y las lecciones para las rentas actuales) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los cálculos son ejemplos de estudio; los referentes históricos (1841, Chincha, Castilla 1849 y 1854, Lima-Callao 1851, España 1864-1866, Guerra de Secesión 1861-1865, isla Foca) son de carácter general según la bibliografía. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir la renta del guano con un impuesto interno, creer que el guano se transformaba en el Perú, olvidar que el Estado no ahorró la renta, ubicar las islas Chincha frente a la costa piurana y desconocer la isla Foca y el boom algodonero piurano.")
    return tpl.cuestionario_body(CUE_A, FILAS_B, ITEMS_C, PARES_D, BLOQUE_E,
                                ITEMS_F, sol_cuest(), obs)
