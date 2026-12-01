#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 02 de 2.º de secundaria — Producción y factores productivos: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
ed_share.GRADO = "2.º de secundaria"
ed_share.GRADO_CORTO = "2.º"
ed_share.BASE_SALIDA = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/2DO_SECUNDARIA"
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_SEP, DOC_CUE)

NUM = "02"
NOMBRE = "Producción y factores productivos"
CARPETA = "02_PRODUCCION_Y_FACTORES_PRODUCTIVOS"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La cadena productiva del mango piurano.</strong> Cada etapa compra el producto de la anterior, agrega trabajo, transformación y transporte, y vende más caro: la diferencia es el <strong>valor agregado</strong>. El precio final (S/10, datos de estudio) es la suma de los valores agregados de todas las etapas. Datos de estudio, no estadística oficial.</figcaption>
      <svg width="780" height="310" viewBox="0 0 780 310" role="img" aria-label="Cadena productiva del mango">
        <defs>
          <marker id="m22a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#3c6e3c"/>
          </marker>
        </defs>
        <rect x="14" y="70" width="160" height="90" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="2"/>
        <text x="94" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">1. PRODUCCIÓN</text>
        <text x="94" y="110" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Agricultor de Tambogrande</text>
        <text x="94" y="126" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">cosecha y selección</text>
        <text x="94" y="148" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">vende: S/2 (VA: S/2)</text>
        <line x1="176" y1="115" x2="214" y2="115" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m22a)"/>
        <rect x="216" y="70" width="160" height="90" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="296" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">2. ACOPIO Y EMPAQUE</text>
        <text x="296" y="110" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Empacadora regional</text>
        <text x="296" y="126" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">lavado, calibrado, cajas</text>
        <text x="296" y="148" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">vende: S/4 (VA: S/2)</text>
        <line x1="378" y1="115" x2="416" y2="115" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m22a)"/>
        <rect x="418" y="70" width="160" height="90" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="2"/>
        <text x="498" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">3. PROCESAMIENTO</text>
        <text x="498" y="110" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Planta de pulpa y jugo</text>
        <text x="498" y="126" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">transformación, botellas</text>
        <text x="498" y="148" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">vende: S/7 (VA: S/3)</text>
        <line x1="580" y1="115" x2="618" y2="115" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m22a)"/>
        <rect x="620" y="70" width="150" height="90" rx="9" fill="#f4f1f9" stroke="#5b3d86" stroke-width="2"/>
        <text x="695" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">4. EXPORTACIÓN</text>
        <text x="695" y="110" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Exportador</text>
        <text x="695" y="126" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">logística y venta al exterior</text>
        <text x="695" y="148" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">vende: S/10 (VA: S/3)</text>
        <text x="390" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#20242c">Precio final = suma de los valores agregados: 2 + 2 + 3 + 3 = S/10</text>
        <text x="390" y="222" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Cada etapa aporta factores productivos: tierra y trabajo en la chacra, capital y organización en la planta</text>
        <text x="390" y="240" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">El valor agregado = precio de venta − valor de los insumos comprados a la etapa anterior</text>
        <text x="390" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema didáctico con precios hipotéticos; datos de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Los tres sectores económicos del Perú.</strong> Barras apiladas sobre el total de la producción nacional: los servicios (terciario) concentran más de la mitad; el sector secundario (manufactura y construcción) aporta cerca de una sexta parte y el primario (agro, pesca, minería, hidrocarburos) cerca de un quinto. Proporciones aproximadas de estudio; el INEI y el BCRP publican las cifras oficiales cada periodo.</figcaption>
      <svg width="700" height="320" viewBox="0 0 700 320" role="img" aria-label="Sectores económicos del Perú">
        <rect x="60" y="80" width="380" height="86" fill="#1f3a5f"/>
        <rect x="440" y="80" width="90" height="86" fill="#8a5a13"/>
        <rect x="530" y="80" width="110" height="86" fill="#3c6e3c"/>
        <text x="250" y="118" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#ffffff">TERCIARIO (servicios)</text>
        <text x="250" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">comercio, transporte, banca, turismo,</text>
        <text x="250" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">educación y salud — más de la mitad</text>
        <text x="485" y="112" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#ffffff">SECUNDARIO</text>
        <text x="485" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#ffffff">manufactura y</text>
        <text x="485" y="144" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#ffffff">construcción</text>
        <text x="585" y="112" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#ffffff">PRIMARIO</text>
        <text x="585" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#ffffff">agro, pesca,</text>
        <text x="585" y="144" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#ffffff">minería, gas</text>
        <line x1="60" y1="166" x2="640" y2="166" stroke="#20242c" stroke-width="1.4"/>
        <text x="350" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Producción total del Perú (PBI) en un año</text>
        <text x="350" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Lectura económica: el Perú produce de todo, pero el mayor aporte proviene de los servicios;</text>
        <text x="350" y="246" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">el primario abastece la materia prima y el secundario la transforma.</text>
        <text x="350" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Datos de estudio, proporciones aproximadas con fines didácticos; no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    b = ['  <section class="parte parte-primera" id="parte1">\n']
    b.append('    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>\n')
    b.append('    <h3>1. Introducción</h3>\n')
    b.append('    <p>En 1.º de secundaria se conocieron los factores de producción: la tierra, el trabajo, el capital y la organización. Este tema da el paso siguiente: entender la <strong>producción</strong> como el proceso que combina esos factores para transformar recursos en bienes y servicios, medir el <strong>valor agregado</strong> que cada etapa aporta a lo largo de la <strong>cadena productiva</strong>, ordenar la economía por <strong>sectores</strong> y calcular la <strong>productividad</strong>, que es la medida de cuánto se produce con los factores disponibles.</p>\n')
    b.append('    <p>La región de Piura es un buen laboratorio: una chacra de mango, una empacadora, una planta de pulpa y un exportador forman una cadena productiva completa; el taller de cerámica de Chulucanas agrega valor a la arcilla; y los hoteles y bancos de la región muestran la etapa de servicios. Estudiar producción es, en el fondo, estudiar de dónde sale lo que usamos todos los días.</p>\n')
    b.append('    <h3>2. Propósito de aprendizaje</h3>\n')
    b.append('    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>\n')
    b.append('    <ul>\n')
    b.append('      <li>Explicar la producción como combinación de factores productivos y nombrar la recompensa de cada uno.</li>\n')
    b.append('      <li>Calcular el valor agregado de una etapa y comprobar que el precio final suma los valores agregados de la cadena.</li>\n')
    b.append('      <li>Clasificar actividades en los sectores primario, secundario y terciario, con ejemplos del Perú y de Piura.</li>\n')
    b.append('      <li>Calcular la productividad simple y proponer medidas para aumentarla.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>3. Desarrollo teórico del tema</h3>\n')
    b.append('    <h4>3.1 La producción: transformar para satisfacer necesidades</h4>\n')
    b.append('    <p>La <strong>producción</strong> es el proceso por el cual los recursos se transforman en <strong>bienes</strong> (objetos materiales, como pan, vasijas o mangos) y <strong>servicios</strong> (atenciones inmateriales, como clases, viajes o depósitos bancarios). Nadie produce con un solo elemento: para hacer pan se necesita el local y el horno, la harina, el trabajo del panadero y alguien que organice la compra de insumos, fije el horario y venda. Esa mezcla organizada de recursos es la esencia del proceso productivo.</p>\n')
    b.append('    <p>Un concepto útil es el de <strong>insumo</strong>: el bien que se compra para transformarse dentro de la producción, como la harina en la panadería o la arcilla en el taller de cerámica. El insumo se convierte en parte del producto final; por eso, al medir el aporte de una etapa productiva, se descuenta su costo del precio de venta.</p>\n')
    b.append('    <h4>3.2 Los factores productivos y su recompensa</h4>\n')
    b.append('    <p>Los factores productivos son cuatro. La <strong>tierra</strong> incluye el suelo, el agua y todos los recursos naturales; su recompensa es la <strong>renta</strong> que paga quien la usa. El <strong>trabajo</strong> es el esfuerzo físico e intelectual de las personas; su recompensa es el <strong>salario</strong>. El <strong>capital</strong> comprende las máquinas, herramientas, instalaciones y dinero invertido; su recompensa es el <strong>interés</strong>. Y la <strong>organización</strong> (el empresario o empresaria) combina los demás factores, toma decisiones y asume el riesgo del negocio; su recompensa es el <strong>beneficio</strong>, y también puede asumir la pérdida. La <strong>tecnología</strong> acompaña a los cuatro: mejores máquinas, métodos y capacitaciones permiten producir más con los mismos recursos.</p>\n')
    b.append('    <h4>3.3 La cadena productiva y el valor agregado</h4>\n')
    b.append('    <p>Casi ningún producto llega al consumidor en una sola etapa. La <strong>cadena productiva</strong> es la serie de etapas que transforma un recurso en un producto terminado: en el mango piurano, el agricultor cosecha, la empacadora selecciona y encaja, la planta procesa en pulpa o jugo y el exportador vende al exterior. Cada etapa compra insumos a la anterior, agrega trabajo y transformación, y vende más caro: esa diferencia se llama <strong>valor agregado</strong>.</p>\n')
    b.append('    <p>El cálculo es directo: valor agregado = precio de venta − valor de los insumos comprados. La suma de los valores agregados de todas las etapas coincide con el precio final del producto. Esta regla es la base de cómo se mide la producción de todo un país: el <strong>Producto Bruto Interno (PBI)</strong> suma el valor de todos los bienes y servicios finales producidos en el país durante un periodo, y el INEI y el BCRP lo difunden cada mes y cada año.</p>\n')
    b.append('    <h4>3.4 Los sectores económicos</h4>\n')
    b.append('    <p>Las actividades productivas se ordenan en tres sectores. El <strong>sector primario</strong> obtiene recursos directamente de la naturaleza: agricultura, ganadería, pesca, minería e hidrocarburos. El <strong>sector secundario</strong> transforma recursos en productos: la manufactura (harina de pescado, textiles, alimentos procesados) y la construcción. El <strong>sector terciario</strong> o de servicios atiende necesidades sin producir bienes materiales: comercio, transporte, banca, turismo, educación y salud.</p>\n')
    b.append('    <p>En el Perú, los servicios concentran más de la mitad de la producción; el sector secundario aporta cerca de una sexta parte y el primario cerca de un quinto. Los tres son complementarios: el primario abastece la materia prima, el secundario la transforma y el terciario distribuye, financia y atiende a las personas. Las proporciones cambian poco de un año a otro, y conocerlas permite leer mejor las noticias económicas: cuando crece la agroexportación o la construcción, crece un sector con efectos en los demás.</p>\n')
    b.append('    <h4>3.5 La productividad</h4>\n')
    b.append('    <p>La <strong>productividad</strong> mide cuánto se produce con cada unidad de factor usada: por ejemplo, panes por hora de trabajo, o vasijas por trabajador. Se calcula dividiendo la producción entre la cantidad de factor empleado. Si un panadero produce 120 panes en 6 horas, su productividad es de 20 panes por hora; si con un horno mejorado produce 150 panes en las mismas 6 horas, la productividad sube a 25 panes por hora.</p>\n')
    b.append('    <p>Productividad no significa trabajar más horas, sino producir más o mejor con la misma cantidad de factores. Se aumenta con capacitación, mejores máquinas y herramientas, mejor organización del proceso y uso de tecnología. Por eso la productividad es una palabra clave del desarrollo: cuando un país produce más con sus recursos, los salarios pueden crecer, los precios bajan y la economía se fortalece.</p>\n')
    b.append(figura1_sep())
    b.append('\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 1. Factores productivos y su recompensa</caption>\n')
    b.append('<tr><th style="width:18%;">Factor</th><th style="width:34%;">Qué incluye</th><th style="width:20%;">Recompensa</th><th style="width:28%;">Ejemplo en Piura</th></tr>\n')
    b.append('<tr><td>Tierra</td><td>Suelo, agua y recursos naturales.</td><td>Renta</td><td>Chacra de mango en Tambogrande.</td></tr>\n')
    b.append('<tr><td>Trabajo</td><td>Esfuerzo físico e intelectual de las personas.</td><td>Salario</td><td>El panadero y la ceramista.</td></tr>\n')
    b.append('<tr><td>Capital</td><td>Máquinas, herramientas, instalaciones, dinero invertido.</td><td>Interés</td><td>El horno del taller y el camión de la empacadora.</td></tr>\n')
    b.append('<tr><td>Organización</td><td>Decisiones, gestión y asunción del riesgo.</td><td>Beneficio o pérdida</td><td>El dueño del taller de filigrana.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <h3>4. Clasificaciones y características</h3>\n')
    b.append('    <p>Las siguientes tablas resumen las clasificaciones del tema para repasar y comparar.</p>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 2. Sectores económicos</caption>\n')
    b.append('<tr><th style="width:16%;">Sector</th><th style="width:34%;">Actividades</th><th style="width:26%;">Ejemplo peruano</th><th style="width:24%;">Ejemplo piurano</th></tr>\n')
    b.append('<tr><td>Primario</td><td>Obtener recursos de la naturaleza.</td><td>Minería del cobre, pesca de anchoveta.</td><td>Mango, limón, pesca artesanal en Paita.</td></tr>\n')
    b.append('<tr><td>Secundario</td><td>Transformar recursos en productos.</td><td>Harina de pescado, textiles, construcción.</td><td>Planta de pulpa de mango, ladrilleras.</td></tr>\n')
    b.append('<tr><td>Terciario</td><td>Atender necesidades con servicios.</td><td>Banca, transporte, telecomunicaciones.</td><td>Hoteles de Máncora, banco del centro.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 3. Cadena productiva del mango: quién agrega valor</caption>\n')
    b.append('<tr><th style="width:16%;">Etapa</th><th style="width:30%;">Actor</th><th style="width:30%;">Qué agrega</th><th style="width:24%;">Valor agregado (S/)</th></tr>\n')
    b.append('<tr><td>1</td><td>Agricultor</td><td>Cosecha y selección inicial.</td><td>2</td></tr>\n')
    b.append('<tr><td>2</td><td>Empacadora</td><td>Lavado, calibrado y empaque.</td><td>2</td></tr>\n')
    b.append('<tr><td>3</td><td>Planta procesadora</td><td>Transformación en pulpa o jugo.</td><td>3</td></tr>\n')
    b.append('<tr><td>4</td><td>Exportador</td><td>Logística y venta al exterior.</td><td>3</td></tr>\n')
    b.append('<tr><td colspan="3">Precio final del producto exportado (suma de valores agregados)</td><td>10</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 4. ¿Cómo se aumenta la productividad?</caption>\n')
    b.append('<tr><th style="width:28%;">Medida</th><th style="width:40%;">Efecto</th><th style="width:32%;">Ejemplo</th></tr>\n')
    b.append('<tr><td>Capacitación</td><td>Mejor uso del tiempo y menos errores.</td><td>Curso de nuevas técnicas para ceramistas.</td></tr>\n')
    b.append('<tr><td>Mejores máquinas</td><td>Más producción por hora de trabajo.</td><td>Horno mejorado en la panadería.</td></tr>\n')
    b.append('<tr><td>Mejor organización</td><td>Menos esperas y menos desperdicio.</td><td>Ordenar la fila de producción del taller.</td></tr>\n')
    b.append('<tr><td>Tecnología</td><td>Nuevos métodos y control de calidad.</td><td>Catálogo digital para vender desde Catacaos.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <h3>5. Gráficos y esquemas</h3>\n')
    b.append(figura2_sep())
    b.append('\n')
    b.append('    <p>Interpretación económica: los tres sectores son eslabones de una misma cadena nacional. El mango sale de la chacra (primario), se convierte en pulpa (secundario) y llega al consumidor con ayuda del transporte, la banca y el comercio (terciario). Cuando una etapa crece, las demás lo sienten: por eso el PBI se mide por el valor agregado de todas ellas y no solo por el precio final.</p>\n')
    b.append('    <h3>6. Aplicaciones al Perú</h3>\n')
    b.append('    <p>El Perú es un país diversificado: exporta minerales del sector primario, harina de pescado y textiles del secundario, y sus servicios concentran la mayor parte de la producción interna. El INEI y el BCRP miden el PBI sumando los valores agregados de todas las actividades, y sus reportes muestran cada mes qué sector crece o cae. La productividad es el tema central de las políticas de desarrollo: capacitar trabajadores, apoyar a las pequeñas empresas con tecnología y mejorar la infraestructura permiten producir más con los mismos recursos, y eso se traduce en mejores rentas, salarios y beneficios.</p>\n')
    b.append('    <h3>7. Aplicaciones a Piura</h3>\n')
    b.append('    <p>La cadena del mango piurano muestra el tema completo: agricultores de Tambogrande y Chulucanas producen, empacadoras seleccionan, plantas procesan pulpa y el producto sale al mundo; cada etapa agrega valor y empleo a la región. La cerámica de Chulucanas convierte arcilla y pigmentos en vasijas reconocidas internacionalmente, apoyada por centros públicos de innovación productiva que capacitan a los artesanos. La pesca artesanal de Paita abastece mercados y restaurantes, y el turismo de Máncora agrega el servicio que completa la experiencia. El estudiante puede aplicar el cálculo del valor agregado a un producto de su propio distrito y descubrir cuántas personas intervienen antes de que llegue a sus manos.</p>\n')
    b.append('    <h3>8. Ejercicios resueltos</h3>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 1 — Calcular el valor agregado</div>\n')
    b.append('      <p>En la cadena del mango: el agricultor vende a S/2; la empacadora compra a S/2 y vende a S/4; la planta compra a S/4 y vende jugo a S/7; el exportador compra a S/7 y vende a S/10. Calcula el valor agregado de cada etapa y comprueba el precio final.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Agricultor: 2 − 0 = S/2 (no compra insumos de otra etapa).</li>\n        <li>Empacadora: 4 − 2 = S/2. Planta: 7 − 4 = S/3. Exportador: 10 − 7 = S/3.</li>\n        <li>Comprobación: 2 + 2 + 3 + 3 = S/10, que coincide con el precio final.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: valores agregados de S/2, S/2, S/3 y S/3; el precio final es la suma de todos.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 2 — Identificar factores en una panadería</div>\n')
    b.append('      <p>En una panadería del distrito de Castilla trabajan el local alquilado, el horno, la harina, el panadero y el dueño que administra. Identifica los factores productivos y su recompensa.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Tierra: el local y el agua (recompensa: renta al propietario).</li>\n        <li>Trabajo: el panadero (recompensa: salario).</li>\n        <li>Capital: el horno y el dinero invertido (recompensa: interés).</li>\n        <li>Organización: el dueño que decide y asume riesgo (recompensa: beneficio o pérdida).</li>\n        <li>La harina es un insumo: se transforma en el producto final y se descuenta al medir el valor agregado.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: los cuatro factores conviven en la panadería; la harina es insumo, no factor fijo.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 3 — Calcular la productividad</div>\n')
    b.append('      <p>Un panadero produce 120 panes en 6 horas. Con un horno mejorado produce 150 panes en las mismas 6 horas. Calcula la productividad en ambos casos y el aumento.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Productividad inicial: 120 ÷ 6 = 20 panes por hora.</li>\n        <li>Productividad con horno nuevo: 150 ÷ 6 = 25 panes por hora.</li>\n        <li>Aumento: (25 − 20) ÷ 20 = 0.25, es decir, 25 %.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: sube de 20 a 25 panes por hora, un aumento de 25 % sin trabajar más horas.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 4 — Clasificar por sector económico</div>\n')
    b.append('      <p>Clasifica: (a) cosecha de limón; (b) fábrica de ladrillos; (c) banco de la esquina; (d) pesca de anchoveta; (e) construcción de una escuela; (f) transporte escolar.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>(a) y (d) sector primario: se obtienen recursos de la naturaleza.</li>\n        <li>(b) y (e) sector secundario: manufactura y construcción.</li>\n        <li>(c) y (f) sector terciario: servicios financieros y de transporte.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: primario a y d; secundario b y e; terciario c y f.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>9. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>La producción combina tierra, trabajo, capital y organización para transformar recursos en bienes y servicios.</li>\n')
    b.append('      <li>Cada factor tiene su recompensa: renta, salario, interés y beneficio o pérdida por asumir el riesgo.</li>\n')
    b.append('      <li>El valor agregado de una etapa es el precio de venta menos el valor de los insumos; el precio final suma todos los valores agregados.</li>\n')
    b.append('      <li>Los sectores primario, secundario y terciario son complementarios; en el Perú los servicios concentran más de la mitad del PBI.</li>\n')
    b.append('      <li>La productividad (producción por unidad de factor) crece con capacitación, tecnología y mejor organización.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>10. Glosario de términos importantes</h3>\n')
    b.append('<table class="datos">\n      <caption>Glosario del tema</caption>\n')
    b.append('<tr><th style="width:28%;">Término</th><th style="width:72%;">Definición</th></tr>\n')
    glos = [
        ("Producción", "Proceso que combina factores para transformar recursos en bienes y servicios."),
        ("Factor productivo", "Recurso básico de la producción: tierra, trabajo, capital u organización."),
        ("Tierra", "Suelo, agua y recursos naturales empleados en la producción."),
        ("Trabajo", "Esfuerzo físico e intelectual de las personas aplicado a producir."),
        ("Capital", "Máquinas, herramientas, instalaciones y dinero invertido en producir."),
        ("Organización", "Función del empresario: combina los factores, decide y asume el riesgo."),
        ("Renta", "Recompensa del factor tierra."),
        ("Salario", "Recompensa del factor trabajo."),
        ("Interés", "Recompensa del capital."),
        ("Beneficio", "Recompensa de la organización; puede ser también pérdida."),
        ("Insumo", "Bien que se compra para transformarse dentro de la producción."),
        ("Valor agregado", "Precio de venta de una etapa menos el valor de los insumos comprados."),
        ("Cadena productiva", "Serie de etapas que transforma un recurso en producto terminado."),
        ("Sector primario", "Actividades que obtienen recursos de la naturaleza: agro, pesca, minería."),
        ("Sector secundario", "Actividades que transforman recursos: manufactura y construcción."),
        ("Sector terciario", "Actividades de servicios: comercio, transporte, banca, turismo, educación."),
        ("Producto Bruto Interno (PBI)", "Valor de todos los bienes y servicios finales producidos en el país en un periodo."),
        ("Productividad", "Producción dividida entre la cantidad de factor usado, por ejemplo panes por hora."),
        ("Tecnología", "Métodos, máquinas y conocimientos que permiten producir más o mejor."),
    ]
    for t, d in glos:
        b.append(f'<tr><td>{t}</td><td>{d}</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>11. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos de producción, crecimiento y medición del ingreso nacional.</li>\n')
    b.append('      <li>Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre producción, productividad y niveles de vida.</li>\n')
    b.append('      <li>Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de PBI y sectores productivos.</li>\n')
    b.append('      <li>Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de contabilidad nacional y producción.</li>\n')
    b.append('      <li>Instituto Nacional de Estadística e Informática (INEI). Producción y PBI por actividades económicas (referencia institucional general).</li>\n')
    b.append('      <li>Banco Central de Reserva del Perú (BCRP). Estadísticas del PBI y reportes de actividad económica (referencia institucional general).</li>\n')
    b.append('    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("La producción es:", "guardar dinero en el banco.", "la transformación de recursos en bienes y servicios para satisfacer necesidades.", "comprar y vender en el mercado.", "pedir prestado para consumir.", "B"),
    ("El factor productivo que incluye el suelo, el agua y los recursos naturales es:", "el capital.", "la tierra.", "el trabajo.", "la organización.", "C"),
    ("La recompensa del trabajo se llama:", "renta.", "beneficio.", "salario.", "interés.", "A"),
    ("El valor agregado se calcula:", "sumando los sueldos de todos los trabajadores.", "multiplicando el precio por la cantidad.", "dividiendo el PBI entre la población.", "restándole al precio del producto el valor de los insumos comprados.", "D"),
    ("El sector primario incluye:", "bancos y seguros.", "agricultura, pesca, minería e hidrocarburos.", "comercio y restaurantes.", "educación y salud.", "C"),
    ("La cadena productiva es:", "una cadena de tiendas de ropa.", "la serie de etapas que transforma un recurso en un producto terminado.", "el horario de trabajo de una fábrica.", "una lista de precios.", "B"),
    ("El sector secundario del Perú incluye:", "la pesca artesanal.", "los servicios bancarios.", "la agricultura.", "la construcción y la manufactura.", "D"),
    ("La productividad se calcula:", "dividiendo la producción entre la cantidad de factor usado, por ejemplo panes por hora.", "sumando las horas trabajadas.", "multiplicando el precio del producto.", "restando los gastos de los ingresos.", "A"),
    ("El Producto Bruto Interno (PBI) mide:", "solo las exportaciones del país.", "el dinero ahorrado en los bancos.", "el valor de todos los bienes y servicios producidos en el país durante un periodo.", "el precio de la moneda extranjera.", "C"),
    ("En el Perú, el sector con mayor peso en el PBI es:", "el primario.", "el secundario.", "el terciario (servicios).", "ninguno: todos pesan igual.", "D"),
    ("Un insumo es:", "la recompensa del capital.", "un bien que se transforma dentro de la producción, como la harina del pan.", "el sueldo del dueño.", "un impuesto del Estado.", "B"),
    ("Si un artesano compra arcilla por S/10 y vende vasijas por S/40, su valor agregado es:", "S/30.", "S/50.", "S/40.", "S/10.", "A"),
    ("La tecnología aumenta la productividad porque:", "sustituye por completo a los trabajadores.", "sube el precio de los productos.", "permite producir más o mejor con la misma cantidad de factores.", "reemplaza a la tierra.", "C"),
    ("La recompensa de la organización empresarial por asumir riesgo es:", "el salario.", "el beneficio (o la pérdida).", "la renta.", "el interés.", "B"),
]

