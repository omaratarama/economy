#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 04 de 2.º de secundaria — Costos, ingresos y beneficios empresariales:
separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "04"
NOMBRE = "Costos, ingresos y beneficios empresariales"
CARPETA = "04_COSTOS_INGRESOS_Y_BENEFICIOS_EMPRESARIALES"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El resultado económico de la empresa.</strong> Toda empresa compara dos flujos: el dinero que sale para producir (costos) y el dinero que entra por las ventas (ingresos). La diferencia entre ambos determina el beneficio o la pérdida, y el punto exacto en el que se igualan se llama punto de equilibrio. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="310" viewBox="0 0 780 310" role="img" aria-label="Esquema del resultado económico de la empresa">
        <defs>
          <marker id="m04a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="290" y="14" width="200" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">EMPRESA</text>
        <line x1="330" y1="56" x2="220" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m04a)"/>
        <line x1="450" y1="56" x2="560" y2="92" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m04a)"/>
        <rect x="50" y="94" width="310" height="96" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="205" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">COSTOS (dinero que sale)</text>
        <text x="205" y="138" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Costo fijo: no cambia con la producción</text>
        <text x="205" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Costo variable: sube o baja con la producción</text>
        <text x="205" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">Costo total = CF + CV · Costo medio = CT ÷ Q</text>
        <rect x="420" y="94" width="310" height="96" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="575" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">INGRESOS (dinero que entra)</text>
        <text x="575" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Ingreso total = precio × cantidad vendida</text>
        <text x="575" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Ingreso medio = precio de cada unidad</text>
        <text x="575" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Cada boleta registrada mide el ingreso</text>
        <line x1="205" y1="190" x2="300" y2="226" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m04a)"/>
        <line x1="575" y1="190" x2="480" y2="226" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m04a)"/>
        <rect x="220" y="228" width="340" height="46" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="390" y="248" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">RESULTADO: BENEFICIO = IT − CT</text>
        <text x="390" y="266" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">positivo: beneficio · negativo: pérdida · cero: punto de equilibrio</text>
        <text x="390" y="296" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">Con margen de contribución = P − costo variable unitario: punto de equilibrio = CF ÷ margen</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Costos, ingreso y punto de equilibrio de un puesto de emolientes (datos de estudio).</strong> El costo fijo (S/300 al mes) no cambia; el costo variable crece con cada vaso (S/0.80); el costo total los suma. La línea de ingreso total (S/1.60 por vaso) cruza a la del costo total en el punto de equilibrio: 375 vasos, S/600. Antes de ese cruce hay pérdida; después, beneficio. Esquema didáctico con cifras de estudio, no estadística oficial.</figcaption>
      <svg width="700" height="370" viewBox="0 0 700 370" role="img" aria-label="Costos, ingreso y punto de equilibrio">
        <defs>
          <marker id="m04b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="300" x2="655" y2="300" stroke="#20242c" stroke-width="1.6" marker-end="url(#m04b)"/>
        <line x1="70" y1="300" x2="70" y2="45" stroke="#20242c" stroke-width="1.6" marker-end="url(#m04b)"/>
        <text x="650" y="318" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">vasos vendidos por mes →</text>
        <text x="52" y="52" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">S/ ↑</text>
        <line x1="70" y1="210" x2="640" y2="210" stroke="#1f3a5f" stroke-width="2"/>
        <text x="90" y="204" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">Costo fijo: S/300 (no cambia)</text>
        <line x1="70" y1="300" x2="640" y2="156" stroke="#3c6e3c" stroke-width="2"/>
        <text x="500" y="205" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">Costo variable: S/0.80 × Q</text>
        <line x1="70" y1="210" x2="640" y2="66" stroke="#7a1e1e" stroke-width="2"/>
        <text x="380" y="82" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">Costo total = CF + CV</text>
        <line x1="70" y1="300" x2="640" y2="12" stroke="#5b3d86" stroke-width="2"/>
        <text x="560" y="40" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#5b3d86">Ingreso total: S/1.60 × Q</text>
        <line x1="426" y1="120" x2="426" y2="300" stroke="#8a5a13" stroke-width="1.2" stroke-dasharray="5,4"/>
        <line x1="70" y1="120" x2="426" y2="120" stroke="#8a5a13" stroke-width="1.2" stroke-dasharray="5,4"/>
        <circle cx="426" cy="120" r="5" fill="#8a5a13"/>
        <text x="440" y="112" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">Punto de equilibrio: 375 vasos, S/600</text>
        <text x="356" y="252" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">zona de pérdida (IT &lt; CT)</text>
        <text x="470" y="160" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">zona de beneficio (IT &gt; CT)</text>
        <text x="150" y="318" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">0</text>
        <text x="426" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">375</text>
        <text x="640" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">600</text>
        <text x="60" y="214" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">300</text>
        <text x="60" y="124" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">600</text>
        <text x="360" y="346" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Después del cruce, cada vaso adicional deja un margen de S/0.80 de beneficio.</text>
        <text x="360" y="362" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "En 1.º de secundaria se estudiaron los ingresos y los gastos del hogar y, más adelante, el presupuesto y el ahorro. En este grado ya se conocen la producción y los factores productivos, así como la empresa y el empresario. Falta la pregunta que todo dueño de negocio se hace cada mes: <strong>¿gano o pierdo?</strong> Para responderla, la economía organiza las cuentas de la empresa en tres medidas: los <strong>costos</strong>, los <strong>ingresos</strong> y el <strong>beneficio</strong>.",
        "El tema usa ejemplos cercanos: un puesto de emolientes, un taller de cerámica de Chulucanas, una bodega de barrio y una agroexportadora de mango. Todos, del más pequeño al más grande, trabajan con la misma lógica: pagan costos fijos y variables, cobran un precio, registran sus ventas y comparan. Esa comparación —y el cálculo del <strong>punto de equilibrio</strong>— es la base de toda decisión empresarial seria.",
    ]
    proposito = [
        "Clasificar los costos de una empresa en fijos y variables y calcular el costo total y el costo medio.",
        "Calcular el ingreso total a partir del precio y de la cantidad vendida, con el registro de las boletas.",
        "Determinar el beneficio o la pérdida comparando el ingreso total con el costo total, y calcular el punto de equilibrio.",
        "Aplicar estos cálculos a casos de empresas peruanas y piuranas y valorar el registro ordenado de cada operación.",
    ]
    desarrollo = [
        ("3.1 El resultado económico de la empresa", [
            "Una empresa produce para vender y cada venta deja un <strong>ingreso</strong>: el dinero que entra. Para producir asume <strong>costos</strong>: el dinero que sale en alquileres, insumos, sueldos y materiales. El <strong>beneficio</strong> (o utilidad) es la diferencia entre el ingreso total y el costo total; si la diferencia es negativa, la empresa registra una <strong>pérdida</strong>; si es exactamente cero, la empresa está en su <strong>punto de equilibrio</strong>: no gana ni pierde, solo cubre sus costos.",
            "Esta comparación es simple, pero exige orden: saber exactamente cuánto entra, cuánto sale y por qué concepto. Por eso las boletas, los recibos y los registros de ventas no son un trámite: son la materia prima de la decisión empresarial. Un negocio que no registra no puede saber si gana, ni cuánto puede bajar su precio, ni si le conviene ampliarse.",
        ]),
        ("3.2 Los costos: fijos, variables, totales y medios", [
            "Los <strong>costos fijos</strong> no cambian con la cantidad producida: se pagan aunque la empresa no produzca nada, como el alquiler del local, el permiso municipal, el sueldo mensual del administrador o el seguro anual. Los <strong>costos variables</strong> suben o bajan con la producción: la materia prima, los insumos, las cajas y empaques de cada pedido o la comisión que se paga por cada venta. El <strong>costo total</strong> es la suma de ambos: CT = CF + CV.",
            "El <strong>costo medio</strong> (o unitario) se obtiene dividiendo el costo total entre la cantidad producida: CMe = CT ÷ Q. Al producir más, el costo fijo se reparte entre más unidades y el costo medio tiende a bajar; por eso las plantas procesadoras grandes producen más barato por unidad que un taller pequeño. El <strong>costo marginal</strong>, que se estudia en cursos avanzados, mide lo que cuesta producir una unidad adicional; aquí basta entender que, mientras el precio cubra el costo variable de cada unidad y contribuya a los fijos, producir más acerca a la empresa a su punto de equilibrio.",
        ]),
        ("3.3 Los ingresos de la empresa", [
            "El <strong>ingreso total</strong> se calcula multiplicando el precio por la cantidad vendida: IT = P × Q. Si el puesto de emolientes vende 500 vasos a S/1.60, su ingreso total es S/800. El <strong>ingreso medio</strong> es el ingreso por unidad vendida y coincide con el precio. El <strong>ingreso marginal</strong> es lo que se gana al vender una unidad adicional; en este nivel, coincide con el precio cuando todos los vasos se venden al mismo valor.",
            "Los ingresos dependen de los clientes: si la demanda del producto es alta, la empresa puede vender más o a mejor precio; si baja, debe ajustar. Esa relación entre precio y cantidad vendida se estudiará a detalle en los temas de mercado y demanda; por ahora basta entender que el ingreso no lo decide solo el empresario: lo determina el mercado.",
        ]),
        ("3.4 El beneficio y el punto de equilibrio", [
            "El <strong>beneficio</strong> se obtiene restando: B = IT − CT. Con las cifras del puesto de emolientes (costo fijo S/300, costo variable S/0.80 por vaso, precio S/1.60), si se venden 500 vasos el ingreso es S/800 y el costo total S/700: hay un beneficio de S/100. Si se venden 300 vasos, el ingreso S/480 no cubre el costo total S/540: hay una pérdida de S/60.",
            "El <strong>margen de contribución</strong> es lo que aporta cada unidad vendida para cubrir los costos fijos: precio menos costo variable unitario (S/1.60 − S/0.80 = S/0.80). El <strong>punto de equilibrio</strong> en unidades se calcula dividiendo los costos fijos entre ese margen: 300 ÷ 0.80 = 375 vasos. Vendidos 375 vasos, el ingreso (S/600) iguala al costo total (S/600). Si el precio fuera menor que el costo variable unitario, el margen sería negativo: cada venta aumentaría la pérdida y no existiría punto de equilibrio alcanzable.",
        ]),
        ("3.5 Decidir con números: la lección del tema", [
            "Con estas medidas el empresario piurano puede decidir: cuánto debe vender como mínimo para no perder, si le conviene bajar el precio (el punto de equilibrio sube), si puede asumir un alquiler mayor o cuántas unidades adicionales necesita para pagar un nuevo sueldo. La agroexportadora que planea cosechar 2 000 cajas con costo fijo de S/24 000, precio de S/22 y costo variable de S/10 por caja verifica con la misma fórmula: margen S/12, punto de equilibrio 2 000 cajas; cada caja adicional deja S/12.",
            "La lección es doble. Primero, el beneficio no es «lo que queda en la caja»: es la diferencia calculada entre ingreso total y costo total, con todos los costos registrados. Segundo, el punto de equilibrio convierte la meta de vender en una meta concreta: transforma el deseo de «no perder» en un número que se puede perseguir cada mes con el registro de las boletas.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Costos fijos y costos variables",
        ["Aspecto", "Costo fijo", "Costo variable"],
        [22, 38, 40],
        [
            ("Definición", "No cambia con la cantidad producida.", "Sube o baja según la cantidad producida."),
            ("Ejemplos", "Alquiler, permiso municipal, sueldo del administrador, seguro anual.", "Materia prima, insumos, empaques, comisión por venta."),
            ("Si se produce cero", "Se paga igual.", "No se paga, porque no hay producción."),
            ("Si se produce más", "Sigue siendo el mismo monto.", "Crece junto con la producción."),
            ("En la fórmula", "CF del costo total (CT = CF + CV).", "CV del costo total (CT = CF + CV)."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Medidas de costos e ingresos (puesto de emolientes, datos de estudio)",
            ["Medida", "Cómo se calcula", "Ejemplo del puesto de emolientes"],
            [24, 36, 40],
            [
                ("Costo fijo", "El que no cambia con la producción.", "S/300 al mes (espacio y permiso)."),
                ("Costo variable", "Costo variable unitario × cantidad.", "S/0.80 × 500 vasos = S/400."),
                ("Costo total", "CF + CV.", "S/300 + S/400 = S/700."),
                ("Costo medio", "CT ÷ Q.", "S/700 ÷ 500 = S/1.40 por vaso."),
                ("Ingreso total", "P × Q.", "S/1.60 × 500 = S/800."),
                ("Beneficio", "IT − CT.", "S/800 − S/700 = S/100."),
                ("Margen de contribución", "P − costo variable unitario.", "S/1.60 − S/0.80 = S/0.80."),
                ("Punto de equilibrio", "CF ÷ margen de contribución.", "S/300 ÷ S/0.80 = 375 vasos."),
            ]),
        (
            "Cuadro comparativo 3. Tres resultados posibles de la empresa (datos de estudio)",
            ["Resultado", "Cuándo ocurre", "Ejemplo del puesto de emolientes"],
            [22, 38, 40],
            [
                ("Beneficio", "IT mayor que CT.", "Con 500 vasos: S/800 − S/700 = +S/100."),
                ("Punto de equilibrio", "IT igual a CT.", "Con 375 vasos: S/600 − S/600 = 0."),
                ("Pérdida", "IT menor que CT.", "Con 300 vasos: S/480 − S/540 = −S/60."),
            ]),
        (
            "Cuadro comparativo 4. Piura: tres negocios y su estructura de costos (datos de estudio)",
            ["Negocio", "Costo fijo típico", "Costo variable típico"],
            [30, 35, 35],
            [
                ("Puesto de emolientes", "Espacio y permiso mensuales.", "Vaso, insumos y azúcar de cada venta."),
                ("Taller de cerámica de Chulucanas", "Alquiler del taller y horno.", "Arcilla, pigmentos y empaques por pieza."),
                ("Agroexportadora de mango", "Almacén, frío y administrativos.", "Cajas, cosecha y transporte por tonelada."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: las líneas del gráfico cuentan la historia del mes del puesto de emolientes. Al inicio (pocas ventas), el costo total está por encima del ingreso: zona de pérdida. En el cruce —375 vasos— se cubren todos los costos. Después de ese punto, cada vaso aporta S/0.80 al beneficio. Por eso el empresario no pregunta solo «¿cuánto vendí?», sino «¿vendí lo suficiente para pasar el cruce?».",
    ]
    peru = [
        "En el Perú, la mayoría de empresas son <strong>mipymes</strong> (micro y pequeñas empresas): bodegas, pollerías, talleres y servicios. Para todas, el cálculo de costos, ingresos y beneficio es la herramienta básica de supervivencia. El Ministerio de la Producción y el Banco Central de Reserva del Perú difunden estudios sobre la competitividad de las empresas peruanas que muestran, entre otros factores, la importancia de registrar operaciones y conocer la estructura de costos. Cuando una empresa formaliza sus ventas con boletas y comprobantes, obtiene la información exacta que exigen las fórmulas de este tema.",
    ]
    piura = [
        "Piura ofrece ejemplos de todos los tamaños. El puesto de emolientes del mercado compara cada mes sus vasos vendidos con su alquiler; el taller de cerámica de <strong>Chulucanas</strong> calcula cuántas piezas necesita vender para cubrir el horno y la arcilla; la cevichería de Máncora ajusta su menú según el ingreso por mesa; y la <strong>agroexportadora de mango</strong> planifica sus cajas de cosecha con el mismo punto de equilibrio que el puesto pequeño. El estudiante puede preguntar en un negocio cercano cuál es su costo fijo más pesado y cuál su costo variable: descubrirá que este tema es la contabilidad mínima de la vida económica real, y que sin boletas ni registros ese cálculo es imposible.",
    ]
    ejercicios = [
        ejercicio_res(1, "Ingreso, costo y beneficio del taller de cerámica",
                      "El taller de Chulucanas paga S/800 de costos fijos al mes; cada pieza le cuesta S/12 de insumos y la vende a S/20. En un mes vende 120 piezas. Calcula el ingreso total, el costo total y el beneficio.",
                      ["Ingreso total: IT = P × Q = S/20 × 120 = S/2 400.",
                       "Costo variable: S/12 × 120 = S/1 440; costo total: CT = S/800 + S/1 440 = S/2 240.",
                       "Beneficio: B = IT − CT = S/2 400 − S/2 240 = S/160."],
                      "IT S/2 400; CT S/2 240; beneficio S/160. El taller vendió más que su punto de equilibrio de 100 piezas."),
        ejercicio_res(2, "Punto de equilibrio del puesto de emolientes",
                      "El puesto tiene costo fijo de S/300 al mes, costo variable de S/0.80 por vaso y precio de S/1.60. ¿Cuántos vasos debe vender al mes para no perder?",
                      ["Margen de contribución: P − cvu = S/1.60 − S/0.80 = S/0.80 por vaso.",
                       "Punto de equilibrio: CF ÷ margen = S/300 ÷ S/0.80 = 375 vasos.",
                       "Comprobación: ingreso S/1.60 × 375 = S/600; costo total S/300 + S/0.80 × 375 = S/600."],
                      "375 vasos al mes: en ese nivel el ingreso total iguala al costo total (S/600) y el beneficio es cero."),
        ejercicio_res(3, "Clasificar los costos de una agroexportadora",
                      "Clasifica cada costo de una agroexportadora de mango como fijo (F) o variable (V): (a) alquiler del almacén; (b) pago por caja cosechada; (c) sueldo mensual del administrador; (d) combustible de los camiones según los viajes; (e) seguro anual; (f) cajas y empaques de cada pedido.",
                      ["(a) F: se paga aunque la cosecha varíe.",
                       "(b) V: depende de cuántas cajas se cosechen.",
                       "(c) F: sueldo mensual fijo del personal administrativo.",
                       "(d) V: crece con el número de viajes y toneladas.",
                       "(e) F: monto pactado por todo el año.",
                       "(f) V: solo se compra si hay pedidos que empacar."],
                      "(a) F; (b) V; (c) F; (d) V; (e) F; (f) V. El criterio es siempre el mismo: ¿cambia con la cantidad producida o vendida?"),
        ejercicio_res(4, "Qué pasa con el punto de equilibrio si baja el precio",
                      "El taller de cerámica del ejercicio 1 rebaja su precio de S/20 a S/18 para vender más, con los mismos costos (CF S/800; cvu S/12). ¿Cuál es su nuevo punto de equilibrio?",
                      ["Nuevo margen de contribución: S/18 − S/12 = S/6 por pieza.",
                       "Nuevo punto de equilibrio: S/800 ÷ S/6 = 133.33; como no se vende una fracción, se redondea a 134 piezas.",
                       "Comparación: antes necesitaba 100 piezas; ahora necesita 134."],
                      "134 piezas: al bajar el precio el margen se reduce y el punto de equilibrio sube. Bajar precios exige revisar costos antes de decidir."),
    ]
    sintesis = [
        "Los costos fijos no cambian con la producción; los variables sí; el costo total es su suma y el costo medio se obtiene al dividir entre las unidades.",
        "El ingreso total es el precio por la cantidad vendida; su registro con boletas es la base de todo cálculo serio.",
        "El beneficio es la diferencia entre ingreso total y costo total; negativo significa pérdida; cero, punto de equilibrio.",
        "El margen de contribución (precio − costo variable unitario) permite calcular el punto de equilibrio: costos fijos ÷ margen.",
        "Las empresas piuranas —del puesto de emolientes a la agroexportadora— usan la misma lógica para decidir precios, metas de venta y gastos.",
    ]
    glosario = [
        ("Empresa", "Organización que combina factores productivos para producir y vender bienes o servicios."),
        ("Costo de producción", "Dinero que la empresa destina a producir sus bienes o servicios."),
        ("Costo fijo", "Costo que no cambia con la cantidad producida: alquiler, permiso, sueldos administrativos."),
        ("Costo variable", "Costo que sube o baja con la cantidad producida: insumos, materia prima, empaques."),
        ("Costo total", "Suma del costo fijo y el costo variable (CT = CF + CV)."),
        ("Costo medio", "Costo total dividido entre la cantidad producida (CMe = CT ÷ Q)."),
        ("Costo marginal", "Costo de producir una unidad adicional; se estudia a detalle en cursos avanzados."),
        ("Ingreso", "Dinero que entra a la empresa por sus ventas."),
        ("Ingreso total", "Precio multiplicado por la cantidad vendida (IT = P × Q)."),
        ("Ingreso medio", "Ingreso por unidad vendida; coincide con el precio."),
        ("Ingreso marginal", "Ingreso que aporta la venta de una unidad adicional."),
        ("Beneficio o utilidad", "Diferencia entre el ingreso total y el costo total cuando el ingreso es mayor."),
        ("Pérdida", "Resultado negativo: el costo total supera al ingreso total."),
        ("Punto de equilibrio", "Cantidad en la que el ingreso total iguala al costo total: beneficio cero."),
        ("Margen de contribución", "Precio menos costo variable unitario: lo que aporta cada venta a cubrir los costos fijos."),
        ("Mipyme", "Micro y pequeña empresa; la mayoría de las empresas peruanas."),
        ("Registro de operaciones", "Anotación ordenada de ventas y costos con boletas y comprobantes."),
        ("Rentabilidad", "Capacidad de una empresa de generar beneficio respecto a lo invertido."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulo sobre los costos de producción.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre costos y decisiones de producción.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de costos, ingresos y resultados de la empresa.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de análisis de costos.",
        "Ministerio de la Producción del Perú (PRODUCE). Material sobre las mipymes y su competitividad (referencia institucional general).",
        "Banco Central de Reserva del Perú (BCRP). Informes sobre el desempeño de las empresas peruanas (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("El costo fijo es el que:", "sube cuando la empresa produce más.",
     "existe solo en las fábricas grandes.",
     "se paga una sola vez al año.",
     "no cambia con la cantidad producida.", "D"),
    ("Un ejemplo de costo variable es:", "el alquiler del almacén.",
     "el sueldo mensual del administrador.",
     "las cajas y empaques de cada pedido.",
     "el permiso anual de funcionamiento.", "C"),
    ("El ingreso total se calcula:", "multiplicando el precio por la cantidad vendida.",
     "sumando todos los precios del mes.",
     "restando los costos a las unidades.",
     "dividiendo el costo total entre el precio.", "A"),
    ("El costo total es:", "la suma del costo fijo y el costo variable.",
     "la diferencia entre ingreso y costo.",
     "el precio multiplicado por las unidades.",
     "el costo fijo dividido entre las unidades.", "A"),
    ("El beneficio se obtiene:", "sumando el ingreso total y el costo total.",
     "multiplicando el margen por el precio.",
     "restando el costo total al ingreso total.",
     "dividiendo el ingreso entre los costos.", "C"),
    ("El punto de equilibrio en unidades se calcula:", "dividiendo el ingreso total entre el precio.",
     "dividiendo los costos fijos entre el margen de contribución.",
     "multiplicando el costo fijo por la cantidad.",
     "restando el costo variable del costo fijo.", "B"),
    ("El margen de contribución es:", "el costo fijo menos el costo variable.",
     "el ingreso total menos el costo medio.",
     "el precio menos el costo variable unitario.",
     "la ganancia de todo el mes.", "D"),
    ("Un puesto con costo fijo de S/300, precio de S/1.60 y costo variable de S/0.80 por vaso alcanza su punto de equilibrio vendiendo:", "200 vasos.",
     "300 vasos.",
     "375 vasos.",
     "500 vasos.", "C"),
    ("El costo medio se obtiene:", "dividiendo el costo total entre la cantidad producida.",
     "multiplicando el costo fijo por las unidades.",
     "sumando el costo fijo y el precio.",
     "restando el costo variable del ingreso.", "A"),
    ("Cuando la producción crece, el costo medio tiende a:", "subir, porque se paga más personal.",
     "bajar, porque el costo fijo se reparte entre más unidades.",
     "mantenerse exactamente igual para siempre.",
     "duplicarse en cada unidad.", "B"),
    ("Una empresa registra pérdida cuando:", "el ingreso total es menor que el costo total.",
     "vende más de su punto de equilibrio.",
     "el margen de contribución es positivo.",
     "el costo fijo se paga puntualmente.", "D"),
    ("Estar en el punto de equilibrio significa que la empresa:", "alcanza su máximo beneficio del año.",
     "deja de pagar los costos variables.",
     "no gana ni pierde: cubre exactamente sus costos.",
     "ya no necesita registrar sus ventas.", "C"),
    ("De la lista, el ingreso de una cevichería es:", "el pago del alquiler del local.",
     "la compra del pescado del día.",
     "el sueldo del mozo.",
     "el dinero que entra por cada menú vendido.", "A"),
    ("Si el precio baja y los costos no cambian, el punto de equilibrio:", "baja, porque se vende más barato.",
     "sube, porque cada venta aporta menos margen.",
     "no se altera en ningún caso.",
     "desaparece por completo.", "B"),
]

def filas_b():
    return [
        ("El alquiler del local es un costo variable.", "F"),
        ("El ingreso total se calcula multiplicando el precio por la cantidad vendida.", "V"),
        ("Si el ingreso total es mayor que el costo total, la empresa obtiene beneficio.", "V"),
        ("El costo variable se paga aunque la empresa no produzca ninguna unidad.", "F"),
        ("El costo medio se obtiene dividiendo el costo total entre la cantidad producida.", "V"),
        ("En el punto de equilibrio el beneficio del mes es de 20 soles.", "F"),
        ("Las cajas y empaques que se compran por cada pedido son un costo fijo.", "F"),
        ("Una agroexportadora de mango también compara ingresos y costos para saber si gana.", "V"),
    ]

items_c = [
    "El costo que no cambia con la cantidad producida se llama costo " + LINEA() + ".",
    "El costo que sube o baja según la cantidad producida es el costo " + LINEA() + ".",
    "El ingreso total se calcula multiplicando el precio por la " + LINEA() + " vendida.",
    "El beneficio se obtiene restando los costos al " + LINEA() + " total.",
    "La cantidad que produce un beneficio igual a cero se llama punto de " + LINEA() + ".",
    "El margen de contribución se calcula restando el costo variable unitario al " + LINEA() + ".",
]

pares_d = [
    ("Costo fijo ( )", "A. Dinero que entra: precio por cantidad vendida."),
    ("Costo variable ( )", "B. Costo que no cambia con la producción."),
    ("Ingreso total ( )", "C. Costo total dividido entre la cantidad."),
    ("Beneficio ( )", "D. Costo que sube o baja con la producción."),
    ("Punto de equilibrio ( )", "E. Ingreso total menos costo total."),
    ("Costo medio ( )", "F. Producción donde el ingreso iguala al costo."),
]

bloque_e = (
    "Tabla 1. Ventas mensuales de un puesto de emolientes (datos de estudio)",
    ["Mes", "Vasos vendidos", "Precio (S/)", "Ingreso total (S/)", "Costo total (S/)"],
    [
        ("Enero", "400", "1.60", "640", "620"),
        ("Febrero", "500", "1.60", "800", "700"),
        ("Marzo", "350", "1.60", "560", "580"),
        ("Abril", "375", "1.60", "600", "600"),
    ],
    [
        "¿En qué meses la tabla muestra beneficio y cuál fue el mayor?",
        "¿En qué mes hubo pérdida? Explica tu respuesta con los números de la tabla.",
        "¿En qué mes la empresa alcanzó su punto de equilibrio y cómo se nota en la tabla?",
        "¿Entre qué cantidades de vasos vendidos se separa la pérdida del beneficio según la tabla?",
    ])

items_f = [
    "(Calcular) Una bodega tiene costo fijo de S/900, precio unitario de S/10 y costo variable de S/6. Con 280 unidades vendidas, calcula el ingreso total, el costo total y el beneficio; luego halla su punto de equilibrio.",
    "(Clasificar) Clasifica como fijo o variable: (a) alquiler del local; (b) materia prima; (c) sueldo mensual del administrador; (d) comisión por cada venta; (e) seguro anual; (f) energía de las máquinas según la producción.",
    "(Caso) Rosa vende refrescos: paga carrito y pago municipal por S/200 al mes; cada vaso le cuesta S/1.20 y lo vende a S/2.00. Identifica sus costos fijos y variables, calcula su margen de contribución, su punto de equilibrio y su beneficio si vende 300 vasos.",
    "(Razonar) ¿Por qué una empresa no puede fijar su precio por debajo del costo variable unitario por mucho tiempo?",
    "(Diferenciar) Diferencia costo fijo y costo variable con dos ejemplos de una cevichería piurana y explica qué pasa con cada uno si el negocio cierra un día.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre por qué el registro ordenado de ingresos y costos permite tomar mejores decisiones empresariales.",
]

just_b = {
    1: ("F", "El alquiler no cambia con la producción. Corrección: el alquiler del local es un costo fijo."),
    2: ("V", "Ingreso total = precio × cantidad vendida (IT = P × Q)."),
    3: ("V", "Beneficio = ingreso total − costo total; si el ingreso es mayor, el resultado es positivo."),
    4: ("F", "Solo el costo fijo se paga sin producción. Corrección: el costo variable existe únicamente cuando hay producción."),
    5: ("V", "Costo medio = costo total ÷ cantidad producida."),
    6: ("F", "El beneficio en el punto de equilibrio es cero. Corrección: el ingreso iguala al costo total y no se gana ni se pierde."),
    7: ("F", "Dependen de cada pedido. Corrección: los empaques por pedido son un costo variable."),
    8: ("V", "Toda empresa, pequeña o grande, compara ingreso total y costo total para conocer su resultado."),
}

just_c = [
    ("fijo", "Costo fijo: alquiler, permiso, sueldos administrativos."),
    ("variable", "Costo variable: insumos, materia prima, empaques."),
    ("cantidad", "IT = P × Q: precio por cantidad vendida."),
    ("ingreso", "Beneficio = ingreso total − costo total."),
    ("equilibrio", "Punto de equilibrio: beneficio igual a cero."),
    ("precio", "Margen de contribución = precio − costo variable unitario."),
]

d_resp = ("1-B; 2-D; 3-A; 4-E; 5-F; 6-C",
          "Clave completa: costo fijo (B), costo variable (D), ingreso total (A), beneficio (E), punto de equilibrio (F), costo medio (C). Cada letra se usa una sola vez.")

just_e = {
    1: ("Beneficio en enero (+S/20) y febrero (+S/100); el mayor fue febrero.",
        "Enero: S/640 − S/620 = +S/20; febrero: S/800 − S/700 = +S/100. El beneficio mayor es el de febrero."),
    2: ("Marzo: el ingreso S/560 no alcanza al costo S/580; pérdida de S/20.",
        "En marzo IT &lt; CT (560 &lt; 580): la diferencia negativa es la pérdida del mes."),
    3: ("Abril: ingreso S/600 iguala al costo S/600; beneficio cero.",
        "La fila de abril muestra IT = CT = S/600, la condición exacta del punto de equilibrio (375 vasos)."),
    4: ("Entre 350 y 400 vasos; el punto exacto calculado es 375.",
        "Con 350 vasos hay pérdida y con 400 beneficio; la fórmula CF ÷ margen (300 ÷ 0.80) ubica el cruce en 375 vasos, valor que aparece en la tabla."),
}

just_f = {
    1: ("IT = S/2 800; CT = S/2 580; beneficio = S/220; punto de equilibrio = 225 unidades.",
        "IT = 10 × 280 = 2 800; CT = 900 + 6 × 280 = 2 580; B = 220. PE = 900 ÷ (10 − 6) = 900 ÷ 4 = 225 unidades."),
    2: ("Respuesta esperada",
        "(a) fijo; (b) variable; (c) fijo; (d) variable; (e) fijo; (f) variable. El criterio: ¿el monto cambia con la cantidad producida o vendida?"),
    3: ("Costos fijos S/200; costo variable S/1.20 por vaso; margen S/0.80; punto de equilibrio 250 vasos; beneficio con 300 vasos: S/40.",
        "Margen = 2.00 − 1.20 = 0.80; PE = 200 ÷ 0.80 = 250 vasos. Con 300 vasos: IT = 600; CT = 200 + 360 = 560; B = 640 − 600 = 40."),
    4: ("Respuesta esperada",
        "Si el precio es menor que el costo variable unitario, cada venta deja margen negativo: la empresa pierde dinero en cada unidad vendida, su punto de equilibrio no existe alcanzable y cuanto más vende, más pierde. Solo podría sostenerse con subsidios o con la esperanza de un cambio de precios, lo que no es sostenible."),
    5: ("Respuesta esperada",
        "Fijos de la cevichería: alquiler del local y sueldo del administrador: se pagan aunque cierre un día. Variables: pescado, limón, menú y gas de cada servicio: si cierra, no se compran. La distinción explica por qué un día cerrado afecta al ingreso pero no elimina los costos fijos."),
    6: ("Respuesta esperada",
        "Sin registro ordenado no se puede calcular el ingreso total real, ni el costo total, ni el beneficio; las decisiones sobre precios, metas de venta o nuevos gastos se toman a ciegas. Con boletas y anotaciones, el empresario conoce su margen, su punto de equilibrio y puede planificar. Se admite cualquier conclusión equivalente."),
}

rows_sol = None  # se construye en cuestionario_body()

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (clasificación de costos fijos y variables, cálculo del ingreso total, del costo total y del costo medio, cálculo del beneficio y del punto de equilibrio con el margen de contribución, y análisis de casos peruanos y piuranos) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los ejemplos numéricos (emolientes, cerámica de Chulucanas, bodega, pollería, agroexportación de mango) son datos de estudio para la clase, no estadísticas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir el costo fijo con el variable, calcular el ingreso sumando precios en lugar de multiplicar precio por cantidad, obtener el costo medio dividiendo solo el costo fijo, creer que el punto de equilibrio es el beneficio máximo y olvidar que bajar el precio hace subir el punto de equilibrio.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
