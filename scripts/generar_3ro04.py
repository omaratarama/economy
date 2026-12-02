#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 04 de 3.º de secundaria — Economía peruana durante la Independencia
y la República: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "04"
NOMBRE = "Economía peruana durante la Independencia y la República"
CARPETA = "04_ECONOMIA_PERUANA_DURANTE_LA_INDEPENDENCIA_Y_LA_REPUBLICA"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La caja del Estado naciente.</strong> Al terminar el Virreinato, la minería estaba agotada y la caja vacía; la guerra de la Independencia gastó recursos y dejó deudas; la República temprana buscó ingresos en las aduanas y las contribuciones, mientras el guano aparecía en el horizonte como la gran renta. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="320" viewBox="0 0 780 320" role="img" aria-label="La caja del Estado naciente">
        <defs>
          <marker id="m04a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="30" y="40" width="200" height="90" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="130" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">HERENCIA COLONIAL</text>
        <text x="130" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">minería agotada · caja vacía</text>
        <text x="130" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">tributos que la población no soportaba</text>
        <line x1="230" y1="85" x2="298" y2="85" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m04a)"/>
        <rect x="300" y="40" width="180" height="90" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="390" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">INDEPENDENCIA</text>
        <text x="390" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">1821-1824 · gastos de guerra</text>
        <text x="390" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">fin del monopolio comercial</text>
        <line x1="480" y1="85" x2="548" y2="85" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m04a)"/>
        <rect x="550" y="40" width="200" height="90" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="650" y="64" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">REPÚBLICA TEMPRANA</text>
        <text x="650" y="84" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">deuda externa (1822) · aduanas</text>
        <text x="650" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">contribuciones · caudillismo</text>
        <line x1="650" y1="130" x2="650" y2="168" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m04a)"/>
        <rect x="330" y="170" width="320" height="60" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="490" y="194" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">BUSCANDO NUEVA RENTA</text>
        <text x="490" y="214" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cascarilla, algodón, azúcar y, desde 1841, el guano</text>
        <rect x="30" y="250" width="720" height="54" rx="8" fill="#ffffff" stroke="#4a5361" stroke-width="1.4"/>
        <text x="390" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#4a5361">Piura: declaración de la independencia el 4 de enero de 1821 · hatos, jabonerías y Paita reactivado</text>
        <text x="390" y="292" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">Esquema didáctico de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema anterior terminó con un Virreinato cansado: plata decreciente, tributos que la población ya no soportaba y un comercio de monopolio lleno de huecos. Este tema estudia la gran transición que siguió: la <strong>Independencia del Perú (1821-1824)</strong> y los primeros años de la <strong>República</strong>, cuando el país cambió de sistema económico —del monopolio a la libertad de comercio, del quinto real a las aduanas— pero descubrió que fundar un Estado es carísimo y que la caja fiscal nacía vacía.",
        "Para el estudiante, este tema muestra dos lecciones económicas centrales: la <strong>Independencia política no es lo mismo que la riqueza económica</strong>, y toda decisión pública —hacer la guerra, pedir préstamos, crear impuestos— tiene un costo y un destino que se deben evaluar. Es también la puerta de entrada al ciclo del guano, que se estudiará en el tema 6.",
    ]
    proposito = [
        "Explicar los costos económicos de la Independencia: minería agotada, gastos de guerra y una caja fiscal vacía.",
        "Describir la primera deuda externa (1822), el desorden monetario y las contribuciones de la república temprana.",
        "Relacionar el caudillismo con la debilidad fiscal y con la dificultad de invertir de forma estable.",
        "Valorar los primeros pasos hacia la estabilidad (consolidación de la deuda, moneda nacional) y la huella de la Independencia en Piura.",
    ]
    desarrollo = [
        ("3.1 La crisis final del sistema colonial", [
            "A comienzos del siglo XIX, el sistema económico colonial estaba en crisis. La plata de Potosí y Huancavelica, que había sostenido al imperio, declinaba por el agotamiento de las vetas; los tributos y repartos forzados habían generado rebeliones como la de Túpac Amaru II (1780); y el comercio europeo, desordenado por las guerras de Europa y el contrabando, ya no daba la abundancia de tiempos anteriores. La caja del Virreinato era la caja de un Estado en quiebra.",
            "En esa situación llegó la Independencia. Las guerras por la emancipación —con campañas militares, bloqueos y gastos crecientes— consumieron los recursos que quedaban: cuando el Perú nació como república, heredó territorio, población y una <strong>caja fiscal vacía</strong>.",
        ]),
        ("3.2 La Independencia: costos económicos de fundar una república", [
            "La Independencia del Perú fue <strong>proclamada el 28 de julio de 1821</strong> por José de San Martín y se consolidó con la <strong>batalla de Ayacucho, el 9 de diciembre de 1824</strong>. En el plano económico significó tres cambios de reglas: terminó el <strong>monopolio comercial</strong> español y los puertos se abrieron al comercio de cualquier nación; terminó el quinto real y el sistema tributario colonial se reordenó; y el nuevo Estado debía financiarse solo, sin la plata de las cajas reales de España.",
            "Fundar la república costó dinero que el país no tenía. El 1822, ya como Estado, el Perú contrató en Londres su <strong>primera deuda externa</strong>: un préstamo por 1 200 000 libras esterlinas. Como ocurre con frecuencia con estos contratos, el dinero que entró a las cajas fue bastante menor que el pactado, pero la deuda se comprometió completa, con intereses: la república empezó su vida comprometiendo ingresos futuros. Este es el primer ejemplo peruano de una lección que este grado repite: <strong>el endeudamiento traslada costos al futuro</strong>.",
        ]),
        ("3.3 Moneda, impuestos y deuda en los primeros años republicanos", [
            "El Estado nuevo necesitaba ingresos y no tenía minería fuerte. Recurrió entonces a <strong>aduanas</strong> (impuestos al comercio exterior, ahora libre y creciente) y a <strong>contribuciones</strong> directas sobre rentas y propiedades. La contradicción más notoria fue la <strong>contribución de indígenas</strong>: San Martín la abolió en 1821 con el argumento de eliminar el tributo colonial, pero la caja estaba tan vacía que en 1826, bajo Bolívar, se restauró con otro nombre. La población que había esperado una carga menor siguió pagando: la lógica fiscal sobrevivió al cambio político.",
            "En la circulación había <strong>monedas de muchos orígenes</strong>: pesos coloniales, monedas republicanas recién acuñadas y piezas extranjeras que entraban con el comercio libre. Este desorden monetario dificultaba fijar precios, pagar sueldos y llevar cuentas. Solo en <strong>1863</strong> el Perú adoptó una moneda nacional clara, el <strong>sol</strong>, con sistema decimal: se necesitó más de cuatro décadas para ordenar el dinero.",
        ]),
        ("3.4 Caudillismo e inestabilidad económica", [
            "Los primeros decenios republicanos vivieron el <strong>caudillismo</strong>: generosos en batallas y revoluciones, los caudillos militares se disputaban el poder con levantamientos casi permanentes. Para la economía, cada revolución era un drenaje: gastos militares imprevistos, compras de armas, pagos a tropas, y sobre todo <strong>inseguridad</strong>. Nadie invierte con confianza en un país donde el gobierno puede cambiar por la fuerza cada año; sin inversión estable no crece la producción ni la recaudación.",
            "La inestabilidad también impidió construir instituciones fiscales sólidas: presupuestos que se cumplían a medias, deudas que se acumulaban y contribuciones que cambiaban de nombre. A mediados del siglo XIX, el país necesitaba con urgencia una renta grande y estable: la encontró, de manera inesperada, en el mar.",
        ]),
        ("3.5 Los primeros pasos hacia la estabilidad", [
            "Entre finales de los 1840 y los 1860 el Perú tomó tres decisiones económicas de largo alcance, apoyadas en la nueva renta del guano que se estudiará en el tema 6. Primera: el presidente <strong>Ramón Castilla ordenó en 1849 la consolidación de la deuda interna</strong>, es decir, unificó y ordenó las deudas que el Estado tenía con sus propios acreedores. Segunda: en <strong>1854 decretó la abolición de la esclavitud</strong>, compensando a los dueños con bonos pagados con la renta guanera. Tercera: en <strong>1863 adoptó el sol</strong> como moneda nacional de sistema decimal.",
            "Al mismo tiempo, la economía empezó a probar cultivos y productos de exportación que, junto al guano, alimentarían el modelo exportador: la <strong>cascarilla</strong> (la corteza andina que la farmacia europea demandaba), el <strong>algodón</strong> y el <strong>azúcar</strong> de la costa. La república temprana termina así con un país aún débil fiscalmente, pero ya conectado —como exportador de materias primas— con la economía mundial industrial que se estudia en el tema 5.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Los costos económicos de la Independencia",
        ["Aspecto", "Situación al terminar el Virreinato", "Consecuencia republicana"],
        [20, 44, 36],
        [
            ("Minería", "Plata decreciente por vetas agotadas y daños ambientales.", "El Estado pierde su principal fuente histórica de ingresos."),
            ("Comercio", "Monopolio roto por las guerras y el contrabando.", "Libertad de comercio: puertos abiertos a cualquier nación."),
            ("Caja fiscal", "Quiebra: tributos odiados y gastos de guerra.", "Primer préstamo externo en Londres (1822) y contribuciones nuevas."),
            ("Población", "Cansada por tributos, mitas y repartos.", "Esperaba menos carga; la contribución de indígenas volvió en 1826."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Cargas fiscales: del Virreinato a la república temprana",
            ["Carga fiscal", "Período", "Sobre qué recaía"],
            [26, 32, 42],
            [
                ("Quinto real", "Virreinato", "La plata extraída (una quinta parte: 20 %)."),
                ("Tributo indígena", "Virreinato", "Pago anual de los hombres indígenas adultos, en dinero o especies."),
                ("Contribución directa", "República temprana", "Rentas y propiedades declaradas por los propietarios."),
                ("Contribución de indígenas", "República (1826)", "El antiguo tributo con otro nombre: señal de una caja vacía."),
            ]),
        (
            "Cuadro comparativo 3. Virreinato y república temprana frente a frente",
            ["Criterio", "Virreinato", "República temprana"],
            [20, 40, 40],
            [
                ("Meta económica", "Extraer plata para la corona de España.", "Sostener a un Estado nuevo y endeudado."),
                ("Moneda", "Peso de a ocho, estable y mundial.", "Circulación de monedas de varios orígenes; sol desde 1863."),
                ("Comercio", "Monopolio de puertos autorizados.", "Libertad de comercio y puertos abiertos."),
                ("Fuente principal de ingresos", "Minería (quinto real) y tributos.", "Aduanas, contribuciones y, desde 1841, el guano."),
                ("Estabilidad política", "Administración centralizada.", "Caudillismo y revoluciones casi constantes."),
            ]),
        (
            "Cuadro comparativo 4. Piura en la Independencia y la república temprana",
            ["Aspecto", "Qué ocurrió", "Huella económica"],
            [24, 40, 36],
            [
                ("Independencia", "Piura declaró su independencia el 4 de enero de 1821, antes de la proclamación de San Martín.", "Una de las primeras decisiones políticas del país naciente."),
                ("Puerto de Paita", "Reactivado con la libertad de comercio.", "Vuelta de la vida exportadora por el norte."),
                ("Campo", "Hatos de cabras y jabonerías de algarrobo.", "Producción local para los mercados regionales."),
                ("Valles", "Algodón y cultivos de exportación en crecimiento.", "Anticipo del ciclo algodonero del siglo XIX."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: la figura muestra la secuencia del tema. La república heredó una caja vacía, la Independencia consumió recursos y cambió las reglas (monopolio → libertad), y el Estado nuevo buscó ingresos donde pudo: préstamos, aduanas y contribuciones. La salida estable llegó solo cuando apareció una renta grande y creciente —el guano— que permitió ordenar deudas, abolir la esclavitud y adoptar la moneda nacional.",
    ]
    peru = [
        "La investigación histórica peruana —Jorge Basadre a la cabeza, con Carlos Contreras y Marcos Cueto, y los estudios de Alfonso Quiroz sobre la deuda— describió la república temprana como un país con libertad política recién ganada y finanzas públicas recién nacidas: deudas heredadas y creadas, monedas mezcladas y contribuciones que volvían a la misma población. De ese diagnóstico se entiende el entusiasmo con que los historiadores explican el orden de Castilla y, a la vez, la advertencia permanente de la historiografía: no basta cambiar de gobierno si la estructura productiva sigue igual.",
    ]
    piura = [
        "Piura fue protagonista temprana: <strong>el 4 de enero de 1821 declaró su independencia</strong>, meses antes de la proclamación de San Martín en Lima, en una de las primeras decisiones de ese tipo del país. Económicamente, la región vivía de su campo y su puerto: <strong>hatos de cabras</strong> que daban cueros, <strong>jabonerías</strong> que fabricaban jabón con algarrobo, y los <strong>valles</strong> que empezaban a sembrar algodón para los mercados que se abrían.",
        "El puerto de Paita, que en el Virreinato había sido escala del Pacífico, recuperó vida con la libertad de comercio: barcos de varias naciones tocaban el norte. La lección local del tema es directa: la Independencia abrió las reglas, y regiones como Piura probaron fortuna con sus productos —cueros, jabón, algodón— en un mercado nacional e internacional que recién se formaba.",
    ]
    ejercicios = [
        ejercicio_res(1, "Calcular cuánto entró del préstamo de 1822",
                      "El contrato de 1822 pactó 1 200 000 libras esterlinas, pero en operaciones de este tipo el Estado llegó a recibir solo una fracción del monto. Calcula cuánto entró a las cajas si se recibió el 60 % del monto pactado y explica el problema económico.",
                      ["Recibido = 60 % de 1 200 000 = 0.60 × 1 200 000 = 720 000 libras.",
                       "Comprometido = 1 200 000 libras completas, más intereses."],
                      "La deuda se pagaba por el monto pactado aunque el dinero entrara parcialmente: el endeudamiento compromete ingresos futuros mayores a los recursos que realmente se reciben."),
        ejercicio_res(2, "Clasificar cargas fiscales",
                      "Clasifica cada carga como colonial (C) o republicana temprana (R): (a) quinto real; (b) contribución directa; (c) tributo indígena; (d) contribución de indígenas de 1826.",
                      ["(a) Quinto real: impuesto colonial sobre la plata.",
                       "(b) Contribución directa: impuesto republicano sobre rentas y propiedades.",
                       "(c) Tributo indígena: pago anual colonial.",
                       "(d) Contribución de indígenas: republican en su período, pero colonial en su origen y su carga."],
                      "(a) C; (b) R; (c) C; (d) R (con origen colonial). Cambió el nombre del Estado, no siempre la carga sobre la población."),
        ejercicio_res(3, "Comparar la moneda del Virreinato y la de la república",
                      "Explica dos diferencias entre la moneda del Virreinato y la circulación monetaria de la república temprana.",
                      ["El Virreinato tenía una moneda fuerte y reconocida (peso de a ocho, acuñada en grandes cantidades).",
                       "La república temprana circulaba monedas mezcladas de varios orígenes; el orden llegó con el sol en 1863."],
                      "Una moneda estable facilita precios, pagos y cuentas: el desorden monetario encarecía toda transacción."),
        ejercicio_res(4, "Razonar: ¿de dónde sacará el dinero un Estado sin minería?",
                      "El Perú republicano no tenía minería fuerte, estaba endeudado y la población ya soportaba muchas contribuciones. Explica qué opciones fiscales tenía el Estado y cuál resultó ser la gran solución de mediados del siglo XIX.",
                      ["Opciones: endeudarse afuera (traslada costos al futuro), cobrar aduanas al comercio libre, subir contribuciones internas (insostenible).",
                       "La gran solución fue una renta nueva y grande: la venta del guano de las islas al exterior desde 1841."],
                      "Cuando la base productiva es débil, el Estado busca rentas externas: el guano financió el ordenamiento de Castilla, pero también inauguró la dependencia del modelo exportador."),
    ]
    sintesis = [
        "La Independencia (1821-1824) cambió las reglas económicas —fin del monopolio, libertad de comercio— pero no trajo de inmediato riqueza fiscal: la caja nació vacía.",
        "La primera deuda externa (1822, 1 200 000 libras) mostró el problema clásico del endeudamiento: compromete ingresos futuros.",
        "El Estado nuevo se financió con aduanas y contribuciones; la contribución de indígenas, abolida en 1821, volvió en 1826.",
        "El caudillismo drenó recursos e impidió inversiones estables: inestabilidad política es también un problema económico.",
        "Con Castilla (consolidación de 1849, abolición de 1854) y el sol (1863) el país se ordenó, financiado ya por la renta del guano.",
    ]
    glosario = [
        ("Independencia del Perú", "Proclamación del 28 de julio de 1821; consolidada con la batalla de Ayacucho (9 de diciembre de 1824)."),
        ("Batalla de Ayacucho", "Victoria decisiva de 1824 que consolidó la Independencia."),
        ("Deuda externa", "Dinero que el Estado debe a prestamistas de otros países; la primera fue el préstamo londinense de 1822."),
        ("Libertad de comercio", "Apertura de los puertos a comerciantes de cualquier nación después de la Independencia."),
        ("Aduanas", "Impuestos que se cobran al comercio exterior; ingreso central del Estado temprano."),
        ("Contribución directa", "Impuesto republicano sobre las rentas y propiedades declaradas."),
        ("Contribución de indígenas", "Antiguo tributo colonial restaurado en 1826 con otro nombre."),
        ("Caudillismo", "Etapa de caudillos militares y revoluciones constantes que drenó la caja fiscal."),
        ("Desorden monetario", "Circulación de monedas de varios orígenes durante la república temprana."),
        ("Sol", "Moneda nacional peruana adoptada en 1863 con sistema decimal."),
        ("Ramón Castilla", "Presidente que consolidó la deuda interna (1849) y abolió la esclavitud (1854)."),
        ("Consolidación de la deuda", "Unificación y ordenamiento de las deudas del Estado (1849)."),
        ("Abolición de la esclavitud", "Decreto de 1854; los dueños fueron compensados con bonos pagados con la renta del guano."),
        ("Cascarilla", "Corteza andina demandada por la farmacia europea; producto de exportación previo al gran auge del guano."),
        ("Hato", "Explotación de ganado menor, como las cabras de Piura."),
        ("Jabonería", "Taller que fabrica jabón; en Piura, con algarrobo."),
        ("Paita", "Puerto piurano reactivado con la libertad de comercio."),
        ("Estado naciente", "La república en sus primeros decenios: instituciones y finanzas en formación."),
    ]
    biblio = [
        "Basadre, J. (1968). <em>Historia de la República del Perú</em>. Lima. Referencia clásica de la vida económica y política republicana.",
        "Contreras, C. y Cueto, M. (2000). <em>Historia del Perú contemporáneo</em>. Lima, Fondo Editorial PUCP. Panorama económico desde la Independencia.",
        "Quiroz, A. W. (1987). <em>Historia de la deuda externa del Perú</em>. Lima. El préstamo de 1822 y sus consecuencias fiscales.",
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre deuda pública e impuestos.",
        "Banco Central de Reserva del Perú. Material institucional sobre la historia monetaria del Perú (referencia general).",
        "Biblioteca Nacional del Perú y Ministerio de Cultura. Material divulgativo sobre la Independencia del Perú (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Línea de tiempo económica de la república temprana (esquema didáctico).</strong> Seis hitos que ordenan el tema: proclamación (1821), préstamo de Londres (1822), restauración de la contribución (1826), consolidación de la deuda interna (1849), abolición de la esclavitud (1854) y moneda nacional (1863). Esquema elaborado para la clase.</figcaption>
      <svg width="780" height="330" viewBox="0 0 780 330" role="img" aria-label="Línea de tiempo económica 1821-1863">
        <defs>
          <marker id="m04b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <line x1="40" y1="170" x2="740" y2="170" stroke="#1f3a5f" stroke-width="2.2" marker-end="url(#m04b)"/>
        <text x="742" y="186" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">tiempo</text>
        <line x1="90" y1="170" x2="90" y2="120" stroke="#7a1e1e" stroke-width="1.8"/>
        <rect x="30" y="70" width="120" height="50" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="90" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">1821</text>
        <text x="90" y="108" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#20242c">proclamación</text>
        <line x1="210" y1="170" x2="210" y2="220" stroke="#8a5a13" stroke-width="1.8"/>
        <rect x="150" y="222" width="120" height="50" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="210" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">1822</text>
        <text x="210" y="260" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#20242c">préstamo de Londres</text>
        <line x1="330" y1="170" x2="330" y2="120" stroke="#7a1e1e" stroke-width="1.8"/>
        <rect x="270" y="70" width="120" height="50" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="330" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">1826</text>
        <text x="330" y="108" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#20242c">contribución restaurada</text>
        <line x1="450" y1="170" x2="450" y2="220" stroke="#3c6e3c" stroke-width="1.8"/>
        <rect x="390" y="222" width="120" height="50" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="450" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">1849</text>
        <text x="450" y="260" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#20242c">consolidación de la deuda</text>
        <line x1="570" y1="170" x2="570" y2="120" stroke="#3c6e3c" stroke-width="1.8"/>
        <rect x="510" y="70" width="120" height="50" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="570" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">1854</text>
        <text x="570" y="108" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#20242c">abolición de la esclavitud</text>
        <line x1="690" y1="170" x2="690" y2="220" stroke="#1f3a5f" stroke-width="1.8"/>
        <rect x="630" y="222" width="120" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="690" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">1863</text>
        <text x="690" y="260" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#20242c">sol, moneda nacional</text>
        <rect x="30" y="292" width="720" height="30" rx="6" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.4"/>
        <text x="46" y="312" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">Piura: declaración de independencia, 4 de enero de 1821 — antes de la proclamación general.</text>
        <text x="46" y="326" text-anchor="start" font-family="Segoe UI, Arial" font-size="9.5" fill="#8b97a8">Esquema didáctico de estudio; las fechas son referentes históricos de carácter general.</text>
      </svg>
    </figure>'''


CUE_A = [
    ("La Independencia del Perú fue proclamada el:",
     "28 de julio de 1821.",
     "9 de diciembre de 1824.",
     "4 de enero de 1821.",
     "5 de diciembre de 1854.", "A"),
    ("La batalla que consolidó la Independencia fue:",
     "la de Junín, en 1821.",
     "la de Ayacucho, en 1824.",
     "la de Chacamarca.",
     "la de Portobelo.", "B"),
    ("La primera deuda externa del Perú se contrató en Londres en:",
     "1819.",
     "1841.",
     "1822.",
     "1863.", "C"),
    ("La contribución de indígenas se restauró en 1826 porque:",
     "la minería había crecido.",
     "la caja fiscal del Estado nuevo seguía vacía.",
     "España lo exigía.",
     "el guano ya cubría todo el presupuesto.", "D"),
    ("El caudillismo perjudicó la economía porque:",
     "atraía inversiones extranjeras estables.",
     "generaba gastos militares y revoluciones que desalientan la inversión.",
     "aumentaba la producción de plata.",
     "creaba monedas estables.", "B"),
    ("Ramón Castilla es recordado económicamente por:",
     "crear el quinto real.",
     "consolidar la deuda interna (1849) y ordenar las finanzas con la renta del guano.",
     "fundar Portobelo.",
     "cerrar las aduanas.", "A"),
    ("En 1863 el Perú adoptó como moneda nacional:",
     "el peso de a ocho.",
     "la libra esterlina.",
     "el sol.",
     "el real de a cuatro.", "C"),
    ("La libertad de comercio tras la Independencia significó:",
     "prohibir el comercio exterior.",
     "volver al monopolio español.",
     "que solo España podía vender en el Perú.",
     "abrir los puertos a comerciantes de cualquier nación.", "D"),
    ("La cascarilla fue:",
     "un producto de exportación andino demandado por la farmacia europea.",
     "una moneda colonial.",
     "un impuesto republicano.",
     "una mina de mercurio.", "A"),
    ("Piura declaró su independencia el:",
     "28 de julio de 1821.",
     "4 de enero de 1821.",
     "9 de diciembre de 1824.",
     "2 de mayo de 1866.", "B"),
    ("Los hatos y jabonerías de Piura producían:",
     "plata refinada para España.",
     "telas para las fábricas europeas.",
     "cueros y jabón de algarrobo para los mercados regionales.",
     "monedas de cobre.", "C"),
    ("La principal debilidad fiscal de la república temprana era:",
     "demasiados puertos abiertos.",
     "la abundancia de monedas fuertes.",
     "el exceso de minería.",
     "depender de pocos ingresos y no tener una minería fuerte.", "D"),
    ("El guano empezó a convertirse en la gran renta pública hacia:",
     "1841.",
     "1821.",
     "1863.",
     "1908.", "A"),
    ("Sobre el préstamo de 1822, la lección económica correcta es:",
     "resolvió para siempre los problemas fiscales.",
     "el endeudamiento compromete ingresos futuros.",
     "las deudas no generan costos.",
     "se prohibió el comercio después de firmarlo.", "B"),
]

FILAS_B = [
    ("La Independencia se consolidó con la batalla de Ayacucho el 9 de diciembre de 1824.", "V"),
    ("El préstamo de 1822 resolvió definitivamente los problemas fiscales del Perú.", "F"),
    ("Tras la Independencia, los puertos peruanos se abrieron al comercio de cualquier nación.", "V"),
    ("El caudillismo favoreció la inversión porque daba estabilidad política.", "F"),
    ("San Martín abolió la contribución de indígenas en 1821 y, ante la caja vacía, se restauró en 1826.", "V"),
    ("El sol se creó como moneda nacional antes de la Independencia.", "F"),
    ("Piura fue una de las primeras ciudades en declarar su independencia (4 de enero de 1821).", "V"),
    ("Las jabonerías piuranas producían plata refinada para exportar.", "F"),
]

JUST_B = {
    1: ("V", "San Martín proclamó la Independencia en 1821; Ayacucho (1824) la consolidó."),
    2: ("F", "El dinero que entró fue parcial, pero la deuda se comprometió completa. Corrección: el préstamo de 1822 trasladó costos al futuro en vez de resolverlos."),
    3: ("V", "Terminó el monopolio español: los puertos quedaron abiertos al comercio de cualquier nación."),
    4: ("F", "Cada revolución drenaba recursos y espantaba inversiones. Corrección: la inestabilidad desalienta la inversión y la recaudación."),
    5: ("V", "Abolida por San Martín en 1821; restaurada en 1826 ante la falta de ingresos."),
    6: ("F", "El sol se adoptó en 1863. Corrección: durante la república temprana circulaban monedas de varios orígenes."),
    7: ("V", "Piura declaró su independencia el 4 de enero de 1821, meses antes de la proclamación de San Martín."),
    8: ("F", "Producían jabón de algarrobo y cueros de los hatos. Corrección: la plata no era producto piurano de esa época."),
}

ITEMS_C = [
    "La deuda que el Estado peruano contrató en Londres en 1822 se conoce como la primera ____________________ del Perú.",
    "La batalla de ____________________ (9 de diciembre de 1824) consolidó la Independencia.",
    "El pago anual restaurado en 1826 sobre los hombres indígenas adultos se llamó ____________________.",
    "El impuesto republicano sobre las rentas y propiedades declaradas se llamó ____________________.",
    "La ciudad de ____________________ declaró su independencia el 4 de enero de 1821.",
    "La moneda nacional adoptada en 1863 se llama ____________________.",
]

JUST_C = [
    ("deuda externa", "Comprometió ingresos futuros: la primera lección de endeudamiento público del país."),
    ("Ayacucho", "La victoria de Sucre sobre el ejército realista cerró la etapa militar de la Independencia."),
    ("contribución de indígenas", "El antiguo tributo colonial regresó con otro nombre ante la caja vacía."),
    ("contribución directa", "Gravaba las rentas y propiedades que cada propietario declaraba."),
    ("Piura", "Una de las primeras declaraciones de independencia del país."),
    ("sol", "Moneda de sistema decimal que ordenó la circulación monetaria."),
]

PARES_D = [
    ("Batalla de Ayacucho", "A. Consolidó la Independencia en 1824."),
    ("Préstamo de 1822", "B. Primera deuda externa del Perú."),
    ("Contribución de indígenas", "C. Tributo anual restaurado en 1826."),
    ("Ramón Castilla", "D. Consolidó la deuda interna en 1849."),
    ("Sol", "E. Moneda nacional desde 1863."),
    ("Libertad de comercio", "F. Puertos abiertos tras la Independencia."),
]

D_RESP = ("1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
          "Ayacucho (A), préstamo de 1822 (B), contribución de indígenas (C), Ramón Castilla (D), sol (E) y libertad de comercio (F). Cada letra se usa una sola vez.")

BLOQUE_E = (
    "Ingresos del Estado republicano temprano (datos de estudio)",
    ["Fuente de ingreso", "De dónde venía", "Quién la aportaba", "Destino"],
    [("Aduanas", "Impuestos al comercio exterior", "Comerciantes y exportadores", "Gastos del Estado nuevo"),
     ("Contribución directa", "Rentas y propiedades declaradas", "Propietarios", "Cajas fiscales"),
     ("Contribución de indígenas", "Pago anual restaurado en 1826", "Hombres indígenas adultos", "Cajas fiscales (señal de debilidad)"),
     ("Renta del guano (desde 1841)", "Venta del guano de islas al exterior", "Compradores europeos", "Financiamiento del Estado")],
    ["¿Qué fuente de ingreso se restauró en 1826 y qué revela sobre la caja fiscal?",
     "¿Qué ingreso creció desde 1841 y qué producto lo generaba?",
     "¿Qué dos ingresos dependían del comercio exterior y por qué los puertos importaban?",
     "Explica por qué un Estado sin minería fuerte busca ingresos en el comercio y las contribuciones."])

JUST_E = {
    1: ("La contribución de indígenas", "Restaurada en 1826: que el Estado nuevo volviera al tributo colonial muestra que la caja estaba vacía."),
    2: ("La renta del guano", "Desde 1841 el abono natural de las islas se vendió al exterior y se volvió la gran renta pública."),
    3: ("Las aduanas y la renta del guano", "Ambas dependen del comercio exterior: por eso los puertos —como Paita en el norte— eran estratégicos para el presupuesto."),
    4: ("Respuesta esperada",
        "Sin minería fuerte, el Estado debe gravar lo que existe: el comercio que pasa por los puertos (aduanas) y las rentas declaradas (contribuciones). El endeudamiento solo traslada el problema al futuro; la solución de fondo es una base productiva nueva, que llegó con el guano."),
}

ITEMS_F = [
    "El préstamo de 1822 fue de 1 200 000 libras; el Estado recibió solo el 60 % del monto y se comprometió a devolverlo todo con intereses. Calcula cuánto recibió y explica en dos pasos el problema económico del endeudamiento.",
    "Caso: un Estado republicano sin minería fuerte, con deudas y gastos militares, debe decidir entre subir las contribuciones internas o apoyarse en las aduanas del comercio libre. Identifica el problema económico, evalúa las dos alternativas y entrega una conclusión razonada.",
    "El Estado recauda en un año 400 000 pesos de aduanas, 150 000 de contribución directa y 100 000 de contribución de indígenas. Calcula el total recaudado y el porcentaje que representan las aduanas.",
    "¿Por qué decimos que la Independencia cambió las reglas económicas (monopolio por libertad) pero no resolvió de inmediato el problema de la pobreza fiscal?",
    "Compara la meta económica del Virreinato con la de la república temprana a partir de la fuente principal de ingresos de cada período.",
    "¿Qué lecciones deja la república temprana para entender la deuda pública y los impuestos del Perú actual?",
]

JUST_F = {
    1: ("Respuesta esperada",
        "Recibido = 60 % de 1 200 000 = 720 000 libras. Paso 1: el Estado comprometió devolver 1 200 000 más intereses. Paso 2: el ingreso real fue menor al compromiso, así que ingresos futuros quedaron hipotecados: por eso el endeudamiento traslada costos al futuro."),
    2: ("Respuesta esperada",
        "Problema: la caja vacía con base productiva débil. Alternativa 1 (subir contribuciones): ingreso rápido pero carga sobre una población pobre y agotada; riesgo de descontento. Alternativa 2 (aduanas): crece con el comercio libre, menos dolorosa, pero requiere puertos activos. Conclusión razonada: la opción sostenible es la que sigue al comercio; de hecho, el Estado combinó ambas y terminó apoyándose en una renta nueva (guano)."),
    3: ("Respuesta esperada",
        "Total = 400 000 + 150 000 + 100 000 = 650 000 pesos. Aduanas = 400 000 ÷ 650 000 ≈ 61.5 %. El comercio exterior era la columna vertebral de la recaudación temprana."),
    4: ("Respuesta esperada",
        "Las reglas cambiaron: se acabaron el monopolio y el quinto real, y los puertos se abrieron. Pero la riqueza fiscal dependía de la producción y de la minería, que seguían débiles; además, fundar el Estado costó deudas y gastos militares. Cambiar las reglas es instantáneo; construir la capacidad productiva y recaudatoria toma décadas."),
    5: ("Respuesta esperada",
        "Virreinato: la meta era extraer plata para España, con quinto real y tributos. República temprana: la meta es sostener un Estado propio, con aduanas, contribuciones y deuda propia. La plata ya no sale para España; ahora el problema es llenar la caja del país."),
    6: ("Respuesta esperada",
        "Que el endeudamiento compromete ingresos futuros (lección de 1822), que la estabilidad política es condición de la inversión, que una moneda ordenada facilita la economía (sol, 1863) y que no se puede cargar los impuestos siempre a la misma población."),
}


def sol_cuest():
    return sol_cuest_rows(CUE_A, FILAS_B, JUST_B, ITEMS_C, JUST_C, D_RESP,
                          JUST_E, JUST_F)


def cuestionario_body():
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (los costos económicos de la Independencia, la primera deuda externa y el ordenamiento de Castilla, las contribuciones y las aduanas del Estado temprano, el caudillismo como problema económico y la huella republicana en Piura) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los cálculos son ejemplos de estudio; los referentes históricos (San Martín, Ayacucho, préstamo de 1822, Bolívar, Castilla, sol de 1863, declaración piurana del 4 de enero de 1821) son de carácter general según la bibliografía. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: creer que la Independencia trajo riqueza inmediata, confundir la fecha de la proclamación con la de Ayacucho, olvidar que la contribución de indígenas volvió en 1826, pensar que el préstamo de 1822 resolvió el problema fiscal y desconocer la declaración de independencia de Piura.")
    return tpl.cuestionario_body(CUE_A, FILAS_B, ITEMS_C, PARES_D, BLOQUE_E,
                                ITEMS_F, sol_cuest(), obs)
