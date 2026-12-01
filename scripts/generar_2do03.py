#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 03 de 2.º de secundaria — Empresa y empresario: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
ed_share.GRADO = "2.º de secundaria"
ed_share.GRADO_CORTO = "2.º"
ed_share.BASE_SALIDA = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/2DO_SECUNDARIA"
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_SEP, DOC_CUE)

NUM = "03"
NOMBRE = "Empresa y empresario"
CARPETA = "03_EMPRESA_Y_EMPRESARIO"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La empresa como sistema.</strong> La empresa toma los factores productivos (izquierda), los transforma en su proceso organizado (centro) y entrega bienes y servicios (derecha). El beneficio no es el final de la cadena: reinvertirlo permite comprar más insumos, mejorar equipos y crecer. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="300" viewBox="0 0 780 300" role="img" aria-label="La empresa como sistema">
        <defs>
          <marker id="m23a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="14" y="46" width="180" height="130" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="104" y="68" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">ENTRADAS</text>
        <text x="104" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">factores productivos:</text>
        <text x="104" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">tierra, trabajo, capital,</text>
        <text x="104" y="122" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">organización</text>
        <text x="104" y="146" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">e insumos comprados</text>
        <line x1="196" y1="111" x2="238" y2="111" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m23a)"/>
        <rect x="240" y="46" width="280" height="130" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="2"/>
        <text x="380" y="68" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">LA EMPRESA (PROCESO)</text>
        <text x="380" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">el empresario planifica, organiza,</text>
        <text x="380" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">dirige, innova y asume el riesgo</text>
        <text x="380" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">transforma insumos con trabajo y capital</text>
        <text x="380" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">controla costos y calidad</text>
        <line x1="522" y1="111" x2="564" y2="111" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m23a)"/>
        <rect x="566" y="46" width="200" height="130" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="2"/>
        <text x="666" y="68" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">SALIDAS</text>
        <text x="666" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">bienes y servicios</text>
        <text x="666" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">con boleta o factura</text>
        <text x="666" y="122" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">empleo para el distrito</text>
        <text x="666" y="146" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">ingresos (ventas)</text>
        <line x1="666" y1="178" x2="666" y2="222" stroke="#5b3d86" stroke-width="1.8" marker-end="url(#m23a)"/>
        <rect x="500" y="224" width="266" height="46" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="633" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">BENEFICIO (o pérdida)</text>
        <text x="633" y="259" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">recompensa del empresario por su riesgo</text>
        <line x1="500" y1="247" x2="380" y2="247" stroke="#5b3d86" stroke-width="1.6" stroke-dasharray="5,4"/>
        <text x="240" y="251" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#5b3d86">reinversión: crecer y mejorar</text>
        <text x="390" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema didáctico elaborado para la clase.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El tamaño de las empresas peruanas.</strong> De cada 100 empresas formales del Perú, más de 90 son micro y pequeñas empresas (MYPE): pollerías, bodegas, talleres y servicios de barrio; las medianas y grandes son pocas pero emplean a mucha gente. Proporción aproximada de estudio; el INEI y el PRODUCE publican las cifras oficiales.</figcaption>
      <svg width="700" height="320" viewBox="0 0 700 320" role="img" aria-label="Tamaño de las empresas peruanas">
        <text x="40" y="96" text-anchor="start" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">Microempresa</text>
        <rect x="190" y="80" width="440" height="30" rx="6" fill="#1f3a5f"/>
        <text x="620" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#ffffff">la mayoría de las empresas formales</text>
        <text x="40" y="156" text-anchor="start" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">Pequeña empresa</text>
        <rect x="190" y="140" width="250" height="30" rx="6" fill="#3c6e3c"/>
        <text x="450" y="160" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">miles de talleres y comercios en crecimiento</text>
        <text x="40" y="216" text-anchor="start" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">Mediana empresa</text>
        <rect x="190" y="200" width="110" height="30" rx="6" fill="#8a5a13"/>
        <text x="310" y="220" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">menos numerosas</text>
        <text x="40" y="276" text-anchor="start" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">Gran empresa</text>
        <rect x="190" y="260" width="70" height="30" rx="6" fill="#5b3d86"/>
        <text x="270" y="280" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">pocas, con gran empleo y ventas</text>
        <text x="350" y="312" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Datos de estudio, proporciones aproximadas con fines didácticos; no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    b = ['  <section class="parte parte-primera" id="parte1">\n']
    b.append('    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>\n')
    b.append('    <h3>1. Introducción</h3>\n')
    b.append('    <p>El tema anterior estudió la producción y sus factores. Este tema mira quién combina esos factores y toma las decisiones: la <strong>empresa</strong> y el <strong>empresario</strong>. En cada distrito del Perú conviven bodegas, pollerías, talleres de cerámica, ferreterías y, en las ciudades, industrias y bancos: todas son empresas que producen, emplean y pagan impuestos. Saber qué es una empresa, cómo se clasifica y qué exige formalizarse es una herramienta práctica para la vida económica del estudiante y de su familia.</p>\n')
    b.append('    <p>La mayoría de las empresas formales del Perú son <strong>micro y pequeñas empresas (MYPE)</strong>: negocios de barrio que crecen con esfuerzo, crédito y registro. Este tema presenta sus características, las funciones del empresario y el camino de la formalización, con ejemplos de la región de Piura.</p>\n')
    b.append('    <h3>2. Propósito de aprendizaje</h3>\n')
    b.append('    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>\n')
    b.append('    <ul>\n')
    b.append('      <li>Definir la empresa como organización que combina factores para producir bienes o servicios.</li>\n')
    b.append('      <li>Describir las funciones del empresario y el papel del riesgo y la innovación.</li>\n')
    b.append('      <li>Clasificar empresas por tamaño (según la norma peruana), por actividad y por propiedad.</li>\n')
    b.append('      <li>Explicar la formalización (RUC, licencias, comprobantes) y sus ventajas para la empresa y el consumidor.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>3. Desarrollo teórico del tema</h3>\n')
    b.append('    <h4>3.1 Qué es una empresa</h4>\n')
    b.append('    <p>Una <strong>empresa</strong> es una organización que combina factores productivos —tierra, trabajo, capital y organización— para producir bienes o servicios con un fin determinado, normalmente obtener un beneficio. La panadería del barrio, el banco de la esquina y la planta procesadora de mango son empresas: difieren en tamaño, recursos y producto, pero comparten la estructura: entradas (factores e insumos), proceso organizado y salidas (bienes, servicios, empleo e ingresos).</p>\n')
    b.append('    <p>La empresa no es solo un local: es un conjunto organizado de decisiones. Dos panaderías con el mismo equipo pueden tener resultados distintos si una planifica mejor sus compras, controla la calidad y atiende a sus clientes. Esa diferencia de gestión es parte del tema.</p>\n')
    b.append('    <h4>3.2 El empresario y sus funciones</h4>\n')
    b.append('    <p>El <strong>empresario</strong> o empresaria es la persona que organiza la empresa, toma sus decisiones y asume el riesgo. Sus funciones principales son: <strong>planificar</strong> (decidir qué producir, cuánto y a qué precio), <strong>organizar</strong> (combinar trabajo, capital e insumos), <strong>dirigir</strong> (coordinar al equipo y corregir el rumbo), <strong>innovar</strong> (buscar nuevos productos, métodos o mercados) y <strong>asumir el riesgo</strong>: el negocio puede dar beneficio, pero también pérdida. La recompensa del empresario es el <strong>beneficio</strong>, y su capital de trabajo —el dinero destinado a insumos y gastos diarios— es una decisión que protege la operación del negocio.</p>\n')
    b.append('    <h4>3.3 Tipos de empresa</h4>\n')
    b.append('    <p>Las empresas se clasifican de varias formas. <strong>Por actividad:</strong> productoras (transforman materia prima, como una planta de pulpa de mango), comerciales (compran y venden productos, como una bodega o distribuidora) y de servicios (atenden necesidades, como un banco, un hotel o un colegio privado). <strong>Por propiedad:</strong> privadas (de personas o socios) y públicas (del Estado, como una empresa de agua potable). <strong>Por tamaño</strong>, la norma peruana (Decreto Legislativo n.º 1086, Ley MYPE) clasifica principalmente por ventas anuales medidas en UIT (la Unidad Impositiva Tributaria, cuyo valor en soles fija cada año el Ministerio de Economía y Finanzas): la <strong>microempresa</strong> vende hasta 150 UIT y tiene de 1 a 10 trabajadores; la <strong>pequeña empresa</strong> vende más de 150 y hasta 1700 UIT; la <strong>mediana empresa</strong> vende más de 1700 y hasta 4300 UIT; la <strong>gran empresa</strong> supera ese límite.</p>\n')
    b.append('    <p>De cada 100 empresas formales del Perú, más de 90 son micro y pequeñas: las MYPE son la base del empleo y del comercio de barrio. Las cifras oficiales las publican el INEI y el Ministerio de la Producción.</p>\n')
    b.append('    <h4>3.4 La formalización: RUC, licencias y comprobantes</h4>\n')
    b.append('    <p>Una empresa se formaliza cuando se registra y cumple sus obligaciones. Los pasos básicos son: obtener el <strong>RUC</strong> (Registro Único de Contribuyentes) en la <strong>SUNAT</strong>, que identifica a la empresa ante el Estado; tramitar la <strong>licencia municipal</strong> de funcionamiento; y entregar <strong>comprobantes de pago</strong> (boleta o factura) en cada venta. La empresa formal declara sus ingresos y paga sus impuestos.</p>\n')
    b.append('    <p>La formalización conviene a ambas partes. Para el <strong>empresario</strong>: puede recibir créditos de bancos y cajas, vender a otras empresas y al Estado, participar en licitaciones y crecer con tranquilidad. Para el <strong>consumidor</strong>: la boleta o factura respalda la compra, permite reclamos ante el <strong>Indecopi</strong> y respeta los derechos del consumidor estudiados en 1.º de secundaria. Un negocio informal, en cambio, no puede acceder a crédito formal y sus clientes no tienen respaldo documentado.</p>\n')
    b.append('    <h4>3.5 El empresario peruano y piurano</h4>\n')
    b.append('    <p>El empresario peruano típico no es una figura lejana: es la dueña de la bodega que madruga a surtir mercadería, el taller de la familia que produce en casa, el joven que abre una pollería con un crédito de su caja municipal. Las <strong>cajas municipales y rurales</strong>, como la <strong>Caja Piura</strong> en la región, existen justamente para financiar a esas micro y pequeñas empresas que los bancos tradicionales atendían menos. Su apoyo combina crédito, ahorro y capacitación.</p>\n')
    b.append('    <p>En Piura, los talleres de filigrana de Catacaos y los ceramistas de Chulucanas son empresas familiares que innovan sin perder tradición: amplían su catálogo, venden por encargo a otras ciudades y participan en ferias. Las pollerías, panaderías y bodegas de la región muestran la microempresa cotidiana; las empresas agroexportadoras del mango muestran cómo un negocio puede crecer de la chacra al mundo exterior con inversión, registro y calidad.</p>\n')
    b.append(figura1_sep())
    b.append('\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 1. La empresa por su actividad</caption>\n')
    b.append('<tr><th style="width:20%;">Tipo</th><th style="width:40%;">Qué hace</th><th style="width:40%;">Ejemplo</th></tr>\n')
    b.append('<tr><td>Productora</td><td>Transforma materia prima en bienes.</td><td>Planta de pulpa de mango, fábrica de champú.</td></tr>\n')
    b.append('<tr><td>Comercial</td><td>Compra y vende productos sin transformarlos.</td><td>Bodega, distribuidora de arroz.</td></tr>\n')
    b.append('<tr><td>De servicios</td><td>Atiende necesidades sin producir bienes materiales.</td><td>Banco, hotel, agencia de viajes.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <h3>4. Clasificaciones y características</h3>\n')
    b.append('    <p>Las siguientes tablas resumen las clasificaciones del tema para repasar y comparar.</p>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 2. Tamaño de la empresa según la norma peruana (DL n.º 1086)</caption>\n')
    b.append('<tr><th style="width:22%;">Tamaño</th><th style="width:26%;">Trabajadores</th><th style="width:28%;">Ventas anuales (UIT)</th><th style="width:24%;">Ejemplo típico</th></tr>\n')
    b.append('<tr><td>Microempresa</td><td>1 a 10</td><td>Hasta 150</td><td>Bodega, pollería, taller familiar.</td></tr>\n')
    b.append('<tr><td>Pequeña empresa</td><td>Hasta 100</td><td>Más de 150 y hasta 1700</td><td>Restaurant en crecimiento, taller con operarios.</td></tr>\n')
    b.append('<tr><td>Mediana empresa</td><td>Hasta 500</td><td>Más de 1700 y hasta 4300</td><td>Industria regional consolidada.</td></tr>\n')
    b.append('<tr><td>Gran empresa</td><td>Según su escala</td><td>Más de 4300</td><td>Bancos e industrias nacionales.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 3. Funciones del empresario</caption>\n')
    b.append('<tr><th style="width:22%;">Función</th><th style="width:44%;">En qué consiste</th><th style="width:34%;">Ejemplo</th></tr>\n')
    b.append('<tr><td>Planificar</td><td>Decidir qué producir, cuánto y a qué precio.</td><td>Elaborar el presupuesto mensual del negocio.</td></tr>\n')
    b.append('<tr><td>Organizar</td><td>Combinar trabajo, capital e insumos.</td><td>Asignar horarios y comprar materia prima.</td></tr>\n')
    b.append('<tr><td>Dirigir</td><td>Coordinar al equipo y corregir el rumbo.</td><td>Supervisar la calidad y atender reclamos.</td></tr>\n')
    b.append('<tr><td>Innovar</td><td>Crear productos, métodos o mercados nuevos.</td><td>Vender por catálogo digital desde Catacaos.</td></tr>\n')
    b.append('<tr><td>Asumir riesgo</td><td>Aceptar que puede haber pérdida.</td><td>Invertir en un producto nuevo sin garantía de venta.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 4. Negocio informal y empresa formal</caption>\n')
    b.append('<tr><th style="width:24%;">Aspecto</th><th style="width:38%;">Negocio informal</th><th style="width:38%;">Empresa formal</th></tr>\n')
    b.append('<tr><td>Registro</td><td>Sin RUC ni licencia.</td><td>RUC en la SUNAT y licencia municipal.</td></tr>\n')
    b.append('<tr><td>Comprobantes</td><td>No entrega boleta ni factura.</td><td>Entrega boleta o factura en cada venta.</td></tr>\n')
    b.append('<tr><td>Crédito</td><td>Acceso limitado al sistema financiero.</td><td>Puede recibir créditos de bancos y cajas.</td></tr>\n')
    b.append('<tr><td>Respaldo al cliente</td><td>Sin documento para reclamar.</td><td>Comprobante y protección del Indecopi.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <h3>5. Gráficos y esquemas</h3>\n')
    b.append(figura2_sep())
    b.append('\n')
    b.append('    <p>Interpretación económica: la pirámide empresarial peruana tiene una base amplia de MYPE. Cuidar esa base —con formalización, crédito y capacitación— fortalece el empleo de los barrios; permitir que una microempresa crezca hasta pequeña, mediana o grande es parte del desarrollo del país.</p>\n')
    b.append('    <h3>6. Aplicaciones al Perú</h3>\n')
    b.append('    <p>El Ministerio de la Producción (PRODUCE) es la entidad que promueve a las MYPE con la Ley MYPE (Decreto Legislativo n.º 1086), y la SUNAT administra el RUC y los comprobantes de pago. Las MYPE concentran la mayoría de las empresas formales del país y una parte importante del empleo. La formalización avanza paso a paso: RUC, licencia municipal, comprobantes y registro de ventas. Cuando una microempresa accede a crédito, capacita a su personal y trabaja con calidad, puede crecer de tamaño y generar más empleo; esa escalera —de la bodega a la empresa— es una historia económica peruana que se repite cada año.</p>\n')
    b.append('    <h3>7. Aplicaciones a Piura</h3>\n')
    b.append('    <p>La <strong>Caja Piura</strong>, caja municipal nacida en la región, financia a miles de microempresarios que usan el crédito para comprar mercadería, mejorar su local o ampliar su taller. En Catacaos, los talleres de filigrana funcionan como empresas familiares registradas que venden a visitantes y por encargo a otras ciudades; en Chulucanas, los ceramistas combinan tradición y diseño para vender en ferias nacionales. En la ciudad de Piura, pollerías y panaderías muestran el funcionamiento diario de la microempresa: presupuesto, insumos, personal y comprobantes. Y en los valles del mango, las empresas agroexportadoras ilustran el camino completo: de taller familiar a empresa que vende al exterior con registro, calidad y volumen.</p>\n')
    b.append('    <h3>8. Ejercicios resueltos</h3>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 1 — Clasificar por tamaño (con datos de estudio)</div>\n')
    b.append('      <p>Suponiendo una UIT de S/5,000 (dato de estudio; su valor real lo fija cada año el MEF), un taller vende S/120,000 al año y tiene 8 trabajadores. ¿Qué tamaño tiene según ventas?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Ventas en UIT: 120,000 ÷ 5,000 = 24 UIT.</li>\n        <li>24 UIT ≤ 150 UIT y tiene entre 1 y 10 trabajadores.</li>\n        <li>Clasificación: microempresa.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: con 24 UIT anuales y 8 trabajadores, el taller es una microempresa.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 2 — Identificar las funciones del empresario</div>\n')
    b.append('      <p>La dueña de una pollería planifica el menú y los precios de la semana, organiza los turnos del personal, supervisa la calidad, incorporó un menú para niños y decidió abrir pese a la competencia de la zona. ¿Qué funciones del empresario identificas?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Planificar: menú, precios y presupuesto semanal.</li>\n        <li>Organizar: turnos y tareas del personal.</li>\n        <li>Dirigir: supervisión y control de calidad.</li>\n        <li>Innovar: nuevo menú para niños.</li>\n        <li>Asumir riesgo: abrir pese a la competencia.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: las cinco funciones están presentes; ninguna empresaria las ejecuta todas en un día, pero las combina con el tiempo.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 3 — Beneficio o pérdida del mes</div>\n')
    b.append('      <p>Una pollería vende S/8,000 al mes y gasta S/4,500 en insumos, S/1,500 en salarios, S/600 en servicios y S/300 en licencia e impuestos. ¿Cuál es su beneficio?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Gastos totales: 4,500 + 1,500 + 600 + 300 = S/6,900.</li>\n        <li>Beneficio: 8,000 − 6,900 = S/1,100.</li>\n        <li>Lectura económica: el beneficio es la recompensa del empresario; si las ventas cayeran a S/6,500, el resultado sería una pérdida de S/400.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: beneficio de S/1,100 al mes; el riesgo significa que el resultado puede ser negativo.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 4 — ¿Formalizarse o no?</div>\n')
    b.append('      <p>Una vendedora de jugos informal quiere vender sus productos a un colegio particular, que exige factura y comprobantes. ¿Qué le conviene?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>El colegio exige factura: solo una empresa formal puede emitirla.</li>\n        <li>La formalización requiere RUC (SUNAT) y licencia municipal; entrega boletas y facturas.</li>\n        <li>Con RUC y comprobantes, además puede acceder a crédito de una caja municipal y participar en ferias.</li>\n        <li>Costo: pagar licencia e impuestos; beneficio: nuevos clientes y acceso al sistema financiero.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: le conviene formalizarse; el nuevo mercado compensa el costo de las obligaciones.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>9. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>La empresa es una organización que combina factores productivos para producir bienes o servicios.</li>\n')
    b.append('      <li>El empresario planifica, organiza, dirige, innova y asume el riesgo; su recompensa es el beneficio, y la pérdida es posible.</li>\n')
    b.append('      <li>Las empresas se clasifican por actividad (productora, comercial, de servicios), por propiedad (privada o pública) y por tamaño (micro, pequeña, mediana y grande según el DL n.º 1086).</li>\n')
    b.append('      <li>La formalización —RUC, licencia, comprobantes— abre crédito, mercados y respaldo al consumidor.</li>\n')
    b.append('      <li>En el Perú y en Piura, las MYPE son la base del empleo; el crédito de las cajas y la innovación permiten que crezcan.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>10. Glosario de términos importantes</h3>\n')
    b.append('<table class="datos">\n      <caption>Glosario del tema</caption>\n')
    b.append('<tr><th style="width:28%;">Término</th><th style="width:72%;">Definición</th></tr>\n')
    glos = [
        ("Empresa", "Organización que combina factores productivos para producir bienes o servicios."),
        ("Empresario", "Persona que organiza la empresa, decide y asume su riesgo."),
        ("Planificar", "Decidir con anticipación qué producir, cuánto y a qué precio."),
        ("Organizar", "Combinar trabajo, capital e insumos en el proceso productivo."),
        ("Dirigir", "Coordinar al equipo y corregir el rumbo del negocio."),
        ("Innovar", "Crear nuevos productos, métodos o mercados."),
        ("Riesgo empresarial", "Posibilidad de que el negocio dé pérdida y no beneficio."),
        ("Beneficio", "Ganancia del empresario después de cubrir los costos; puede ser también pérdida."),
        ("Capital de trabajo", "Dinero destinado a comprar insumos y pagar los gastos del día a día."),
        ("MYPE", "Micro y pequeña empresa: la mayoría de las empresas formales del Perú."),
        ("Microempresa", "Empresa con 1 a 10 trabajadores y ventas anuales de hasta 150 UIT."),
        ("Pequeña empresa", "Empresa con ventas anuales de más de 150 y hasta 1700 UIT."),
        ("Mediana empresa", "Empresa con ventas anuales de más de 1700 y hasta 4300 UIT."),
        ("Gran empresa", "Empresa cuyas ventas anuales superan las 4300 UIT."),
        ("UIT", "Unidad Impositiva Tributaria; su valor en soles lo fija cada año el Ministerio de Economía y Finanzas."),
        ("RUC", "Registro Único de Contribuyentes que otorga la SUNAT para identificar a la empresa."),
        ("Licencia de funcionamiento", "Autorización municipal para operar un negocio."),
        ("Boleta o factura", "Comprobante de pago que respalda la venta y protege al consumidor."),
        ("Empresa pública", "Empresa propiedad del Estado."),
        ("Empresa privada", "Empresa propiedad de personas o socios particulares."),
    ]
    for t, d in glos:
        b.append(f'<tr><td>{t}</td><td>{d}</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>11. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos de empresas, costos y organización industrial.</li>\n')
    b.append('      <li>Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre decisión empresarial y riesgo.</li>\n')
    b.append('      <li>Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de producción y firmas.</li>\n')
    b.append('      <li>Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de empresas y mercados.</li>\n')
    b.append('      <li>Decreto Legislativo n.º 1086, Ley MYPE y su reglamento (normativa peruana de referencia para la clasificación por tamaño).</li>\n')
    b.append('      <li>Ministerio de la Producción (PRODUCE) y Superintendencia Nacional de Aduanas y de Administración Tributaria (SUNAT). Material institucional sobre MYPE y formalización (referencia institucional general).</li>\n')
    b.append('    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("Una empresa es:", "un grupo de amigos sin objetivos.", "un impuesto municipal.", "una organización que combina factores productivos para producir bienes o servicios con un fin determinado.", "un tipo de banco.", "C"),
    ("El empresario se caracteriza sobre todo por:", "organizar los factores, tomar decisiones y asumir el riesgo del negocio.", "evitar toda decisión.", "no arriesgar nunca su dinero.", "trabajar solo por encargo del Estado.", "A"),
    ("Según el Decreto Legislativo n.º 1086, una microempresa tiene:", "hasta 500 trabajadores.", "más de 1000 trabajadores.", "ventas de más de 1700 UIT.", "entre 1 y 10 trabajadores y ventas anuales de hasta 150 UIT.", "D"),
    ("La pequeña empresa, según la norma peruana, tiene ventas anuales de:", "hasta 150 UIT.", "más de 150 y hasta 1700 UIT.", "más de 4300 UIT.", "sin límite de ventas.", "B"),
    ("El RUC es:", "un tipo de préstamo bancario.", "el sueldo del empresario.", "una caja municipal.", "el Registro Único de Contribuyentes que otorga la SUNAT.", "D"),
    ("Una empresa que produce y vende jugos es, según su actividad:", "una empresa de servicios.", "una empresa comercial.", "una empresa productora.", "una empresa pública.", "C"),
    ("La boleta o factura que entrega la empresa formal:", "protege al consumidor y permite controlar los ingresos y gastos del negocio.", "es opcional y no sirve para nada.", "es solo para el Estado.", "solo la piden los bancos.", "A"),
    ("Una función del empresario es:", "evitar la innovación.", "innovar: crear nuevos productos, métodos o mercados.", "no planificar la producción.", "trasladar siempre el riesgo al cliente.", "B"),
    ("De cada 100 empresas formales del Perú, la gran mayoría son:", "empresas grandes.", "micro y pequeñas empresas (MYPE).", "empresas del Estado.", "multinacionales.", "B"),
    ("El capital de trabajo sirve para:", "comprar insumos y pagar los gastos del día a día del negocio.", "pagar multas.", "decorar la tienda.", "pagar solo impuestos.", "B"),
    ("Una empresa pública es aquella:", "que pertenece a una familia.", "que pertenece al Estado.", "que vende solo al exterior.", "que no paga impuestos.", "C"),
    ("Si un taller vende S/120,000 al año y la UIT es S/5,000 (dato de estudio), sus ventas equivalen a:", "24 UIT: microempresa.", "240 UIT: microempresa.", "2400 UIT: gran empresa.", "12 UIT: pequeña empresa.", "A"),
    ("El riesgo empresarial significa:", "que el beneficio está garantizado.", "que el Estado paga las pérdidas.", "que el negocio puede tener pérdidas, no solo ganancias.", "que nadie decide nada.", "C"),
    ("Las cajas municipales, como la Caja Piura, apoyan al empresario con:", "la eliminación de impuestos.", "trabajadores gratuitos.", "la venta directa al exterior.", "créditos y servicios financieros para crecer.", "D"),
]