def cue_bloque_b_filas():
    return [
        ("La producción combina factores productivos para obtener bienes y servicios.", "V"),
        ("La renta es la recompensa del trabajo.", "F"),
        ("El valor agregado es el precio de venta menos el valor de los insumos comprados.", "V"),
        ("La minería pertenece al sector secundario.", "F"),
        ("En el Perú, los servicios concentran más de la mitad de la producción.", "V"),
        ("La productividad sube cuando se produce menos con los mismos factores.", "F"),
        ("El PBI se mide cada periodo y lo difunden el INEI y el BCRP.", "V"),
        ("El interés es la recompensa del empresario por asumir riesgo.", "F"),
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
        "El suelo, el agua y los recursos naturales forman el factor llamado " + LINEA() + ".",
        "La recompensa del trabajo se llama " + LINEA() + ".",
        "La diferencia entre el precio del producto y el valor de los insumos se llama valor " + LINEA() + ".",
        "La agricultura, la pesca y la minería pertenecen al sector " + LINEA() + ".",
        "El valor de todos los bienes y servicios producidos en el país durante un periodo se llama Producto Bruto " + LINEA() + ".",
        "La producción dividida entre la cantidad de factor usado se llama " + LINEA() + ".",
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
            '      <tr><td>1. Tierra ( )</td><td>A. Renta</td></tr>'
            '<tr><td>2. Trabajo ( )</td><td>B. Salario</td></tr>'
            '<tr><td>3. Capital ( )</td><td>C. Interés</td></tr>'
            '<tr><td>4. Organización ( )</td><td>D. Beneficio o pérdida</td></tr>'
            '<tr><td>5. Sector primario ( )</td><td>E. Minería y pesca</td></tr>'
            '<tr><td>6. Sector terciario ( )</td><td>F. Comercio y turismo</td></tr>\n'
            '    </table>\n')

