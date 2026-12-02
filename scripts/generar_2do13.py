#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 13 de 2.º de secundaria — Consumidor e informalidad económica:
separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "13"
NOMBRE = "Consumidor e informalidad económica"
CARPETA = "13_CONSUMIDOR_E_INFORMALIDAD_ECONOMICA"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La cadena económica y sus dos rutas de venta.</strong> Del productor al consumidor, la venta puede seguir la ruta formal —con registro, comprobantes y tributos— o la ruta informal, sin registro ni protección. Cada ruta lleva consecuencias distintas para el trabajador, el consumidor y el país. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="370" viewBox="0 0 700 370" role="img" aria-label="Cadena económica con ruta formal e informal">
        <defs>
          <marker id="m13a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="150" y="20" width="180" height="60" rx="9" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="240" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">PRODUCCIÓN</text>
        <text x="240" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">talleres, chacras, fábricas</text>
        <rect x="470" y="20" width="180" height="60" rx="9" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="560" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">DISTRIBUCIÓN</text>
        <text x="560" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">mercados, bodegas, tiendas</text>
        <line x1="330" y1="50" x2="466" y2="50" stroke="#20242c" stroke-width="2.2" marker-end="url(#m13a)"/>
        <rect x="470" y="130" width="180" height="60" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="560" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">CONSUMO</text>
        <text x="560" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">el punto final de la cadena</text>
        <line x1="560" y1="80" x2="560" y2="126" stroke="#20242c" stroke-width="2.2" marker-end="url(#m13a)"/>
        <rect x="40" y="120" width="290" height="80" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="2"/>
        <text x="185" y="144" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">RUTA FORMAL</text>
        <text x="185" y="164" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">con RUC y licencia · boleta o factura</text>
        <text x="185" y="182" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">contratos y beneficios · tributos que financian servicios</text>
        <rect x="40" y="215" width="290" height="80" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="2"/>
        <text x="185" y="239" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">RUTA INFORMAL</text>
        <text x="185" y="259" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">sin registro ni licencia · sin comprobante</text>
        <text x="185" y="277" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">sin contrato ni beneficios · evasión de tributos</text>
        <line x1="330" y1="160" x2="466" y2="160" stroke="#3c6e3c" stroke-width="2.2" marker-end="url(#m13a)"/>
        <line x1="330" y1="255" x2="466" y2="170" stroke="#7a1e1e" stroke-width="2" marker-end="url(#m13a)"/>
        <rect x="40" y="310" width="620" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="350" y="328" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Regla para recordar: cada compra es una decisión — pedir la boleta apoya la ruta formal y sus beneficios.</text>
        <text x="350" y="346" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">La informalidad es refugio para algunos y freno para todos.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Pasos de la formalización de un negocio pequeño (visión escolar).</strong> La formalización comienza con el registro único de contribuyentes que entrega la SUNAT y continúa con la licencia municipal y los comprobantes de venta; al final llegan los beneficios: crédito formal, contratos y crecimiento. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="360" viewBox="0 0 700 360" role="img" aria-label="Pasos de la formalización">
        <defs>
          <marker id="m13b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="30" y="60" width="120" height="110" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="90" y="86" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#1f3a5f">paso 1</text>
        <text x="90" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">definir la</text>
        <text x="90" y="124" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">actividad del</text>
        <text x="90" y="142" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">negocio</text>
        <line x1="150" y1="115" x2="178" y2="115" stroke="#20242c" stroke-width="2" marker-end="url(#m13b)"/>
        <rect x="182" y="60" width="120" height="110" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="242" y="86" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">paso 2</text>
        <text x="242" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">RUC en la</text>
        <text x="242" y="124" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">SUNAT</text>
        <text x="242" y="142" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">el registro</text>
        <line x1="302" y1="115" x2="330" y2="115" stroke="#20242c" stroke-width="2" marker-end="url(#m13b)"/>
        <rect x="334" y="60" width="120" height="110" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="394" y="86" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">paso 3</text>
        <text x="394" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">licencia</text>
        <text x="394" y="124" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">municipal</text>
        <text x="394" y="142" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">el permiso</text>
        <line x1="454" y1="115" x2="482" y2="115" stroke="#20242c" stroke-width="2" marker-end="url(#m13b)"/>
        <rect x="486" y="60" width="120" height="110" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="546" y="86" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#5b3d86">paso 4</text>
        <text x="546" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">boletas y</text>
        <text x="546" y="124" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">facturas</text>
        <text x="546" y="142" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">los comprobantes</text>
        <rect x="150" y="200" width="400" height="76" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="2"/>
        <text x="350" y="226" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">paso 5: los beneficios de la formalidad</text>
        <text x="350" y="248" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">crédito formal · contratos y beneficios · confianza de los clientes</text>
        <text x="350" y="266" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">posibilidad de crecer y vender más lejos</text>
        <rect x="60" y="296" width="580" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="350" y="314" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Nota escolar: el Estado promueve la formalización con trámites simplificados y apoyo a las MYPE.</text>
        <text x="350" y="332" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">Esquema de estudio; no sustituye los requisitos legales reales.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema 12 cerró el estudio del crédito; ahora el recorrido llega al punto final de la cadena económica: el <strong>consumidor</strong>, la persona que usa bienes y servicios para satisfacer sus necesidades. Todo lo producido —del pan del mercado al celular del barrio— termina en su decisión de comprar. Y porque decide, el consumidor tiene <strong>derechos</strong> que lo protegen frente a precios confusos, productos vencidos o publicidad engañosa.",
        "En el camino de la cadena también aparece una realidad visible en toda la calle: la <strong>informalidad económica</strong>, la actividad que opera sin registro ni licencias, con trabajadores sin contrato y ventas sin comprobantes. En Piura se ve en los puestos del mercado, en los mototaxis y en los talleres de Catacaos. Comprender sus causas, sus efectos y el camino de la formalización es parte de la educación económica del ciudadano.",
    ]
    proposito = [
        "Explicar el papel del consumidor en la cadena económica y reconocer sus principales derechos.",
        "Identificar las funciones del Indecopi, del libro de reclamaciones y de los comprobantes de venta.",
        "Explicar qué es la informalidad económica, sus causas y sus efectos para el trabajador y el país.",
        "Describir los pasos de la formalización y las decisiones del consumidor que la apoyan.",
    ]
    desarrollo = [
        ("3.1 El consumidor: el punto final de la cadena económica", [
            "La cadena producción–distribución–consumo termina en el <strong>consumidor</strong>: quien compra o usa el bien o el servicio para satisfacer una necesidad. Con su presupuesto limitado, decide qué comprar, dónde y cuánto; y esas decisiones, sumadas a las de millones de consumidores, orientan a productores y comerciantes. En 1.º se estudió el consumo responsable: comparar precios, distinguir necesidades de deseos y cuidar el presupuesto son hábitos que ahora cobran sentido económico pleno.",
            "El consumidor no es solo un bolsillo: es también un ciudadano. Cada compra es una decisión económica con dos efectos: satisface su necesidad y, según cómo compre, sostiene una u otra forma de vender. De esa doble condición nacen los derechos del consumidor y la importancia de los comprobantes.",
        ]),
        ("3.2 Los derechos del consumidor y el Indecopi", [
            "El Código de Protección y Defensa del Consumidor reúne los derechos básicos: recibir <strong>información veraz</strong> sobre precio y características; la <strong>salud e inocuidad</strong> del producto, que no dañe la salud; la <strong>indemnización o el cambio</strong> cuando el producto falla; y la protección frente a la <strong>publicidad engañosa</strong>. En el Perú, el instituto protector es el <strong>Indecopi</strong>, creado a inicios de la década de 1990, que orienta al consumidor y sanciona a las empresas que incumplen.",
            "La herramienta cotidiana del reclamo es el <strong>libro de reclamaciones</strong>, que los establecimientos deben poner a disposición del cliente; guardada la <strong>boleta o factura</strong>, el reclamo queda documentado. El comprobante no es un papel de más: documenta la venta, protege el reclamo y declara la operación al Estado. Pedirlo es un derecho y un gesto de ciudadanía económica.",
        ]),
        ("3.3 La informalidad económica: qué es", [
            "La <strong>informalidad económica</strong> es la actividad que opera fuera de las normas básicas: sin registro tributario, sin licencia municipal, con trabajadores sin contrato ni beneficios y con ventas sin comprobantes. Se la reconoce en los ambulantes sin puesto autorizado, los talleres sin licencia, las bodegas sin registro y las labores por encargo sin contrato. En las encuestas nacionales, cerca de <strong>siete de cada diez trabajadores ocupados</strong> aparecen en situación de empleo informal (dato aproximado de estudio).",
            "La informalidad no es igual en todos los casos: hay quien informal por necesidad inmediata y quien informal para evadir normas y costos. El punto de partida es comprender que la calle expresa una condición económica: millones de personas producen y venden fuera del circuito formal, con ventajas cortas y costos largos.",
        ]),
        ("3.4 Causas y efectos de la informalidad", [
            "Entre las <strong>causas</strong> se cuentan el costo y el tiempo que exige formalizarse, el desempleo y los bajos ingresos que empujan a la venta ambulante, la poca información sobre los trámites y la fiscalización débil en algunas zonas. Las <strong>efectos</strong> se reparten: el trabajador informal carece de contrato, seguros y pensiones; el negocio informal no accede al crédito formal y se estanca; el país recauda menos tributos para servicios públicos; y los comerciantes formales compiten deslealmente con quien no paga ni cumple.",
            "El balance es claro: la informalidad funciona como <strong>refugio</strong> para quien no encuentra cabida en el circuito formal, pero como <strong>freno</strong> para el desarrollo: menor productividad, menor recaudación, menor protección. Por eso la política pública busca eliminar barreras de entrada con trámites simplificados y apoyo a las micro y pequeñas empresas (MYPE).",
        ]),
        ("3.5 Formalización: el camino y el papel del consumidor", [
            "La <strong>formalización</strong> de un negocio pequeño comienza con el <strong>registro único de contribuyentes (RUC)</strong> que entrega la SUNAT, continúa con la <strong>licencia municipal</strong> y se sostiene con el uso de <strong>boletas y facturas</strong> y el pago de los tributos. A cambio llegan los beneficios: acceso al crédito formal, la posibilidad de contratar con beneficios, la confianza de los clientes y la chance de crecer y vender más lejos.",
            "El consumidor también participa: pedir la boleta o factura en cada compra, reclamar cuando se incumple y preferir comercios que cumplan. Con estas decisiones simples, la calle enseña a las tiendas que la formalidad se agradece; y con los tributos que la formalidad recauda, la comunidad financia los servicios públicos que todos usan.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. El consumidor frente al productor",
        ["Aspecto", "Consumidor", "Productor o comerciante"],
        [22, 39, 39],
        [
            ("Rol en la cadena", "Punto final: usa el bien o el servicio.", "Origen: crea o vende el bien."),
            ("Qué decide", "Qué comprar, dónde y cuánto, con su presupuesto.", "Qué producir, cómo y a qué precio."),
            ("Qué lo protege", "Sus derechos, el Indecopi y el libro de reclamaciones.", "El registro, la licencia y los contratos."),
            ("Su decisión económica", "Consumo responsable: comparar y elegir informado.", "Formalizarse para crecer y acceder al crédito."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Derechos del consumidor",
            ["Derecho", "En qué consiste", "Ejemplo de estudio"],
            [24, 40, 36],
            [
                ("Información veraz", "Precios y características claras y ciertas.", "El precio anunciado es el que se cobra."),
                ("Salud e inocuidad", "El producto no daña la salud.", "Los alimentos con fecha vigente."),
                ("Indemnización o cambio", "Reparación cuando el producto falla.", "El cambio del electrodoméstico defectuoso."),
                ("Protección ante publicidad engañosa", "La oferta debe ser real.", "La «oferta» que no existía se sanciona."),
                ("Reclamo documentado", "Libro de reclamaciones y comprobante.", "La queja registrada con la boleta guardada."),
            ]),
        (
            "Cuadro comparativo 3. Comercio formal frente a informal",
            ["Aspecto", "Formal", "Informal"],
            [24, 38, 38],
            [
                ("Registro", "Con RUC y licencia.", "Sin registro ni licencia."),
                ("Comprobantes", "Boleta o factura en cada venta.", "Sin comprobante."),
                ("Trabajo", "Con contrato y beneficios.", "Sin contrato ni beneficios."),
                ("Tributos", "Paga y financia servicios públicos.", "No paga: evasión tributaria."),
                ("Crédito formal", "Puede acceder y crecer.", "No accede; se estanca."),
            ]),
        (
            "Cuadro comparativo 4. Causas y efectos de la informalidad (visión escolar)",
            ["Causa frecuente", "Efecto que produce"],
            [50, 50],
            [
                ("Costo y tiempo de formalizarse", "Negocios que nacen y quedan fuera del registro."),
                ("Desempleo y bajos ingresos", "Venta ambulante como refugio de ingreso."),
                ("Poca información sobre los trámites", "Miedo o descuido frente a los requisitos."),
                ("Fiscalización débil en algunas zonas", "Evasión extendida y competencia desleal."),
                ("Trabajo sin contrato ni beneficios", "Familias sin seguros ni pensiones."),
                ("Menor recaudación de tributos", "Menos recursos para servicios públicos."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: el cuadro 3 muestra que la diferencia entre formalidad e informalidad no está en el tamaño del negocio sino en su relación con las normas. La venta del puesto con boleta declara su operación, paga tributos y puede pedir crédito; la venta sin registro escapa de todo y también de todo beneficio. La comparación enseña la regla de ciudadanía económica: cada compra con comprobante apoya la ruta que protege al trabajador, al consumidor y a los servicios públicos.",
    ]
    peru = [
        "En el Perú, la protección del consumidor recae en el Indecopi y en el Código de Protección y Defensa del Consumidor; el registro tributario lo administra la SUNAT; y el empleo se mide con encuestas permanentes del INEI, que muestran una proporción alta de empleo informal en el país (dato aproximado de estudio). El Estado promueve la formalización con trámites simplificados y programas de apoyo a las micro y pequeñas empresas, porque la formalidad amplía la recaudación y la protección del trabajo.",
    ]
    piura = [
        "Piura muestra la convivencia de las dos rutas: los mercados de abastos con puestos registrados junto a vendedores ambulantes, los mototaxis que recorren los distritos, los talleres artesanales de Catacaos con su filigrana de plata —patrimonio local— que muchas veces vende sin comprobante. El ejercicio del estudiante es observar con respeto y preguntar: ¿el puesto tiene registro?, ¿entrega boleta?, ¿qué ganaría al formalizarse? Con esas preguntas, la informalidad deja de ser un paisaje invisible y se vuelve un tema de análisis y decisiones.",
    ]
    ejercicios = [
        ejercicio_res(1, "Reconocer el derecho",
                      "La tienda anuncia un precio y en caja cobra otro mayor. ¿Qué derecho se incumple y qué puede hacer el consumidor?",
                      ["Se incumple el derecho a la información veraz: el precio anunciado debe respetarse.",
                       "El consumidor puede reclamar en el libro de reclamaciones del establecimiento, con su boleta como sustento.",
                       "Si no hay solución, puede acudir al Indecopi, que orienta y sanciona."],
                      "Se incumple el derecho a la información veraz; el reclamo se registra en el libro de reclamaciones y puede llegar al Indecopi."),
        ejercicio_res(2, "Clasificar la ruta",
                      "Compare dos puestos del mercado: uno con RUC y boleta, otro sin registro ni comprobante. ¿Qué consecuencias tiene cada ruta?",
                      ["El puesto formal declara su venta, paga tributos y puede pedir crédito para crecer.",
                       "El puesto informal no declara ni paga: su trabajador no tiene beneficios y no accede al crédito formal.",
                       "El país recauda menos y la competencia se vuelve desleal contra el que cumple."],
                      "La ruta formal protege y permite crecer; la informal ofrece ventajas cortas pero deja sin protección al trabajador y sin recursos al país."),
        ejercicio_res(3, "Calcular el porcentaje informal",
                      "En un mercado de estudio hay 90 puestos, de los cuales 58 no tienen RUC. Calcule el porcentaje de puestos informales.",
                      ["Identifique: informales = 58; total = 90.",
                       "Divida: 58 ÷ 90 ≈ 0.644.",
                       "Convierta a porcentaje: 0.644 × 100 ≈ 64.4%."],
                      "Cerca del 64.4% de los puestos del mercado de estudio opera sin RUC: una mayoría informal con efectos para todos."),
        ejercicio_res(4, "El reclamo paso a paso",
                      "La familia compró un alimento vencido y guardó la boleta. ¿Qué pasos sigue el reclamo?",
                      ["Registre el reclamo en el libro de reclamaciones del establecimiento.",
                       "Presente la boleta como comprobante de la compra.",
                       "Si el proveedor no responde, acuda al Indecopi con el reclamo documentado."],
                      "Libro de reclamaciones, boleta guardada e Indecopi: tres pasos que convierten una queja en un reclamo con efectos."),
    ]
    sintesis = [
        "El consumidor es el punto final de la cadena económica; sus decisiones orientan la producción.",
        "El consumidor tiene derechos: información veraz, salud e inocuidad, indemnización y protección ante la publicidad engañosa.",
        "El Indecopi protege al consumidor; el libro de reclamaciones y la boleta o factura documentan el reclamo.",
        "La informalidad opera sin registro ni normas: sin contrato para el trabajador, sin tributos para el país, sin crédito para el negocio.",
        "La formalización —RUC, licencia, comprobantes— abre crédito y crecimiento; el consumidor la apoya pidiendo siempre su comprobante.",
    ]
    glosario = [
        ("Consumidor", "Persona que usa bienes y servicios para satisfacer sus necesidades."),
        ("Consumo responsable", "Comprar comparando y eligiendo informado, con el presupuesto en orden."),
        ("Derechos del consumidor", "Garantías básicas: información veraz, inocuidad, indemnización y más."),
        ("Indecopi", "Instituto peruano que protege a los consumidores y la competencia leal."),
        ("Libro de reclamaciones", "Registro obligatorio donde el cliente documenta su queja."),
        ("Publicidad engañosa", "Oferta que promete lo que no cumple; prohibida por la ley."),
        ("Boleta de venta", "Comprobante que documenta la venta para el cliente."),
        ("Factura", "Comprobante que además sustenta operaciones entre negocios."),
        ("Informalidad económica", "Actividad sin registro ni cumplimiento de las normas básicas."),
        ("Trabajador informal", "Quien labora sin contrato, ni seguros, ni beneficios."),
        ("Evasión tributaria", "No pagar los tributos que corresponden."),
        ("RUC", "Registro único de contribuyentes que entrega la SUNAT."),
        ("SUNAT", "Superintendencia Nacional de Aduanas y de Administración Tributaria."),
        ("Formalización", "Proceso de inscribir y registrar el negocio para operar en la legalidad."),
        ("MYPE", "Micro y pequeña empresa; el Estado le da apoyo para formalizar y crecer."),
        ("Competencia desleal", "Ventaja injusta frente a quien sí cumple las normas."),
        ("Contrato de trabajo", "Acuerdo que da beneficios y protección al trabajador."),
        ("Tributo", "Pago obligatorio que financia los servicios públicos."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre mercados, eficiencia y el papel del Estado.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre consumidores, producción y desigualdad.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de demanda del consumidor, producción y sector público.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de consumo y economía informal.",
        "Indecopi. Código de Protección y Defensa del Consumidor y materiales de educación al consumidor (referencia institucional general).",
        "INEI. Encuestas permanentes de empleo y medición del empleo informal (referencia estadística general).",
        "SUNAT. Información sobre el RUC y los trámites de formalización (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/B: 4/C: 4/D: 3)
# =====================================================================
CUE_A = [
    ("El consumidor es el agente que:", "produce los bienes en la fábrica.",
     "transporta los productos al mercado.",
     "usa bienes y servicios para satisfacer sus necesidades.",
     "recauda los tributos del país.", "C"),
    ("Cobrar un precio distinto del anunciado incumple el derecho a:", "la devolución del envase.",
     "la devolución del IGV.",
     "el sorteo del establecimiento.",
     "la información veraz.", "D"),
    ("Las quejas de los clientes se registran, sobre todo, en:", "el almanaque de la tienda.",
     "el Libro de Reclamaciones.",
     "la lista de la SBS.",
     "el RUC de la municipalidad.", "B"),
    ("El Indecopi es el instituto que:", "protege los derechos del consumidor y la competencia leal.",
     "fabrica los productos del mercado.",
     "presta los créditos del barrio.",
     "emite la moneda nacional.", "A"),
    ("La informalidad económica implica operar:", "con registro completo y tributos al día.",
     "solo con facturas electrónicas.",
     "sin registro ni cumplimiento de las normas básicas.",
     "únicamente en centros comerciales.", "C"),
    ("El trabajador informal carece, en general, de:", "horario de descanso en la feria.",
     "clientes en el barrio.",
     "inscripción en el club deportivo.",
     "contrato, seguros y beneficios.", "A"),
    ("La evasión tributaria reduce:", "el precio de los productos.",
     "el número de vendedores.",
     "las filas del mercado.",
     "los recursos para los servicios públicos.", "D"),
    ("Una causa frecuente de la informalidad es:", "la alegría de la feria.",
     "el costo y el tiempo que exige formalizarse.",
     "el exceso de boletas.",
     "la temporada de lluvias.", "B"),
    ("Pedir la boleta o factura en cada compra:", "sirve solo para acumular papeles.",
     "es opcional según el humor del vendedor.",
     "apoya la formalidad y documenta el reclamo.",
     "impide la venta del producto.", "C"),
    ("El registro único de contribuyentes (RUC) lo entrega:", "la SUNAT.",
     "el BCRP.",
     "la SBS.",
     "la feria del distrito.", "A"),
    ("La competencia desleal afecta sobre todo a:", "los ministerios.",
     "los bancos centrales.",
     "los comerciantes que sí cumplen las normas.",
     "los turistas extranjeros.", "D"),
    ("El consumo responsable implica:", "comprar por impulso en las ofertas.",
     "comparar precios y elegir informado, con el presupuesto en orden.",
     "gastar todo el ingreso el mismo día.",
     "evitar los comprobantes de venta.", "B"),
    ("La formalización permite al negocio pequeño:", "trabajar siempre a oscuras.",
     "acceder al crédito formal y crecer con confianza.",
     "olvidar los tributos definitivamente.",
     "vender solo de noche.", "B"),
    ("En Piura, la informalidad se observa con frecuencia en:", "los laboratorios universitarios.",
     "los aeropuertos internacionales.",
     "los ambulantes, mototaxis y talleres sin registro.",
     "las oficinas de la SBS.", "C"),
]

def filas_b():
    return [
        ("El consumidor está al final de la cadena producción–distribución–consumo.", "V"),
        ("El libro de reclamaciones es opcional para los establecimientos.", "F"),
        ("El Indecopi protege a los consumidores frente a la publicidad engañosa.", "V"),
        ("La informalidad no afecta al país porque el dinero igual circula.", "F"),
        ("El trabajador informal no cuenta con contrato ni beneficios de ley.", "V"),
        ("Pedir la boleta o la factura apoya la formalidad y documenta el reclamo.", "V"),
        ("Formalizar no exige ningún trámite ni requisito.", "F"),
        ("La publicidad engañosa está permitida si el precio es bueno.", "F"),
    ]

items_c = [
    "El agente que utiliza bienes y servicios para satisfacer necesidades es el " + LINEA() + ".",
    "Las quejas del consumidor se registran en el Libro de " + LINEA() + ".",
    "El " + LINEA() + " protege los derechos del consumidor en el Perú.",
    "La actividad sin registro ni licencias se llama economía " + LINEA() + ".",
    "El registro único de contribuyentes se conoce por sus siglas: " + LINEA() + ".",
    "La " + LINEA() + " tributaria perjudica el financiamiento de los servicios públicos.",
]

pares_d = [
    ("Consumidor ( )", "A. Instituto protector de los derechos del consumidor."),
    ("Indecopi ( )", "B. Comprobante que documenta la venta."),
    ("RUC ( )", "C. Persona que usa bienes y servicios."),
    ("Boleta o factura ( )", "D. Situación sin contrato ni beneficios."),
    ("Trabajador informal ( )", "E. Registro tributario que entrega la SUNAT."),
    ("Evasión tributaria ( )", "F. No pagar los tributos que corresponden."),
]

bloque_e = (
    "Tabla 1. Los puestos de un mercado (datos de estudio)",
    ["Dato del mercado", "Cantidad"],
    [
        ("Puestos con RUC y boleta", "15"),
        ("Puestos sin RUC ni comprobante", "25"),
        ("Total de puestos", "40"),
    ],
    [
        "¿Qué porcentaje de puestos opera en informalidad? Muestre el cálculo.",
        "¿Qué consecuencias tiene para el trabajador de un puesto informal?",
        "¿Qué ganarían el mercado y el país si esos puestos se formalizaran?",
        "¿Qué puede hacer el consumidor para promover la formalidad?",
    ])

items_f = [
    "(Leer) Con la Tabla 1, calcule el porcentaje informal y explique qué muestra el dato.",
    "(Clasificar) Clasifique formal o informal: tienda con RUC y boleta; ambulante sin registro; taller con licencia; venta sin comprobante.",
    "(Caso) Compró un producto vencido y guardó la boleta. Describa los pasos del reclamo y la institución que lo protege.",
    "(Razonar) ¿Por qué la informalidad es refugio para algunos y freno para el país?",
    "(Diferenciar) Diferencia la ruta formal y la informal por tres aspectos: registro, comprobantes y beneficios.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre el papel del consumidor frente a la formalidad.",
]

just_b = {
    1: ("V", "Esa es la posición del consumidor en la cadena económica."),
    2: ("F", "Es obligatorio. Corrección: los establecimientos deben ponerlo a disposición del cliente."),
    3: ("V", "Es una de sus funciones centrales: orientar y sancionar."),
    4: ("F", "Sí afecta. Corrección: reduce tributos, deja sin protección al trabajador y compite deslealmente."),
    5: ("V", "Es la condición típica del empleo informal."),
    6: ("V", "El comprobante documenta la venta y declara la operación."),
    7: ("F", "Sí exige. Corrección: hay trámites (RUC, licencia, comprobantes); por eso el Estado los simplifica."),
    8: ("F", "Está prohibida. Corrección: la oferta debe ser real; el Indecopi sanciona la publicidad engañosa."),
}

just_c = [
    ("consumidor", "El punto final de la cadena económica."),
    ("Reclamaciones", "El registro de quejas del establecimiento."),
    ("Indecopi", "El instituto protector del consumidor."),
    ("informal", "Sin registro ni normas básicas."),
    ("RUC", "Registro único de contribuyentes."),
    ("evasión", "No pagar los tributos que corresponden."),
]

d_resp = ("1-C; 2-A; 3-E; 4-B; 5-D; 6-F",
          "Clave completa: consumidor (C), Indecopi (A), RUC (E), boleta o factura (B), trabajador informal (D), evasión tributaria (F). Cada letra se usa una sola vez.")

just_e = {
    1: ("25 ÷ 40 = 0.625, es decir, 62.5% de los puestos.",
        "Más de la mitad del mercado opera sin registro: el dato de estudio ilustra la magnitud que las encuestas nacionales muestran a escala del país."),
    2: ("No tiene contrato, ni seguros, ni beneficios; su negocio no accede al crédito formal.",
        "La ruta informal deja al trabajador desprotegido y al negocio sin financiamiento para crecer."),
    3: ("Recaudación de tributos para servicios públicos y acceso a crédito y beneficios para los puestos.",
        "La formalidad financia servicios y abre crédito y crecimiento; el mercado completo gana confianza."),
    4: ("Pedir siempre la boleta o factura y reclamar cuando se incumple.",
        "Cada compra con comprobante declara la operación y premia a los comercios que cumplen."),
}

just_f = {
    1: ("Respuesta esperada",
        "25 ÷ 40 = 0.625 → 62.5% informal (datos de estudio). El dato muestra que la informalidad es mayoría en el mercado de estudio, con los efectos de protección, tributos y crédito descritos en la separata."),
    2: ("Respuesta esperada",
        "Formal: tienda con RUC y boleta; taller con licencia. Informal: ambulante sin registro; venta sin comprobante. El criterio es la relación con las normas, no el tamaño."),
    3: ("Respuesta esperada",
        "Pasos: registrar el reclamo en el libro de reclamaciones, presentar la boleta guardada y, si no hay respuesta, acudir al Indecopi. La institución protectora es el Indecopi, con su Código de Protección y Defensa del Consumidor."),
    4: ("Respuesta esperada",
        "Refugio: ante el desempleo y las barreras para formalizar, la venta informal sostiene el ingreso de muchas familias. Freno: reduce tributos y protección, compite deslealmente y no da crédito ni crecimiento. Se admite cualquier análisis equivalente."),
    5: ("Respuesta esperada",
        "Registro: formal con RUC y licencia, informal sin ellos. Comprobantes: formal entrega boleta o factura, informal no. Beneficios: formal con contratos, tributos al día y acceso a crédito; informal sin contrato, sin tributos y sin crédito formal."),
    6: ("Respuesta esperada",
        "El consumidor decide dos veces: qué comprar y cómo comprarlo. Pidiendo su comprobante y reclamando cuando se incumple, apoya la ruta que protege al trabajador, financia los servicios públicos y sostiene la competencia leal. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (papel del consumidor y sus derechos, funciones del Indecopi y del libro de reclamaciones, concepto de informalidad económica con sus causas y efectos, pasos de la formalización y papel del consumidor en ella) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los datos de las tablas son de estudio, no estadísticas oficiales; las referencias al empleo informal son aproximadas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir la boleta con un papel opcional, creer que la informalidad no tiene efectos y olvidar que el reclamo exige comprobante. Con este tema se completa el temario del grado.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