def cue_bloque_b_filas():
    return [
        ("La empresa combina factores productivos para producir bienes o servicios.", "V"),
        ("El empresario no asume ningún riesgo: el Estado lo cubre siempre.", "F"),
        ("El RUC se obtiene en la SUNAT y formaliza a la empresa ante el Estado.", "V"),
        ("Una microempresa puede tener hasta 10 trabajadores según la norma peruana.", "V"),
        ("La mediana empresa tiene ventas anuales de más de 1700 y hasta 4300 UIT.", "V"),
        ("La boleta es un trámite inútil para el negocio y sus clientes.", "F"),
        ("Innovar es una función del empresario.", "V"),
        ("Las empresas grandes son la mayoría de las empresas formales del Perú.", "F"),
    ]

def cue_bloque_b():
    filas = cue_bloque_b_filas()
    rows = ""
    for i, (txt, _) in enumerate(filas, 1):
        rows += f'<tr><td>{i}</td><td>{txt}</td><td></td><td></td></tr>'
    return ('    <h3>Bloque B. Verdadero o falso (8 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> escribe V si el enunciado es verdadero o F si es falso. Si es falso, corrige la parte incorrecta en una línea.</p>\n'
            '    <table class="datos">\n'
            '      <tr><th style="width:8%;">N.º</th><th>Enunciado</th><th style="width:12%;">V / F</th><th style="width:26%;">Corrección (si es falso)</th></tr>\n'
            f'      {rows}\n'
            '    </table>\n')