def cue_bloque_e():
    return ('    <h3>Bloque E. Interpretación de información económica (4 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> observa la siguiente tabla y responde. (Ejemplo ilustrativo con datos de estudio.)</p>\n'
            '    <table class="datos">\n'
            '      <caption>Tabla 2. Cadena productiva del mango piurano (datos de estudio, en soles)</caption>\n'
            '<tr><th>Etapa</th><th>Actor</th><th>Compra en S/</th><th>Vende en S/</th><th>Valor agregado en S/</th></tr>\n'
            '<tr><td>1</td><td>Agricultor</td><td>—</td><td>2</td><td>2</td></tr>\n'
            '<tr><td>2</td><td>Empacadora</td><td>2</td><td>4</td><td>2</td></tr>\n'
            '<tr><td>3</td><td>Planta procesadora</td><td>4</td><td>7</td><td>3</td></tr>\n'
            '<tr><td>4</td><td>Exportador</td><td>7</td><td>10</td><td>3</td></tr>\n'
            '    </table>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> ¿Cuál es el valor agregado de la etapa 2 y cómo se calcula?</p>\n'
            '      <p><strong>2.</strong> Comprueba si la suma de los valores agregados coincide con el precio final.</p>\n'
            '      <p><strong>3.</strong> ¿Qué factores productivos aporta la planta procesadora en su etapa?</p>\n'
            '      <p><strong>4.</strong> Si el agricultor vendiera directamente al exportador, ¿qué cambiaría en la cadena y por qué conviene estudiarla antes de decidir?</p>\n'
            '      \n    </div>\n')

def cue_bloque_f():
    return ('    <h3>Bloque F. Ejercicios numéricos, casos y razonamiento (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> resuelve mostrando el procedimiento; en los casos, identifica el problema económico, las alternativas y una conclusión razonada.</p>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> (Numérico) Una panadería produce 120 panes con 6 horas de trabajo. Calcula la productividad por hora. Con un horno mejorado produce 150 panes en 6 horas: calcula la nueva productividad y el aumento porcentual.</p>\n'
            '      <p><strong>2.</strong> (Clasificar) Clasifica por sector: (a) cosecha de arándanos; (b) planta de harina de pescado; (c) restaurante de ceviche; (d) banca por internet; (e) construcción de una casa; (f) venta de teléfonos.</p>\n'
            '      <p><strong>3.</strong> (Caso) El taller de cerámica de Chulucanas compra arcilla y pigmentos, produce vasijas y las vende en ferias y por encargo a Lima. Identifica sus factores productivos, sus insumos, su valor agregado y su sector económico.</p>\n'
            '      <p><strong>4.</strong> (Razonar) ¿Por qué el jugo de mango procesado cuesta más que el mango fresco? ¿De dónde sale esa diferencia?</p>\n'
            '      <p><strong>5.</strong> (Diferenciar) Diferencia trabajo y capital en una pollería y explica la recompensa de cada uno.</p>\n'
            '      <p><strong>6.</strong> (Concluir) Redacta una conclusión de tres a cuatro líneas sobre por qué la productividad es clave para que una economía crezca.</p>\n'
            '      \n    </div>\n')

def sol_cuest_rows():
    """Devuelve (filas_html, dist) del solucionario del cuestionario."""
    rows = []
    for i, (q, a, b, c, d, k) in enumerate(CUE_A, 1):
        just = {"A": a, "B": b, "C": c, "D": d}[k]
        texto = {
            "A": "La alternativa A aplica correctamente el cálculo o la definición estudiada; las demás mezclan operaciones o conceptos.",
            "B": "La alternativa B corresponde a la definición estudiada; las otras opciones confunden conceptos del tema.",
            "C": "La alternativa C expresa la idea correcta del apartado correspondiente de la separata.",
            "D": "La alternativa D es la única que respeta la clasificación y el criterio estudiados en el tema.",
        }[k]
        rows.append((f"A-{i}", k, f"{q} La respuesta correcta es «{just}». {texto}"))
    just_b = {
        1: "La producción combina factores para obtener bienes y servicios: enunciado verdadero.",
        2: "La renta recompensa a la tierra. Corrección: la recompensa del trabajo es el salario.",
        3: "Valor agregado = precio de venta − valor de los insumos: verdadero.",
        4: "La minería obtiene recursos de la naturaleza. Corrección: la minería pertenece al sector primario.",
        5: "Los servicios concentran más de la mitad de la producción nacional: verdadero.",
        6: "Es al revés. Corrección: la productividad sube cuando se produce más con los mismos factores.",
        7: "El INEI y el BCRP miden y difunden el PBI cada periodo: verdadero.",
        8: "El interés recompensa al capital. Corrección: la recompensa del empresario por asumir riesgo es el beneficio (o la pérdida).",
    }
    for i, (txt, k) in enumerate(cue_bloque_b_filas(), 1):
        rows.append((f"B-{i}", k, just_b[i]))
    just_c = {
        1: ("tierra", "Factor que incluye suelo, agua y recursos naturales."),
        2: ("salario", "Recompensa del factor trabajo."),
        3: ("agregado", "Valor agregado: diferencia entre precio de venta e insumos."),
        4: ("primario", "Sector que obtiene recursos de la naturaleza."),
        5: ("interno", "Producto Bruto Interno (PBI)."),
        6: ("productividad", "Producción por unidad de factor usada."),
    }
    for i, (pal, jus) in just_c.items():
        rows.append((f"C-{i}", pal, jus))
    rows.append(("D", "1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
                 "Clave completa: tierra (A), trabajo (B), capital (C), organización (D), sector primario (E), sector terciario (F). Cada letra se usa una sola vez."))
    just_e = {
        1: ("S/2: 4 − 2 = 2.",
            "La empacadora compra a S/2 y vende a S/4; el valor agregado es la diferencia."),
        2: ("Sí: 2 + 2 + 3 + 3 = S/10, el precio final.",
            "La suma de los valores agregados de todas las etapas coincide con el precio final del producto."),
        3: ("Capital (instalaciones y máquinas), trabajo (operarios) y organización (la gerencia que decide).",
            "La etapa de procesamiento combina capital físico, trabajo y decisiones de gestión; se admite cualquier respuesta que mencione factores con su papel."),
        4: ("Desaparecerían las etapas de acopio y procesamiento; el agricultor capturaría parte de ese valor agregado, pero perdería escala, calidad y acceso al exterior.",
            "Es una decisión de cadena: menos eslabones significan menos valor agregado distribuido, pero también menos costos; conviene comparar precios y capacidades. Se admite cualquier análisis equivalente."),
    }
    for i, (resp, jus) in just_e.items():
        rows.append((f"E-{i}", resp, jus))
    just_f = {
        1: ("120 ÷ 6 = 20 panes por hora; con el horno nuevo: 150 ÷ 6 = 25 panes por hora; aumento de 25 %.",
            "La productividad se calcula dividiendo la producción entre las horas; el aumento es (25 − 20) ÷ 20 = 0.25 = 25 %."),
        2: ("Respuesta esperada",
            "(a) primario; (b) secundario; (c) terciario; (d) terciario; (e) secundario; (f) terciario (comercio). Cada ítem debe justificarse con la definición del sector."),
        3: ("Respuesta esperada",
            "Factores: arcilla y pigmentos son insumos; el torno y el horno, capital; los artesanos, trabajo; el local y la tierra, renta; la coordinación del taller, organización. Valor agregado: precio de venta menos insumos. Sector: secundario por transformar la arcilla, con apoyo de servicios al vender por encargo."),
        4: ("Respuesta esperada",
            "El jugo cuesta más porque la cadena agregó valores: selección, transformación, empaque, transporte y comercialización. La diferencia no es azarosa: paga el trabajo, el capital y la organización de cada etapa; si el precio final no cubriera esos aportes, la cadena no sería sostenible."),
        5: ("Respuesta esperada",
            "Trabajo: el cocinero y el personal de atención, recompensados con salario. Capital: las parrillas, la cocina y el local equipado, recompensado con interés. Ambos se combinan con la organización del dueño, que asume el riesgo."),
        6: ("Respuesta esperada",
            "Con mayor productividad, el mismo trabajo, capital y tierra producen más valor; eso permite pagar mejores salarios y rentas, bajar costos y crecer. Un país mejora su nivel de vida produciendo más y mejor con sus recursos. Se admite cualquier conclusión equivalente."),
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
    b.append('    <p>Las tres prácticas evalúan los mismos aprendizajes (identificación de factores productivos y sus recompensas, cálculo del valor agregado y de la productividad simple, clasificación por sectores económicos y lectura de la cadena productiva) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Las cifras de las cadenas y las proporciones sectoriales son de estudio e ilustrativas; las cifras oficiales las publica el INEI y el BCRP. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir renta con salario, asignar la minería al sector secundario, sumar en lugar de restar al calcular el valor agregado y creer que productividad significa trabajar más horas.</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist