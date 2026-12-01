#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 06 de 2.º de secundaria — Demanda: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "06"
NOMBRE = "Demanda"
CARPETA = "06_DEMANDA"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La curva de demanda del limón (datos de estudio).</strong> Cada punto de la curva indica cuántos kilos por semana comprarían los consumidores a cada precio: a S/3.00, 2 kilos; a S/1.00, 10 kilos. La curva baja de izquierda a derecha porque el precio y la cantidad demandada se relacionan en forma inversa: es la ley de la demanda. Esquema didáctico con cifras de estudio, no estadística oficial.</figcaption>
      <svg width="700" height="370" viewBox="0 0 700 370" role="img" aria-label="Curva de demanda del limón">
        <defs>
          <marker id="m06a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="300" x2="640" y2="300" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06a)"/>
        <line x1="70" y1="300" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06a)"/>
        <text x="645" y="318" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">kilos demandados por semana →</text>
        <text x="52" y="52" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">S/ ↑</text>
        <line x1="160" y1="60" x2="520" y2="220" stroke="#7a1e1e" stroke-width="2.2"/>
        <circle cx="160" cy="60" r="5" fill="#7a1e1e"/>
        <circle cx="250" cy="100" r="5" fill="#7a1e1e"/>
        <circle cx="340" cy="140" r="5" fill="#7a1e1e"/>
        <circle cx="430" cy="180" r="5" fill="#7a1e1e"/>
        <circle cx="520" cy="220" r="5" fill="#7a1e1e"/>
        <text x="174" y="56" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">A: S/3.00 → 2 kg</text>
        <text x="264" y="96" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">B: S/2.50 → 4 kg</text>
        <text x="354" y="136" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">C: S/2.00 → 6 kg</text>
        <text x="444" y="176" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">D: S/1.50 → 8 kg</text>
        <text x="534" y="216" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">E: S/1.00 → 10 kg</text>
        <text x="160" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2</text>
        <text x="250" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">4</text>
        <text x="340" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">6</text>
        <text x="430" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">8</text>
        <text x="520" y="318" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">10</text>
        <text x="60" y="64" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">3.00</text>
        <text x="60" y="104" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2.50</text>
        <text x="60" y="144" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">2.00</text>
        <text x="60" y="184" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">1.50</text>
        <text x="60" y="224" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">1.00</text>
        <text x="380" y="286" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">Relación inversa: cuando el precio baja, la cantidad demandada sube</text>
        <text x="380" y="348" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Movimiento a lo largo de la curva y desplazamiento de la curva.</strong> Cuando cambia el precio del propio bien, nos movemos a lo largo de la misma curva (izquierda): cambia la cantidad demandada. Cuando cambia un determinante —el ingreso, los bienes relacionados, los gustos, las expectativas o el número de consumidores— la curva entera se desplaza (derecha): aumenta o disminuye la demanda. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="350" viewBox="0 0 700 350" role="img" aria-label="Movimiento y desplazamiento de la demanda">
        <defs>
          <marker id="m06b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="36" width="300" height="252" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="190" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">MOVIMIENTO A LO LARGO</text>
        <text x="190" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">cambia el precio del propio bien</text>
        <line x1="90" y1="100" x2="300" y2="240" stroke="#1f3a5f" stroke-width="2"/>
        <circle cx="130" cy="127" r="5" fill="#1f3a5f"/>
        <circle cx="260" cy="214" r="5" fill="#1f3a5f"/>
        <text x="145" y="120" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">A: precio alto, compro poco</text>
        <text x="275" y="230" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">B: precio bajo, compro más</text>
        <line x1="150" y1="160" x2="200" y2="190" stroke="#20242c" stroke-width="1.4" marker-end="url(#m06b)"/>
        <text x="190" y="266" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">Cambia la CANTIDAD demandada</text>
        <rect x="360" y="36" width="300" height="252" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="510" y="60" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">DESPLAZAMIENTO</text>
        <text x="510" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">cambia un determinante</text>
        <line x1="430" y1="150" x2="610" y2="250" stroke="#5b3d86" stroke-width="2"/>
        <text x="618" y="252" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#5b3d86">D</text>
        <line x1="480" y1="110" x2="645" y2="205" stroke="#3c6e3c" stroke-width="2"/>
        <text x="645" y="222" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#3c6e3c">D1: demanda aumenta</text>
        <line x1="395" y1="190" x2="570" y2="282" stroke="#7a1e1e" stroke-width="2"/>
        <text x="575" y="288" text-anchor="end" font-family="Segoe UI, Arial" font-size="10" fill="#7a1e1e">D2: demanda disminuye</text>
        <text x="510" y="316" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">Cambia la DEMANDA: la curva entera</text>
        <text x="350" y="340" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: el precio mueve sobre la curva; los determinantes mueven la curva.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema anterior estudió el mercado y sus elementos; entre ellos, el precio es el que más se mueve: el limón sube en una semana y baja en la siguiente. ¿Por qué? La primera mitad de la respuesta está en el lado de los compradores: la <strong>demanda</strong>. Este tema explica qué es, por qué sube cuando el precio baja y qué otros factores —además del precio— la mueven.",
        "La demanda está en la vida diaria de Piura: los helados de Máncora se agotan en el verano; los gorros de la sierra se venden más en las fiestas patronales; el limón se compra más cuando su precio baja; y la agroexportadora planea sus cajas pensando en la demanda internacional de mango. Comprender la ley de la demanda convierte esas observaciones en conocimiento económico útil para decidir, comprar y vender.",
    ]
    proposito = [
        "Explicar qué es la demanda y diferenciar la cantidad demandada de la demanda.",
        "Enunciar la ley de la demanda y leer una escala y una curva de demanda.",
        "Identificar los determinantes de la demanda: el ingreso, los precios de bienes relacionados, los gustos y preferencias, las expectativas y el número de consumidores.",
        "Distinguir el movimiento a lo largo de la curva del desplazamiento de la curva, con ejemplos del Perú y de Piura.",
    ]
    desarrollo = [
        ("3.1 Qué es la demanda", [
            "La <strong>demanda</strong> es la cantidad de un bien o servicio que los consumidores están dispuestos y en capacidad de comprar a los distintos precios, en un periodo determinado. La definición exige dos condiciones a la vez: <strong>deseo</strong> (querer el bien) y <strong>capacidad de pago</strong> (tener con qué comprarlo). Un estudiante que desea un teléfono pero no puede pagarlo admira el producto; no lo demanda en sentido económico.",
            "Conviene distinguir dos ideas desde el inicio. La <strong>cantidad demandada</strong> es la cantidad que se compraría a un precio determinado: un solo punto de la relación. La <strong>demanda</strong> es la relación completa entre precios y cantidades: toda la lista, toda la curva. Esta distinción, que parece menor, es la que permite entender el final del tema: por qué el precio mueve a los compradores a lo largo de la curva y por qué otros factores mueven la curva entera.",
        ]),
        ("3.2 La ley de la demanda", [
            "La <strong>ley de la demanda</strong> enuncia: manteniendo constante todo lo demás (en latín: <strong>ceteris paribus</strong>), cuando el precio de un bien sube, la cantidad demandada baja; y cuando el precio baja, la cantidad demandada sube. Precio y cantidad se mueven en direcciones opuestas: la relación es <strong>inversa</strong>.",
            "Dos razones explican esa ley. El <strong>efecto sustitución</strong>: si el precio del café sube, parte de los consumidores pasa al té, que cumple la misma función; con precio mayor, se busca un reemplazo. El <strong>efecto ingreso</strong>: con el mismo bolsillo, un precio mayor deja menos capacidad de compra, y el consumidor restringe sus cantidades. La tabla de precios y cantidades se llama <strong>escala de demanda</strong>, y su dibujo es la <strong>curva de demanda</strong>: una línea con pendiente negativa, que baja de izquierda a derecha.",
        ]),
        ("3.3 Los determinantes de la demanda", [
            "Además del precio del propio bien, varios factores mueven la demanda completa. El <strong>ingreso</strong>: si la familia gana más, compra más de los llamados <strong>bienes normales</strong> (fruta fresca, ropa de temporada); en cambio, compra menos de los <strong>bienes inferiores</strong>, que se sustituyen por mejores al aumentar el ingreso. Los <strong>precios de bienes relacionados</strong>: los <strong>sustitutos</strong> se usan en lugar de otro (café y té), y si sube el precio de uno, la demanda del otro aumenta; los <strong>complementarios</strong> se consumen juntos (gas doméstico y cocina a gas; celular y plan de datos), y si sube el precio de uno, la demanda del otro baja.",
            "Los <strong>gustos y preferencias</strong> —la moda, la publicidad, las costumbres— también mueven la demanda: cuando un producto se pone de moda, se compra más a cualquier precio. Las <strong>expectativas</strong>: si se espera que el precio del gas suba la próxima semana, muchas familias compran hoy. Y el <strong>número de consumidores</strong>: cuando los turistas llegan a Máncora en vacaciones, la demanda de helados de la playa aumenta porque hay más gente deseando y pudiendo comprar.",
        ]),
        ("3.4 Movimiento a lo largo de la curva y desplazamiento", [
            "Con la distinción del apartado 3.1, la regla queda clara. Si cambia el <strong>precio del propio bien</strong>, nos <strong>movemos a lo largo de la misma curva</strong>: cambia la cantidad demandada. Si cambia <strong>cualquier determinante</strong> —ingreso, bienes relacionados, gustos, expectativas o número de consumidores—, la <strong>curva entera se desplaza</strong>: a la derecha cuando aumenta la demanda, a la izquierda cuando disminuye.",
            "El error más frecuente del tema es confundir ambos cambios. «El jugo subió de precio y se compraron menos vasos» es un movimiento a lo largo de la curva. «Llegó el verano y se compran más vasos a cualquier precio» es un desplazamiento. En los gráficos, el movimiento se dibuja cambiando de punto sobre la misma línea; el desplazamiento, dibujando una nueva línea paralela a la original.",
        ]),
        ("3.5 La demanda en el Perú y en Piura", [
            "La demanda peruana muestra sus determinantes con claridad: el consumo de arroz y de pollo responde a precios y a ingresos de los hogares; las campañas comerciales mueven preferencias en fechas festivas; y el BCRP sigue de cerca el consumo privado porque la demanda de las familias impulsa la actividad económica. En los mercados internacionales, la demanda de los compradores de otros continentes decide la fortuna de la agroexportación peruana.",
            "En Piura, la estación es un determinante visible: los helados y los jugos suben con el calor de la costa; los gorros y el abrigo suben en la sierra piurana durante la temporada fría y las fiestas patronales. El limón, base del ceviche, es el ejemplo escolar perfecto: cuando su precio baja, la cantidad demandada sube; cuando la región recibe más visitantes, la demanda completa aumenta. Observar estos casos en la propia zona es la mejor manera de fijar los conceptos.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Cantidad demandada y demanda",
        ["Aspecto", "Cantidad demandada", "Demanda"],
        [22, 38, 40],
        [
            ("Qué es", "La cantidad que se compraría a un precio determinado.", "La relación completa entre precios y cantidades."),
            ("Qué la cambia", "El precio del propio bien.", "Los determinantes: ingreso, bienes relacionados, gustos, expectativas, número de consumidores."),
            ("En el gráfico", "Un punto sobre la curva.", "Toda la curva (que puede desplazarse)."),
            ("Cómo se representa", "Movimiento a lo largo de la curva.", "Desplazamiento de toda la curva."),
            ("Ejemplo", "El limón pasa de S/2.00 a S/3.00 y compro 4 kg en vez de 6.", "Sube el ingreso y compro más limón a cualquier precio."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Los determinantes de la demanda",
            ["Determinante", "Cómo afecta", "Ejemplo"],
            [24, 40, 36],
            [
                ("Ingreso", "Con mayor ingreso sube la demanda de bienes normales y baja la de bienes inferiores.", "Con más ingresos, la familia compra más fruta fresca."),
                ("Precio de sustitutos", "Si sube el precio del sustituto, la demanda del bien aumenta.", "Sube el café; la demanda del té aumenta."),
                ("Precio de complementarios", "Si sube el precio del complementario, la demanda del bien disminuye.", "Sube el celular; la demanda del plan de datos baja."),
                ("Gustos y preferencias", "La moda y la publicidad aumentan o reducen la demanda.", "La moda de los gorros en las fiestas patronales."),
                ("Expectativas", "Si se espera un precio mayor, se compra más hoy.", "Se anuncia que el gas subirá; se compra el balón hoy."),
                ("Número de consumidores", "Más consumidores desplazan la demanda a la derecha.", "Turistas en Máncora: más demanda de helados."),
            ]),
        (
            "Cuadro comparativo 3. Bienes sustitutos y complementarios",
            ["Tipo", "Definición", "Ejemplo peruano"],
            [24, 40, 36],
            [
                ("Bien sustituto", "Se usa en lugar de otro cuando su precio sube o no está disponible.", "Café y té; margarina y mantequilla."),
                ("Bien complementario", "Se consume junto con otro; uno sin el otro pierde utilidad.", "Gas doméstico y cocina a gas; celular y plan de datos."),
                ("Efecto de un precio al alza", "Sube el precio del sustituto: aumenta la demanda del otro.", "Sube el precio del café: se demanda más té."),
                ("Efecto de un precio al alza", "Sube el precio del complementario: disminuye la demanda del otro.", "Sube el precio del celular: se demandan menos planes de datos."),
            ]),
        (
            "Cuadro comparativo 4. Escala de demanda del limón (datos de estudio)",
            ["Precio (S/ por kg)", "Cantidad demandada por semana (kg)"],
            [50, 50],
            [
                ("3.00", "2"),
                ("2.50", "4"),
                ("2.00", "6"),
                ("1.50", "8"),
                ("1.00", "10"),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: la escala del limón resume la ley de la demanda en cinco números: cada sol menos en el precio trae más compradores a la lista. La curva no dice «el limón es bueno», ni «los consumidores son caprichosos»: dice que, con el mismo ingreso y los mismos gustos, a precio bajo se compra más. Esa regularidad —comprobada en mercados de todos los países— es la que permite a las familias planificar y a los negocios fijar precios.",
    ]
    peru = [
        "En el Perú, la demanda de los hogares impulsa la actividad económica: el consumo privado es el mayor componente del gasto, y por eso el BCRP lo monitorea en sus informes. Los mercados de abastos responden cada semana a precios e ingresos; las campañas comerciales (Día de la Madre, Fiestas Patrias, Navidad) desplazan la demanda de regalos y productos tradicionales; y la agroexportación vive pendiente de la demanda internacional, que sube cuando el mango o el arándano peruano ganan preferencia en el exterior. INDECOPI vigila además que la publicidad no engañe al consumidor, porque las preferencias también pueden manipularse.",
    ]
    piura = [
        "Piura ofrece ejemplos de todos los determinantes. El <strong>limón</strong> del mercado central muestra la ley básica; los <strong>helados de Máncora</strong> muestran la estación y el número de turistas; los <strong>gorros y abrigos de la sierra piurana</strong> muestran el clima y las fiestas patronales como determinantes de preferencias; y el anuncio de un alza del <strong>gas doméstico</strong> hace que las familias llenen su balón hoy: expectativas. El estudiante puede preguntar a un vendedor conocido qué días vende más y por qué: descubrirá un determinante de la demanda en cada respuesta, y comprenderá que la curva de demanda no es un dibujo abstracto, sino el resumen de millones de decisiones de compra reales.",
    ]
    ejercicios = [
        ejercicio_res(1, "Leer la escala de demanda del limón",
                      "Con la escala del cuadro comparativo 4, responde: ¿cuántos kilos por semana se demandan a S/2.50? ¿Y a S/1.00? ¿Qué muestra la comparación?",
                      ["A S/2.50 la escala registra 4 kilos por semana.",
                       "A S/1.00 la escala registra 10 kilos por semana.",
                       "Al bajar el precio de S/2.50 a S/1.00, la cantidad demandada sube de 4 a 10 kilos."],
                      "4 kg y 10 kg respectivamente: la relación inversa de la ley de la demanda, con todo lo demás constante."),
        ejercicio_res(2, "Movimiento o desplazamiento",
                      "Clasifica cada hecho como movimiento a lo largo de la curva o desplazamiento: (a) el precio del helado sube y se compran menos vasos; (b) sube el ingreso de la familia y se compra más fruta a cualquier precio; (c) una moda aumenta el gusto por los gorros; (d) se espera que el gas suba y se compran más balones hoy.",
                      ["(a) Movimiento a lo largo de la curva: cambió el precio del propio bien.",
                       "(b) Desplazamiento a la derecha: cambió el ingreso, un determinante.",
                       "(c) Desplazamiento a la derecha: cambiaron los gustos y preferencias.",
                       "(d) Desplazamiento a la derecha: cambiaron las expectativas."],
                      "(a) movimiento; (b), (c) y (d) desplazamientos. La regla: el precio mueve sobre la curva; los determinantes mueven la curva."),
        ejercicio_res(3, "Sustitutos y complementarios en acción",
                      "Si sube el precio del café, ¿qué pasa con la cantidad demandada de café y con la demanda del té? Y si sube el precio del celular, ¿qué pasa con la demanda de los planes de datos?",
                      ["Café: por la ley de la demanda, su cantidad demandada disminuye (movimiento sobre su curva).",
                       "Té: como es sustituto del café, su demanda aumenta (desplazamiento a la derecha).",
                       "Planes de datos: son complementarios del celular, así que su demanda disminuye (desplazamiento a la izquierda)."],
                      "Menos café comprado, más demanda de té y menos demanda de planes de datos: sustitutos y complementarios mueven curvas distintas."),
        ejercicio_res(4, "Leer la tabla de helados de Máncora",
                      "El quiosco de la playa registró: verano, S/3.00, 300 vasos; invierno, S/3.00, 120 vasos; verano, S/4.00, 180 vasos; invierno, S/4.00, 60 vasos. ¿Qué muestra cada comparación?",
                      ["Con el mismo precio de S/3.00, el verano vende 300 y el invierno 120: la estación y el número de visitantes desplazan la demanda.",
                       "Dentro del verano, pasar de S/3.00 a S/4.00 reduce las ventas de 300 a 180: ley de la demanda (movimiento).",
                       "El invierno repite el patrón: de 120 a 60 vasos al subir el precio."],
                      "Las comparaciones entre temporadas son desplazamientos de la curva; las comparaciones entre precios dentro de una temporada son movimientos a lo largo de la curva."),
    ]
    sintesis = [
        "La demanda exige deseo y capacidad de pago; la cantidad demandada es un punto a un precio dado, y la demanda es toda la relación.",
        "La ley de la demanda es inversa: a precio mayor, cantidad demandada menor, con todo lo demás constante (ceteris paribus).",
        "La curva de demanda baja de izquierda a derecha y se lee junto a su escala de demanda.",
        "Los determinantes de la demanda son el ingreso, los precios de sustitutos y complementarios, los gustos, las expectativas y el número de consumidores.",
        "El precio del bien mueve a lo largo de la curva; los determinantes desplazan la curva entera: Piura lo muestra con el limón, los helados y los gorros.",
    ]
    glosario = [
        ("Demanda", "Cantidad de un bien que los consumidores están dispuestos y en capacidad de comprar a los distintos precios."),
        ("Cantidad demandada", "Cantidad que se compraría a un precio determinado: un punto de la curva."),
        ("Ley de la demanda", "Relación inversa entre el precio y la cantidad demandada, con todo lo demás constante."),
        ("Curva de demanda", "Dibujo de la escala de demanda; tiene pendiente negativa."),
        ("Escala de demanda", "Tabla que lista precios y cantidades demandadas."),
        ("Ceteris paribus", "Expresión latina: «todo lo demás se mantiene constante»."),
        ("Determinantes de la demanda", "Factores distintos del precio que mueven la demanda completa."),
        ("Ingreso", "Dinero disponible del consumidor para comprar."),
        ("Bien normal", "Bien cuya demanda sube cuando sube el ingreso."),
        ("Bien inferior", "Bien cuya demanda baja cuando sube el ingreso."),
        ("Bien sustituto", "Bien que se usa en lugar de otro: café y té."),
        ("Bien complementario", "Bien que se consume junto con otro: gas y cocina a gas."),
        ("Gustos y preferencias", "Determinante de la demanda ligado a la moda, la publicidad y las costumbres."),
        ("Expectativas", "Anticipación del precio o ingreso futuro que cambia la compra de hoy."),
        ("Número de consumidores", "Cantidad de compradores del mercado; más consumidores, más demanda."),
        ("Demanda individual", "Demanda de un solo consumidor."),
        ("Demanda de mercado", "Suma de las demandas individuales de todos los consumidores."),
        ("Movimiento a lo largo de la curva", "Cambio de la cantidad demandada por un cambio del precio del bien."),
        ("Desplazamiento de la curva", "Cambio de la demanda completa por un cambio de un determinante."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulo sobre la oferta y la demanda: las fuerzas del mercado.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre demanda, curvas y determinantes.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulo de la demanda y sus factores.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de demanda y consumo.",
        "INDECOPI. Material educativo sobre publicidad y protección al consumidor (referencia institucional general).",
        "Banco Central de Reserva del Perú (BCRP). Informes sobre el consumo privado de los hogares peruanos (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("La demanda es:", "el dinero que la empresa gasta en insumos.",
     "la cantidad de bienes disponibles en el mercado.",
     "la cantidad que los consumidores están dispuestos y en capacidad de comprar a los distintos precios.",
     "el precio que fija el vendedor cada día.", "C"),
    ("Según la ley de la demanda, si el precio de un bien sube y lo demás se mantiene, la cantidad demandada:", "aumenta.",
     "disminuye.",
     "no cambia nunca.",
     "se duplica siempre.", "B"),
    ("La curva de demanda se dibuja con pendiente:", "positiva: sube de izquierda a derecha.",
     "horizontal: siempre igual.",
     "variable según la moda.",
     "negativa: baja de izquierda a derecha.", "D"),
    ("«Cantidad demandada» se refiere a:", "la cantidad que se compraría a un precio determinado.",
     "el dinero total del bolsillo.",
     "la producción total de la empresa.",
     "la suma de todos los precios.", "A"),
    ("Un bien sustituto del café es:", "la cocina a gas.",
     "el plan de datos del celular.",
     "el té.",
     "la taza de cerámica.", "C"),
    ("Un bien complementario del gas doméstico es:", "la cocina a gas.",
     "el balón de fútbol.",
     "la margarina.",
     "el abrigo de la sierra.", "A"),
    ("Si al subir el ingreso la familia compra más fruta a cualquier precio, la fruta es:", "un bien inferior.",
     "un bien normal.",
     "un bien de lujo prohibido.",
     "un bien no demandado.", "B"),
    ("La moda y la publicidad influyen sobre:", "el costo fijo de la empresa.",
     "la emisión de la moneda.",
     "las tarifas reguladas.",
     "los gustos y preferencias de los consumidores.", "D"),
    ("Si la familia espera que el precio del arroz suba la próxima semana:", "deja de comer arroz para siempre.",
     "fija el precio oficial del arroz.",
     "puede comprar más hoy: actúan las expectativas.",
     "es indiferente al precio.", "C"),
    ("La llegada de turistas a Máncora en vacaciones:", "reduce la demanda de helados.",
     "aumenta la demanda de helados: hay más consumidores.",
     "no afecta la demanda de nada.",
     "fija los precios de la playa.", "B"),
    ("Que el precio del helado pase de S/3.00 a S/4.00 y se compren menos vasos es:", "un movimiento a lo largo de la curva.",
     "un desplazamiento de toda la curva.",
     "un cambio de determinante.",
     "una nueva demanda de mercado.", "A"),
    ("Que suba el ingreso y se compre más jugo a cualquier precio es:", "un movimiento sobre la curva.",
     "un cambio de cantidad demandada.",
     "una modificación del precio del jugo.",
     "un desplazamiento de toda la curva hacia la derecha.", "D"),
    ("La suma de las demandas de todos los consumidores se llama:", "demanda individual.",
     "escala de demanda.",
     "demanda de mercado.",
     "oferta agregada.", "C"),
    ("Las dos condiciones de la demanda real son:", "crédito y descuento.",
     "deseo del bien y capacidad de pago.",
     "publicidad y moda.",
     "precio bajo y garantía.", "B"),
]

def filas_b():
    return [
        ("La demanda exige desear el bien y, además, poder pagarlo.", "V"),
        ("Según la ley de la demanda, si el precio sube la cantidad demandada aumenta.", "F"),
        ("La curva de demanda tiene pendiente negativa.", "V"),
        ("La mantequilla y la margarina son bienes complementarios.", "F"),
        ("Si sube el precio del celular, la demanda de planes de datos puede disminuir.", "V"),
        ("Los gustos y preferencias son un determinante de la demanda.", "V"),
        ("Un cambio del precio del bien desplaza toda la curva de demanda.", "F"),
        ("La demanda de mercado es la suma de las demandas individuales.", "V"),
    ]

items_c = [
    "La relación inversa entre el precio y la cantidad demandada se llama ley de la " + LINEA() + ".",
    "La cantidad que se compraría a un precio determinado es la cantidad " + LINEA() + ".",
    "El bien que se usa en lugar de otro cuando su precio sube es un bien " + LINEA() + ".",
    "El bien que se consume junto con otro es un bien " + LINEA() + ".",
    "La expresión que indica «todo lo demás se mantiene constante» es " + LINEA() + " paribus.",
    "La suma de las demandas individuales se llama demanda de " + LINEA() + ".",
]

pares_d = [
    ("Ley de la demanda ( )", "A. Relación inversa entre precio y cantidad demandada."),
    ("Bien sustituto ( )", "B. Se consume junto con otro bien."),
    ("Bien complementario ( )", "C. Anticipación del precio futuro."),
    ("Bien normal ( )", "D. Se usa en lugar de otro bien."),
    ("Expectativas ( )", "E. Suma de las demandas individuales."),
    ("Demanda de mercado ( )", "F. Su demanda sube cuando sube el ingreso."),
]

bloque_e = (
    "Tabla 1. Ventas semanales de un quiosco de helados en Máncora (datos de estudio)",
    ["Temporada", "Precio (S/ por vaso)", "Vasos vendidos por semana"],
    [
        ("Verano", "3.00", "300"),
        ("Invierno", "3.00", "120"),
        ("Verano", "4.00", "180"),
        ("Invierno", "4.00", "60"),
    ],
    [
        "Con el mismo precio de S/3.00, ¿qué temporada vende más y qué determinante explica la diferencia?",
        "En verano, el paso de S/3.00 a S/4.00 reduce las ventas de 300 a 180 vasos. ¿Qué muestra ese cambio?",
        "¿Qué comparación de la tabla representa un desplazamiento de la curva y por qué?",
        "Si se espera la llegada de más turistas la próxima semana, ¿qué se espera de la demanda?",
    ])

items_f = [
    "(Leer) Con la escala del limón de la separata (S/3.00→2 kg; S/2.50→4; S/2.00→6; S/1.50→8; S/1.00→10), ¿cuántos kilos se demandan a S/2.50 y a S/1.50? ¿Qué ley se confirma?",
    "(Clasificar) Clasifica cada hecho como movimiento a lo largo de la curva o desplazamiento: (a) el precio del jugo sube y se compran menos vasos; (b) sube el ingreso y se compra más fruta a cualquier precio; (c) una moda aumenta el gusto por los gorros; (d) se espera que el gas suba y se compran más balones hoy.",
    "(Caso) El vendedor de emolientes de la esquina baja su precio de S/1.60 a S/1.20 en invierno. ¿Qué muestra la ley de la demanda?, ¿cambia la cantidad demandada o la demanda?, ¿qué determinante podría además aumentar sus ventas?",
    "(Razonar) ¿Por qué el efecto del ingreso ayuda a explicar la ley de la demanda?",
    "(Diferenciar) Diferencia bien sustituto y bien complementario con ejemplos peruanos y explica qué le pasa a la demanda de cada uno cuando sube el precio del bien relacionado.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre por qué entender la demanda ayuda a las familias y a los negocios a decidir mejor.",
]

just_b = {
    1: ("V", "Las dos condiciones de la demanda: deseo y capacidad de pago."),
    2: ("F", "La relación es inversa. Corrección: si el precio sube, la cantidad demandada disminuye."),
    3: ("V", "La curva de demanda baja de izquierda a derecha: relación inversa."),
    4: ("F", "Cumplen la misma función. Corrección: mantequilla y margarina son bienes sustitutos."),
    5: ("V", "Son complementarios: si el precio del celular sube, se demandan menos planes."),
    6: ("V", "La moda, la publicidad y las costumbres mueven la demanda completa."),
    7: ("F", "El precio mueve a lo largo de la curva. Corrección: solo los determinantes desplazan la curva."),
    8: ("V", "Demanda de mercado = suma de las demandas individuales."),
}

just_c = [
    ("demanda", "Ley de la demanda: relación inversa."),
    ("demandada", "Cantidad demandada: un punto a un precio dado."),
    ("sustituto", "Bien sustituto: se usa en lugar de otro."),
    ("complementario", "Bien complementario: se consume junto con otro."),
    ("ceteris", "Ceteris paribus: todo lo demás constante."),
    ("mercado", "Demanda de mercado: suma de las demandas individuales."),
]

d_resp = ("1-A; 2-D; 3-B; 4-F; 5-C; 6-E",
          "Clave completa: ley de la demanda (A), bien sustituto (D), bien complementario (B), bien normal (F), expectativas (C), demanda de mercado (E). Cada letra se usa una sola vez.")

just_e = {
    1: ("El verano: 300 vasos; la estación y el número de visitantes (gustos y número de consumidores) explican la diferencia.",
        "Con el mismo precio, la demanda del verano es mayor: un determinante desplazó su curva a la derecha."),
    2: ("La ley de la demanda: a precio mayor, cantidad demandada menor; es un movimiento a lo largo de la curva del verano.",
        "El precio del propio bien cambió, así que se mueve el punto sobre la misma curva: de 300 a 180 vasos."),
    3: ("Comparar verano e invierno con el mismo precio: la demanda completa cambió.",
        "Al mantener el precio y cambiar la estación, la curva entera se desplaza: 300 frente a 120 vasos a S/3.00."),
    4: ("Se espera que la demanda aumente: más consumidores desplazan la curva a la derecha.",
        "El número de consumidores es un determinante; con más turistas, a cualquier precio se venderían más vasos."),
}

just_f = {
    1: ("A S/2.50 se demandan 4 kg y a S/1.50, 8 kg; se confirma la ley de la demanda (relación inversa).",
        "Al bajar el precio el doble, la cantidad demandada de la escala sube; con todo lo demás constante."),
    2: ("Respuesta esperada",
        "(a) movimiento a lo largo de la curva; (b) desplazamiento a la derecha; (c) desplazamiento a la derecha; (d) desplazamiento a la derecha. La regla: el precio mueve sobre la curva; los determinantes mueven la curva."),
    3: ("Respuesta esperada",
        "La ley de la demanda: a precio menor, más vasos vendidos. Cambia la cantidad demandada (movimiento a lo largo de la curva del invierno), no la demanda entera. Un determinante que además aumentaría sus ventas: una preferencia estacional (más frío, bebidas calientes) o más consumidores en la calle."),
    4: ("Respuesta esperada",
        "Con el mismo ingreso, un precio mayor deja menos capacidad de compra para otras cosas: el consumidor restringe la cantidad o busca sustitutos. Por eso, cuando el precio baja, con el mismo bolsillo alcanza para más unidades."),
    5: ("Respuesta esperada",
        "Sustituto: se usa en lugar de otro (café y té; margarina y mantequilla): si sube el precio de uno, la demanda del otro aumenta. Complementario: se consume junto con otro (gas y cocina; celular y plan de datos): si sube el precio de uno, la demanda del otro disminuye."),
    6: ("Respuesta esperada",
        "Las familias planifican compras esperando precios y aprovechando bajadas; los negocios fijan precios sabiendo que un precio menor atrae más compradores y un alza reduce las ventas. Entender la demanda convierte la observación diaria del mercado en decisiones razonadas. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (definición de la demanda y sus dos condiciones, ley de la demanda y lectura de escalas y curvas, determinantes de la demanda, y distinción entre movimiento y desplazamiento con casos peruanos y piuranos) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los ejemplos (limón del mercado central, helados de Máncora, gorros de la sierra, gas doméstico) son datos de estudio para la clase, no estadísticas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir demanda con cantidad demandada, dibujar la curva con pendiente positiva, olvidar que la demanda exige capacidad de pago, confundir sustitutos con complementarios y no distinguir el movimiento a lo largo de la curva del desplazamiento de la curva.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