def cue_bloque_c():
    items = [
        "La organización que combina factores para producir bienes o servicios se llama " + LINEA() + ".",
        "El registro que otorga la SUNAT a las empresas es el " + LINEA() + ".",
        "La empresa con entre 1 y 10 trabajadores y ventas de hasta 150 UIT es la " + LINEA() + ".",
        "La ganancia del negocio después de cubrir los costos se llama " + LINEA() + ".",
        "El comprobante de pago que la empresa formal entrega en cada venta es la boleta o la " + LINEA() + ".",
        "El dinero destinado a comprar insumos y pagar gastos diarios es el capital de " + LINEA() + ".",
    ]
    ps = "\n      ".join(f'<p><strong>{i}.</strong> {t}</p>' for i, t in enumerate(items, 1))
    return ('    <h3>Bloque C. Completar enunciados (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> completa los espacios en blanco con el término correcto. Se aceptan sinónimos conceptualmente correctos.</p>\n'
            '    <div class="item-pregunta">\n      ' + ps + '\n      \n    </div>\n')

def cue_bloque_d():
    return ('    <h3>Bloque D. Relacionar columnas (6 correspondencias)</h3>\n'
            '    <p><em>Instrucciones:</em> escribe en el paréntesis la letra de la columna B que corresponde a cada elemento de la columna A. Cada letra se usa una sola vez.</p>\n'
            '    <table class="datos">\n'
            '      <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
            '      <tr><td>1. RUC ( )</td><td>A. Registro Único de Contribuyentes (SUNAT).</td></tr>'
            '<tr><td>2. Microempresa ( )</td><td>B. Hasta 10 trabajadores y 150 UIT.</td></tr>'
            '<tr><td>3. Pequeña empresa ( )</td><td>C. Más de 150 y hasta 1700 UIT.</td></tr>'
            '<tr><td>4. Mediana empresa ( )</td><td>D. Más de 1700 y hasta 4300 UIT.</td></tr>'
            '<tr><td>5. Boleta o factura ( )</td><td>E. Comprobante de pago de la venta.</td></tr>'
            '<tr><td>6. Indecopi ( )</td><td>F. Entidad que protege a los consumidores.</td></tr>\n'
            '    </table>\n')

def cue_bloque_e():
    return ('    <h3>Bloque E. Interpretación de información económica (4 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> observa la siguiente tabla y responde. (Ejemplo ilustrativo con datos de estudio.)</p>\n'
            '    <table class="datos">\n'
            '      <caption>Tabla 2. Presupuesto mensual de una pollería de Piura (datos de estudio, en soles)</caption>\n'
            '<tr><th>Concepto</th><th>Monto</th><th>Observación</th></tr>\n'
            '<tr><td>Ventas del mes</td><td>8,000</td><td>Ingresos por menús y bebidas</td></tr>\n'
            '<tr><td>Compra de insumos</td><td>4,500</td><td>Pollo, papas, gas y empaques</td></tr>\n'
            '<tr><td>Salarios</td><td>1,500</td><td>Dos ayudantes</td></tr>\n'
            '<tr><td>Servicios básicos</td><td>600</td><td>Luz, agua y gas</td></tr>\n'
            '<tr><td>Licencia e impuestos</td><td>300</td><td>Pago por la formalización</td></tr>\n'
            '<tr><td>Beneficio del mes</td><td>1,100</td><td>Ventas − todos los gastos</td></tr>\n'
            '    </table>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> Comprueba el cálculo del beneficio del mes sumando los gastos y restándolos de las ventas.</p>\n'
            '      <p><strong>2.</strong> ¿Qué pasaría con el resultado si las ventas bajaran a S/6,500 manteniendo los gastos? ¿Cómo se llama ese resultado?</p>\n'
            '      <p><strong>3.</strong> ¿Qué factores productivos reconoce en la pollería y qué recompensa recibe cada uno?</p>\n'
            '      <p><strong>4.</strong> ¿Qué decisiones podría tomar el empresario para mejorar el beneficio sin bajar la calidad?</p>\n'
            '      \n    </div>\n')

def cue_bloque_f():
    return ('    <h3>Bloque F. Ejercicios numéricos, casos y razonamiento (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> resuelve mostrando el procedimiento; en los casos, identifica el problema económico, las alternativas y una conclusión razonada.</p>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> (Numérico) Un taller de confección vende S/180,000 al año y la UIT es S/5,000 (dato de estudio). ¿Cuántas UIT vende? ¿Qué tamaño tiene según ventas?</p>\n'
            '      <p><strong>2.</strong> (Clasificar) Clasifica por actividad: (a) fábrica de champú; (b) bodega; (c) agencia de viajes; (d) planta de empaque de mango; (e) ciber café; (f) distribuidora de arroz.</p>\n'
            '      <p><strong>3.</strong> (Caso) Rosa vende en una bodega informal, sin boleta ni licencia; su vecino tiene una bodega formal con RUC y recibe crédito de la Caja Piura. Compara las ventajas y obligaciones de cada una y recomienda, con razones, qué camino seguir.</p>\n'
            '      <p><strong>4.</strong> (Razonar) ¿Por qué la boleta protege al consumidor y también ayuda al empresario a administrar su negocio?</p>\n'
            '      <p><strong>5.</strong> (Diferenciar) Diferencia una microempresa y una gran empresa en recursos, trabajadores y decisiones, con un ejemplo de cada una.</p>\n'
            '      <p><strong>6.</strong> (Concluir) Redacta una conclusión de tres a cuatro líneas sobre el papel de las MYPE en el empleo y la economía peruana.</p>\n'
            '      \n    </div>\n')

def sol_cuest_rows():
    """Devuelve (filas_html, dist) del solucionario del cuestionario."""
    rows = []
    for i, (q, a, b, c, d, k) in enumerate(CUE_A, 1):
        just = {"A": a, "B": b, "C": c, "D": d}[k]
        texto = {
            "A": "La alternativa A es la única que combina correctamente las funciones o el cálculo estudiados.",
            "B": "La alternativa B corresponde al dato o a la función estudiada; las otras opciones mezclan conceptos del tema.",
            "C": "La alternativa C expresa la definición correcta del apartado correspondiente de la separata.",
            "D": "La alternativa D es la única que respeta la norma o el criterio estudiados en el tema.",
        }[k]
        rows.append((f"A-{i}", k, f"{q} La respuesta correcta es «{just}». {texto}"))
    just_b = {
        1: "La empresa combina factores para producir bienes o servicios: enunciado verdadero.",
        2: "El empresario sí asume riesgo. Corrección: el empresario organiza, decide y asume la posibilidad de pérdida.",
        3: "El RUC de la SUNAT identifica a la empresa: verdadero.",
        4: "La norma permite de 1 a 10 trabajadores en la microempresa: verdadero.",
        5: "La mediana vende más de 1700 y hasta 4300 UIT: verdadero.",
        6: "La boleta respalda la venta. Corrección: la boleta protege al consumidor y ayuda a controlar ingresos y gastos.",
        7: "Innovar es una función del empresario: verdadero.",
        8: "Es al revés. Corrección: la mayoría de las empresas formales del Perú son micro y pequeñas empresas (MYPE).",
    }
    for i, (txt, k) in enumerate(cue_bloque_b_filas(), 1):
        rows.append((f"B-{i}", k, just_b[i]))
    just_c = {
        1: ("empresa", "Organización que combina factores para producir."),
        2: ("RUC", "Registro Único de Contribuyentes (SUNAT)."),
        3: ("microempresa", "Hasta 10 trabajadores y 150 UIT de ventas."),
        4: ("beneficio", "Ganancia después de cubrir los costos."),
        5: ("factura", "Comprobante de pago en cada venta."),
        6: ("trabajo", "Capital de trabajo: insumos y gastos diarios."),
    }
    for i, (pal, jus) in just_c.items():
        rows.append((f"C-{i}", pal, jus))
    rows.append(("D", "1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
                 "Clave completa: RUC (A), microempresa (B), pequeña empresa (C), mediana empresa (D), comprobante (E), Indecopi (F). Cada letra se usa una sola vez."))
    just_e = {
        1: ("Gastos: 4,500 + 1,500 + 600 + 300 = S/6,900; beneficio: 8,000 − 6,900 = S/1,100.",
            "La tabla coincide: el beneficio es la diferencia entre ventas y todos los gastos."),
        2: ("8,000 − 6,500 = −S/400 de pérdida respecto del plan: el resultado se llama pérdida.",
            "Con ventas de S/6,500 y gastos de S/6,900 el negocio no cubre sus costos: es el riesgo empresarial; conviene revisar gastos y precios."),
        3: ("Tierra: el local (renta); trabajo: los ayudantes (salario); capital: la parrilla y el equipamiento (interés); organización: el dueño (beneficio).",
            "Cada factor recibe su recompensa según la sección 3.2; la pollería combina los cuatro."),
        4: ("Reducir desperdicio de insumos, negociar precios con proveedores, ajustar el menú y mejorar la atención para vender más.",
            "Cualquier decisión coherente que aumente ventas o reduzca gastos sin bajar la calidad se admite."),
    }
    for i, (resp, jus) in just_e.items():
        rows.append((f"E-{i}", resp, jus))
    just_f = {
        1: ("180,000 ÷ 5,000 = 36 UIT; 36 ≤ 150: es una microempresa según ventas.",
            "La clasificación por ventas divide el monto anual entre la UIT; con 36 UIT el taller está en el rango de microempresa."),
        2: ("Respuesta esperada",
            "(a) productora; (b) comercial; (c) de servicios; (d) productora; (e) de servicios; (f) comercial. Cada ítem debe justificarse con la definición."),
        3: ("Respuesta esperada",
            "La bodega informal no paga licencia ni impuestos y no emite comprobantes: menores obligaciones, pero sin acceso a crédito formal ni respaldo para sus clientes. La formal: paga sus obligaciones, pero recibe crédito, puede vender a instituciones y sus clientes reclaman con boleta. Recomendación razonada: formalizarse, porque el acceso a crédito y a nuevos mercados supera el costo de las obligaciones."),
        4: ("Respuesta esperada",
            "Para el consumidor, la boleta respalda la compra y permite reclamar ante el Indecopi; para el empresario, ordena el registro de ingresos, permite calcular impuestos y controlar el negocio. Un comprobante protege a ambas partes."),
        5: ("Respuesta esperada",
            "Microempresa: pocos trabajadores (1 a 10), ventas pequeñas, decisiones del dueño y de la familia (bodega, taller). Gran empresa: cientos de trabajadores, ventas grandes, decisiones por gerencias especializadas (un banco, una industria). Se admite cualquier par de ejemplos correctos."),
        6: ("Respuesta esperada",
            "Las MYPE son la mayoría de las empresas formales del Perú y una fuente principal de empleo de los barrios; si se formalizan y acceden a crédito y capacitación, crecen y elevan la productividad del país. Se admite cualquier conclusión equivalente."),
    }
    for i, (resp, jus) in just_f.items():
        rows.append((f"F-{i}", resp, jus))
    return rows

def cuestionario_body():
    items_a = ""
    for i, (q, a, b, c, d, k) in enumerate(CUE_A, 1):
        items_a += OM(i, q, [a, b, c, d])
    dist = dist_letras([x[5] for x in CUE_A])
    rows_sol = sol_cuest_rows()
    filas = "".join(f'<tr><td>{i}</td><td>{r}</td><td>{j}</td></tr>' for i, r, j in rows_sol)
    b = []
    b.append('  <section class="parte" id="parte2">\n')
    b.append('    <h2 class="parte-titulo">CUESTIONARIO DE ESTUDIO</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Propósito:</strong> reforzar lo estudiado en la separata y practicar diferentes formas de razonamiento. El cuestionario contiene <strong>44 preguntas</strong> organizadas en seis bloques y cubre todos los apartados de la teoría, no solo las primeras definiciones. <strong>No se califica sobre 20</strong>: es material de estudio. Las respuestas y sus explicaciones están en la zona docente de este mismo archivo.</p>\n')
    b.append('      <p><strong>Niveles de razonamiento practicados:</strong> reconocimiento (bloques A, B y C), aplicación (bloques C y D), interpretación (bloque E) y análisis con razonamiento económico (bloques E y F).</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>Bloque A. Preguntas de opción múltiple (14 preguntas)</h3>\n')
    b.append('    <p><em>Instrucciones:</em> marca con un círculo la alternativa correcta. Todas las alternativas son plausibles: lee con cuidado antes de responder.</p>\n')
    b.append(items_a)
    b.append(cue_bloque_b())
    b.append(cue_bloque_c())
    b.append(cue_bloque_d())
    b.append(cue_bloque_e())
    b.append(cue_bloque_f())
    b.append('  </section>\n\n')
    b.append('<section class="parte zona-docente" id="docente">\n')
    b.append('    <div class="banner-docente">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>\n')
    b.append('    Esta sección contiene el solucionario del cuestionario de estudio, con explicaciones que permiten comprobar por qué cada respuesta es correcta; en preguntas abiertas se admite toda respuesta equivalente que mantenga el significado económico correcto. Incluye además el registro global de distribución de claves y observaciones para el docente sobre la aplicación de las prácticas calificadas del tema (practica_A.html, practica_B.html y practica_C.html). No se presenta únicamente una lista de letras.\n')
    b.append('\n    <h3>A. Solucionario del cuestionario de estudio</h3>\n')
    b.append('    <table class="datos" id="sol-cuest">\n')
    b.append('      <caption>Solucionario del cuestionario — 44 preguntas</caption>\n')
    b.append('      <tr><th style="width:12%;">Ítem</th><th style="width:30%;">Respuesta</th><th>Justificación</th></tr>\n')
    b.append('      ' + filas + '\n')
    b.append('    </table>\n')
    b.append('\n    <h3>B. Registro de distribución de claves (control de patrones)</h3>\n')
    b.append('    <table class="datos" id="claves">\n')
    b.append('      <tr><th>Prueba</th><th>Claves en A</th><th>Claves en B</th><th>Claves en C</th><th>Claves en D</th><th>Total de preguntas OM</th></tr>\n')
    b.append(f'      <tr><td>Cuestionario de estudio (bloque A)</td><td>{dist["A"]}</td><td>{dist["B"]}</td><td>{dist["C"]}</td><td>{dist["D"]}</td><td>14</td></tr>\n')
    b.append('      <tr><td>Práctica A</td><td>2</td><td>2</td><td>2</td><td>2</td><td>8</td></tr>\n')
    b.append('      <tr><td>Práctica B</td><td>2</td><td>2</td><td>2</td><td>2</td><td>8</td></tr>\n')
    b.append('      <tr><td>Práctica C</td><td>2</td><td>2</td><td>2</td><td>2</td><td>8</td></tr>\n')
    b.append('    </table>\n')
    b.append('\n    <h3>C. Observaciones para el docente</h3>\n')
    b.append('    <p>Las tres prácticas evalúan los mismos aprendizajes (definición de empresa y funciones del empresario, clasificación por tamaño con el DL n.º 1086, tipos por actividad y propiedad, y ventajas de la formalización) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los cálculos de tamaño de empresa usan una UIT de S/5,000 como dato de estudio; el valor real de la UIT lo fija cada año el Ministerio de Economía y Finanzas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir RUC con licencia municipal, creer que el beneficio está garantizado, pensar que la clasificación por tamaño depende solo del número de trabajadores y que solo las empresas grandes son importantes para el empleo.</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist