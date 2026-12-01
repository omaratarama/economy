#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 01 de 2.º de secundaria — Evolución histórica del intercambio y las
actividades económicas: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
ed_share.GRADO = "2.º de secundaria"
ed_share.GRADO_CORTO = "2.º"
ed_share.BASE_SALIDA = "/home/z/my-project/download/ECONOMIA_SECUNDARIA/2DO_SECUNDARIA"
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_SEP, DOC_CUE)

NUM = "01"
NOMBRE = "Evolución histórica del intercambio y las actividades económicas"
CARPETA = "01_EVOLUCION_HISTORICA_DEL_INTERCAMBIO_Y_LAS_ACTIVIDADES_ECONOMICAS"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La línea del tiempo del intercambio.</strong> Cada etapa de la historia del dinero resuelve un problema de la anterior: el trueque exigía coincidir en deseos; el dinero mercancía, la moneda, el billete y el dinero bancario y electrónico fueron superando esa dificultad. La función del dinero no cambia; cambia su forma. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="780" height="300" viewBox="0 0 780 300" role="img" aria-label="Línea del tiempo del intercambio">
        <rect x="10" y="60" width="130" height="74" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="75" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">TRUEQUE</text>
        <text x="75" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">bien por bien,</text>
        <text x="75" y="121" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">sin dinero</text>
        <line x1="142" y1="97" x2="164" y2="97" stroke="#1f3a5f" stroke-width="1.8"/>
        <polygon points="164,93 172,97 164,101" fill="#1f3a5f"/>
        <rect x="174" y="60" width="130" height="74" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="2"/>
        <text x="239" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">DINERO</text>
        <text x="239" y="97" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">MERCANCÍA</text>
        <text x="239" y="115" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">sal, cacao,</text>
        <text x="239" y="129" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">conchas, metales</text>
        <line x1="306" y1="97" x2="328" y2="97" stroke="#3c6e3c" stroke-width="1.8"/>
        <polygon points="328,93 336,97 328,101" fill="#3c6e3c"/>
        <rect x="338" y="60" width="130" height="74" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="2"/>
        <text x="403" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">MONEDA</text>
        <text x="403" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">metal acuñado</text>
        <text x="403" y="121" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">con valor oficial</text>
        <line x1="470" y1="97" x2="492" y2="97" stroke="#7a1e1e" stroke-width="1.8"/>
        <polygon points="492,93 500,97 492,101" fill="#7a1e1e"/>
        <rect x="502" y="60" width="130" height="74" rx="9" fill="#f4f1f9" stroke="#5b3d86" stroke-width="2"/>
        <text x="567" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">BILLETE</text>
        <text x="567" y="106" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">papel liviano</text>
        <text x="567" y="121" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">con valor oficial</text>
        <line x1="634" y1="97" x2="656" y2="97" stroke="#5b3d86" stroke-width="1.8"/>
        <polygon points="656,93 664,97 656,101" fill="#5b3d86"/>
        <rect x="666" y="42" width="104" height="110" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="718" y="62" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">DINERO</text>
        <text x="718" y="77" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">BANCARIO</text>
        <text x="718" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">Y ELECTRÓNICO</text>
        <text x="718" y="112" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">depósitos,</text>
        <text x="718" y="126" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">transferencias,</text>
        <text x="718" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">billeteras móviles</text>
        <text x="390" y="180" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#20242c">La función del dinero no cambia: cambia su forma</text>
        <text x="390" y="204" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">medio de cambio aceptado por todos · unidad de cuenta que permite fijar precios · reserva de valor</text>
        <text x="390" y="232" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#4a5361">Monedas acuñadas: siglo VII a. C. (Lidia) · Moneda de plata en la colonia · BCRP: 1922 · Billeteras móviles: actualidad</text>
        <text x="390" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema didáctico; fechas aproximadas de referencia general.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La evolución de las actividades económicas.</strong> Cada etapa surge cuando la anterior produce excedentes: la agricultura libera personas para la artesanía; el comercio conecta excedentes regionales; la industria multiplica la producción con máquinas; los servicios atienden necesidades sin producir bienes materiales. Ninguna etapa elimina a la anterior: todas siguen vivas. Esquema didáctico; fechas aproximadas, no estadística oficial.</figcaption>
      <svg width="700" height="320" viewBox="0 0 700 320" role="img" aria-label="Evolución de las actividades económicas">
        <defs>
          <marker id="m21a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="40" y1="200" x2="655" y2="200" stroke="#20242c" stroke-width="1.6" marker-end="url(#m21a)"/>
        <text x="655" y="190" text-anchor="end" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">tiempo →</text>
        <rect x="50" y="130" width="88" height="46" rx="7" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="94" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#1f3a5f">Recolección</text>
        <text x="94" y="165" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#1f3a5f">y caza</text>
        <text x="94" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">hace milenios</text>
        <rect x="148" y="130" width="88" height="46" rx="7" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="192" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">Agricultura</text>
        <text x="192" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">≈ 8000 a. C.</text>
        <rect x="246" y="130" width="88" height="46" rx="7" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="290" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">Artesanía</text>
        <text x="290" y="165" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cerámica, tejido</text>
        <text x="290" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">excedentes agrícolas</text>
        <rect x="344" y="130" width="88" height="46" rx="7" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="388" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#5b3d86">Comercio</text>
        <text x="388" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">ferias y rutas</text>
        <rect x="442" y="130" width="88" height="46" rx="7" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="486" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">Industria</text>
        <text x="486" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">siglo XVIII</text>
        <rect x="540" y="130" width="100" height="46" rx="7" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="590" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">Servicios</text>
        <text x="590" y="165" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">banca, turismo,</text>
        <text x="590" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">telecomunicaciones</text>
        <text x="590" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">siglos XX–XXI</text>
        <text x="350" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Cada etapa se suma a las anteriores: en un mismo distrito conviven chacra, taller, mercado, fábrica y universidad.</text>
        <text x="350" y="294" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Datos de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    b = ['  <section class="parte parte-primera" id="parte1">\n']
    b.append('    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>\n')
    b.append('    <h3>1. Introducción</h3>\n')
    b.append('    <p>En 1.º de secundaria se estudiaron el intercambio y el dinero como herramientas del presente: qué es intercambiar, para qué sirve el dinero y cómo se organiza un mercado. Este tema añade la dimensión histórica: la humanidad no siempre compró con monedas ni con billeteras móviles. Durante miles de años el intercambio fue <strong>trueque</strong>; después inventó el dinero mercancía, la moneda acuñada, el billete y el dinero bancario y electrónico. Conocer ese recorrido permite entender por qué el dinero actual es una de las instituciones más útiles de la economía y por qué sigue cambiando.</p>\n')
    b.append('    <p>El tema revisa también cómo evolucionaron las <strong>actividades económicas</strong>: de la recolección y la caza a la agricultura, la artesanía, el comercio, la industria y los servicios. El Perú y la región de Piura son un buen laboratorio de esta historia: la cerámica de Vicús, la filigrana de Catacaos, el petróleo de Talara y la agroexportación del mango cuentan, en un mismo territorio, etapas distintas de una misma historia económica.</p>\n')
    b.append('    <h3>2. Propósito de aprendizaje</h3>\n')
    b.append('    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>\n')
    b.append('    <ul>\n')
    b.append('      <li>Ordenar cronológicamente las formas del intercambio y del dinero, desde el trueque hasta el dinero electrónico.</li>\n')
    b.append('      <li>Explicar los límites del trueque y las funciones del dinero que los resuelven.</li>\n')
    b.append('      <li>Describir la evolución de las actividades económicas y reconocer ejemplos peruanos y piuranos de cada etapa.</li>\n')
    b.append('      <li>Valorar el uso de la moneda nacional y el registro de los pagos en la actividad económica actual.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>3. Desarrollo teórico del tema</h3>\n')
    b.append('    <h4>3.1 El trueque: el intercambio antes del dinero</h4>\n')
    b.append('    <p>El <strong>trueque</strong> es el intercambio directo de un bien por otro bien, sin usar dinero: maíz por pescado, cerámica por sal, fruta por tejido. Fue la forma dominante en comunidades pequeñas, y en los Andes se practicó mediante las <strong>changas</strong> entre la costa y la sierra: sal, ají y algodón de la costa cambiaban por papa, chuño y carne de la altura. Una precisión importante para no confundir conceptos: instituciones andinas como el <strong>ayni</strong> y la <strong>minka</strong> fueron, más que intercambios de bienes, formas de <strong>trabajo colectivo y recíproco</strong> que organizaban la producción.</p>\n')
    b.append('    <p>El trueque funciona, pero tiene límites claros. Exige la <strong>doble coincidencia de necesidades</strong>: cada participante debe desear exactamente lo que el otro ofrece, al mismo tiempo. Además, muchos bienes no se pueden dividir (¿cuánta sal vale una vaca?), el valor de cada producto se negocia en cada cambio y los productos perecibles se dañan si el intercambio demora. Por eso el trueque resulta adecuado en mercados pequeños y poco variados, y se vuelve cada vez más difícil a medida que crecen la variedad de productos y el número de personas que participan.</p>\n')
    b.append('    <h4>3.2 Del dinero mercancía a la moneda acuñada</h4>\n')
    b.append('    <p>Para superar esos límites, muchas culturas eligieron una mercancía aceptada por todos que actuara de intermediario: la sal, el cacao, las conchas, el ganado o los metales. Ese <strong>dinero mercancía</strong> ya cumple la función esencial del dinero: quien no quiere el pescado del pescador acepta la sal, porque sabe que con ella podrá obtener lo que sí necesita. Las primeras <strong>monedas acuñadas</strong> —piezas metálicas cuyo peso y valor garantiza una autoridad— aparecieron aproximadamente en el siglo VII antes de Cristo, en la región de Lidia, en Asia Menor. Acuñar la moneda la hizo fácil de contar, transportar y verificar.</p>\n')
    b.append('    <p>En el Perú prehispánico no existió moneda acuñada por el Estado: la producción y el intercambio se organizaron con el trabajo colectivo, el almacenamiento estatal y las changas entre regiones. La moneda llegó con la colonia: la plata extraída de minas como la de Potosí circuló por el virreinato y por el mundo en el <strong>real de a ocho</strong>, una de las monedas más importantes de su época. En la república se consolidó la moneda nacional, el <strong>sol</strong>, y el <strong>billete</strong> de papel, más liviano y fácil de transportar, se convirtió en el signo visible del dinero.</p>\n')
    b.append('    <h4>3.3 El dinero bancario y el dinero electrónico</h4>\n')
    b.append('    <p>El dinero moderno es, en su mayor parte, <strong>dinero bancario</strong>: registros de depósitos y transferencias en entidades financieras que se mueven sin necesidad de billetes. El <strong>Banco Central de Reserva del Perú (BCRP)</strong>, creado en 1922, emite la moneda y los billetes nacionales y custodia su valor. En las últimas décadas se sumó el <strong>dinero electrónico</strong>: pagos con tarjeta, transferencias y billeteras móviles que permiten pagar desde un celular. La función del dinero no cambia —medio de cambio, unidad de cuenta y reserva de valor—, pero sí su forma, cada vez más veloz y mejor registrada. El dinero electrónico exige hábitos nuevos: verificar el destinatario, guardar el comprobante y registrar cada pago, como se hizo desde 1.º con el registro de gastos.</p>\n')
    b.append('    <h4>3.4 La evolución de las actividades económicas</h4>\n')
    b.append('    <p>Las actividades económicas también tienen historia. La humanidad comenzó con la <strong>recolección y la caza</strong>; la <strong>revolución agrícola</strong> —el descubrimiento de que se puede sembrar y domesticar animales— hizo posibles las aldeas permanentes. Cuando la agricultura produjo excedentes, algunas personas pudieron especializarse en oficios: nació la <strong>artesanía</strong>, con la cerámica, la metalurgia y el tejido. El <strong>comercio</strong> puso en contacto a productores y compradores lejanos mediante caravanas, ferias y puertos; la <strong>revolución industrial</strong> introdujo máquinas y fábricas que multiplicaron la producción; y en las últimas décadas los <strong>servicios</strong> —educación, salud, banca, transporte, turismo, telecomunicaciones— se convirtieron en la actividad de mayor peso en la mayoría de las economías.</p>\n')
    b.append('    <p>Cada etapa no elimina a la anterior: la agricultura sigue existiendo junto a la industria y los servicios; lo que cambia es el peso de cada actividad y la forma de trabajar. Ese proceso es una <strong>evolución</strong>, no un reemplazo, y explica que en un mismo distrito piurano convivan una chacra, un taller de cerámica, un mercado, una planta procesadora y una universidad.</p>\n')
    b.append('    <h4>3.5 El Perú y Piura: etapas de una misma historia</h4>\n')
    b.append('    <p>En el Perú prehispánico destacaron la agricultura de terrazas, el almacenamiento y la cerámica; en la región piurana, la cultura <strong>Vicús</strong> dejó una cerámica de gran valor histórico y artístico. La colonia trajo la moneda de plata y la fundación de ciudades: <strong>San Miguel de Piura, fundada en 1532, es considerada la primera ciudad española del Perú</strong>. En la república, el petróleo de <strong>Talara</strong> y la agricultura regional marcaron la economía local, mientras el Perú se volvía exportador de minerales. En las últimas décadas crecieron la <strong>agroexportación</strong> —mango, banano orgánico, arándanos, espárragos— y los servicios, como el turismo y las telecomunicaciones.</p>\n')
    b.append('    <p>La lección histórica es doble. Primero, las formas del dinero y del intercambio cambiaron para resolver problemas concretos, como los límites del trueque. Segundo, las actividades económicas se diversificaron sin borrar a las anteriores. El estudiante que entiende esta historia reconoce en su propio distrito las huellas de cada etapa.</p>\n')
    b.append(figura1_sep())
    b.append('\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 1. Trueque e intercambio con dinero</caption>\n')
    b.append('<tr><th style="width:22%;">Aspecto</th><th style="width:38%;">Trueque</th><th style="width:40%;">Intercambio con dinero</th></tr>\n')
    b.append('<tr><td>Cómo se paga</td><td>Un bien se entrega por otro bien.</td><td>Se paga con moneda, billete o dinero electrónico.</td></tr>\n')
    b.append('<tr><td>Condición</td><td>Doble coincidencia de necesidades.</td><td>Basta que ambos acepten el dinero.</td></tr>\n')
    b.append('<tr><td>Medición del valor</td><td>Se negocia producto por producto.</td><td>Los precios permiten comparar con rapidez.</td></tr>\n')
    b.append('<tr><td>Dónde funciona mejor</td><td>Mercados pequeños y poco variados.</td><td>Economías grandes y diversificadas.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <h3>4. Clasificaciones y características</h3>\n')
    b.append('    <p>Las siguientes tablas resumen las clasificaciones del tema para repasar y comparar.</p>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 2. Formas del dinero a través del tiempo</caption>\n')
    b.append('<tr><th style="width:22%;">Forma</th><th style="width:30%;">En qué consiste</th><th style="width:26%;">Ejemplo histórico</th><th style="width:22%;">Aportación principal</th></tr>\n')
    b.append('<tr><td>Trueque</td><td>Intercambio directo de bienes.</td><td>Sal de la costa por papas de la sierra.</td><td>Primer intercambio entre familias y regiones.</td></tr>\n')
    b.append('<tr><td>Dinero mercancía</td><td>Mercancía aceptada por todos.</td><td>Sal, cacao, conchas, metales.</td><td>Supera la doble coincidencia de necesidades.</td></tr>\n')
    b.append('<tr><td>Moneda</td><td>Metal acuñado con valor oficial.</td><td>Real de a ocho de plata en la colonia.</td><td>Fácil de contar, verificar y transportar.</td></tr>\n')
    b.append('<tr><td>Billete</td><td>Papel con valor oficial.</td><td>Billetes del sol peruano.</td><td>Transporta montos mayores con comodidad.</td></tr>\n')
    b.append('<tr><td>Dinero bancario y electrónico</td><td>Depósitos, transferencias y billeteras móviles.</td><td>Pago con transferencia en el mercado actual.</td><td>Velocidad, registro y alcance nacional.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 3. Etapas de las actividades económicas</caption>\n')
    b.append('<tr><th style="width:18%;">Etapa</th><th style="width:34%;">Actividad principal</th><th style="width:26%;">Ejemplo histórico peruano</th><th style="width:22%;">Ejemplo de Piura</th></tr>\n')
    b.append('<tr><td>Agricultura</td><td>Cultivar la tierra y criar animales.</td><td>Terrazas y andenes andinos.</td><td>Chacras de mango y limón.</td></tr>\n')
    b.append('<tr><td>Artesanía</td><td>Oficios manuales especializados.</td><td>Cerámica de culturas prehispánicas.</td><td>Filigrana de Catacaos, cerámica de Chulucanas.</td></tr>\n')
    b.append('<tr><td>Comercio</td><td>Conectar productores y compradores.</td><td>Ferias coloniales y rutas comerciales.</td><td>Mercados y ferias dominicales.</td></tr>\n')
    b.append('<tr><td>Industria</td><td>Producción a gran escala con máquinas.</td><td>Planta de procesamiento de harina de pescado.</td><td>Refinería de Talara.</td></tr>\n')
    b.append('<tr><td>Servicios</td><td>Atender necesidades sin producir bienes materiales.</td><td>Banca, transporte y telecomunicaciones.</td><td>Turismo en Máncora y servicios bancarios.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 4. Piura: ayer y hoy</caption>\n')
    b.append('<tr><th style="width:24%;">Aspecto</th><th style="width:38%;">Ayer</th><th style="width:38%;">Hoy</th></tr>\n')
    b.append('<tr><td>Qué se producía</td><td>Cerámica Vicús, sal, algodón y petróleo.</td><td>Mango y banano agroexportables, artesanía y servicios.</td></tr>\n')
    b.append('<tr><td>Cómo se intercambiaba</td><td>Changas entre costa y sierra, trueque local.</td><td>Moneda, billete, transferencias y billeteras móviles.</td></tr>\n')
    b.append('<tr><td>Dónde se vendía</td><td>Plazas, caminos y ferias locales.</td><td>Mercados, tiendas formales y ventas al exterior.</td></tr>\n')
    b.append('<tr><td>Quién participaba</td><td>Familias y comunidades cercanas.</td><td>Productores, empresas, bancos y compradores internacionales.</td></tr>\n')
    b.append('    </table>\n')
    b.append('    <h3>5. Gráficos y esquemas</h3>\n')
    b.append(figura2_sep())
    b.append('\n')
    b.append('    <p>Interpretación económica: la línea de las actividades económicas no es una escalera en la que cada piso reemplaza al anterior, sino una cadena que se alarga: hoy el Perú produce alimentos, manufactura y, sobre todo, servicios. Cuando en el distrito se abre una agencia bancaria o un hotel, no desaparece la chacra: se suma una etapa más al mismo camino.</p>\n')
    b.append('    <h3>6. Aplicaciones al Perú</h3>\n')
    b.append('    <p>El BCRP conserva y difunde la historia de la moneda peruana, y sus publicaciones muestran cómo la economía nacional pasó de la plata colonial a la moneda nacional y al dinero bancario. El Perú de hoy exporta minerales y productos agroexportables, y sus servicios concentran la mayor parte de la producción nacional. Comprender la evolución histórica ayuda a leer las noticias económicas: cuando se anuncia una nueva agroexportación o una nueva forma de pago digital, se está viviendo la continuación de la misma historia estudiada en este tema.</p>\n')
    b.append('    <h3>7. Aplicaciones a Piura</h3>\n')
    b.append('    <p>Piura conserva en su territorio casi todas las etapas estudiadas. La cerámica de <strong>Vicús</strong> recuerda la producción prehispánica; la filigrana de <strong>Catacaos</strong> y la cerámica de <strong>Chulucanas</strong> muestran una artesanía viva; el mercado de la ciudad y las ferias dominicales son comercio; la refinería de <strong>Talara</strong> representa la industria; y el turismo de <strong>Máncora</strong> junto con los servicios bancarios son el presente de la etapa de servicios. El estudiante puede recorrer su propio distrito y encontrar un ejemplo de cada etapa: esa es la mejor prueba de que la historia económica sigue viva y de que conocerla ayuda a decidir mejor, por ejemplo, al pedir boleta en cada compra y registrar cada pago.</p>\n')
    b.append('    <h3>8. Ejercicios resueltos</h3>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 1 — Ordenar la línea del tiempo del dinero</div>\n')
    b.append('      <p>Ordena cronológicamente estas formas de intercambio y explica el problema que resolvió cada una: billete, trueque, moneda, dinero mercancía, dinero bancario y electrónico.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Orden correcto: trueque → dinero mercancía → moneda → billete → dinero bancario y electrónico.</li>\n        <li>El trueque era directo, pero exigía doble coincidencia de necesidades.</li>\n        <li>El dinero mercancía intermedia el intercambio; la moneda acuñada añade peso y valor verificados.</li>\n        <li>El billete transporta mejor los montos grandes; el dinero bancario y electrónico agrega velocidad y registro.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: cada forma resuelve un problema de la anterior; la función del dinero (cambiar, medir, guardar valor) permanece.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 2 — El problema de la doble coincidencia</div>\n')
    b.append('      <p>Un pescador ofrece pescado y quiere maíz; un agricultor ofrece maíz y quiere cerámica; un ceramista ofrece vasijas y quiere pescado. Con trueque puro, ¿puede resolverse el intercambio? ¿Qué aporta el dinero?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Con trueque: el pescador no quiere cerámica, y el agricultor no quiere pescado; nadie coincide por parejas con lo que el otro desea.</li>\n        <li>Con dinero: el pescador vende el pescado al ceramista y recibe dinero.</li>\n        <li>Con ese dinero compra maíz al agricultor; el agricultor usa el dinero para comprar cerámica.</li>\n        <li>Las tres necesidades se atienden sin que nadie tenga que desear el producto del otro.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: el dinero elimina la exigencia de doble coincidencia: basta que todos lo acepten como medio de cambio.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 3 — Clasificar actividades económicas de Piura</div>\n')
    b.append('      <p>Clasifica cada actividad según su etapa: (a) chacra de mango en Tambogrande; (b) taller de filigrana en Catacaos; (c) feria dominical de Morropón; (d) refinería de Talara; (e) hotel frente a la playa de Máncora; (f) agencia bancaria en el centro de Piura.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>(a) Agricultura: se cultiva la tierra.</li>\n        <li>(b) Artesanía: oficio manual especializado.</li>\n        <li>(c) Comercio: pone en contacto productores y compradores.</li>\n        <li>(d) Industria: procesamiento a gran escala con instalaciones industriales.</li>\n        <li>(e) y (f) Servicios: atienden necesidades sin producir bienes materiales.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: a) agricultura; b) artesanía; c) comercio; d) industria; e) y f) servicios. Todas conviven hoy en la misma región.</p>\n')
    b.append('    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 4 — Por qué la agricultura no desapareció</div>\n')
    b.append('      <p>Un compañero afirma: «Como hoy domina la etapa de servicios, la agricultura desapareció». ¿Es correcto? Razona la respuesta con un ejemplo de la región.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>La evolución económica suma etapas; no las reemplaza por completo.</li>\n        <li>Los servicios necesitan alimentos: los restaurantes, mercados y hoteles dependen de la producción agrícola.</li>\n        <li>En Piura, el mango agroexportado sigue cultivándose mientras crecen los servicios de transporte, banca y turismo.</li>\n        <li>Lo que cambia es el peso relativo de cada actividad y la forma de trabajar en ellas.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: la afirmación es incorrecta; cada etapa se suma a las anteriores y la agricultura sigue siendo base de la alimentación y de la agroexportación.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>9. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>El trueque fue el primer intercambio: exige doble coincidencia de necesidades y funciona mejor en mercados pequeños.</li>\n')
    b.append('      <li>El dinero apareció para superar esos límites: primero mercancías, luego moneda, billete, dinero bancario y electrónico.</li>\n')
    b.append('      <li>El dinero cumple tres funciones: medio de cambio aceptado por todos, unidad de cuenta que permite fijar precios y reserva de valor.</li>\n')
    b.append('      <li>Las actividades económicas evolucionaron: recolección, agricultura, artesanía, comercio, industria y servicios; cada etapa se suma a las anteriores.</li>\n')
    b.append('      <li>El Perú y Piura muestran esa historia: Vicús, Catacaos, Talara y la agroexportación son etapas vivas de la economía regional.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>10. Glosario de términos importantes</h3>\n')
    b.append('<table class="datos">\n      <caption>Glosario del tema</caption>\n')
    b.append('<tr><th style="width:28%;">Término</th><th style="width:72%;">Definición</th></tr>\n')
    glos = [
        ("Trueque", "Intercambio directo de un bien por otro bien, sin usar dinero."),
        ("Doble coincidencia de necesidades", "Exigencia del trueque: cada parte debe desear lo que la otra ofrece."),
        ("Changa", "Intercambio de productos entre regiones con distintos pisos ecológicos en los Andes."),
        ("Dinero mercancía", "Mercancía aceptada por todos que funciona como dinero: sal, cacao, conchas, metales."),
        ("Moneda", "Pieza metálica acuñada cuyo peso y valor garantiza una autoridad."),
        ("Billete", "Papel impreso con valor oficial que representa dinero en efectivo."),
        ("Dinero bancario", "Dinero registrado en depósitos y transferencias de entidades financieras."),
        ("Dinero electrónico", "Pagos y transferencias por medios digitales, como las billeteras móviles."),
        ("Medio de cambio", "Función del dinero: es aceptado por todos para comprar y vender."),
        ("Unidad de cuenta", "Función del dinero: permite fijar precios y comparar valores."),
        ("Reserva de valor", "Función del dinero: permite guardar valor para el futuro."),
        ("Actividades económicas", "Actividades que producen bienes y servicios para atender necesidades."),
        ("Agricultura", "Actividad que cultiva la tierra y cría animales."),
        ("Artesanía", "Producción especializada en oficios manuales, como la cerámica y el tejido."),
        ("Comercio", "Actividad que pone en contacto a productores y compradores."),
        ("Industria", "Producción a gran escala con máquinas y fábricas."),
        ("Servicios", "Actividades que atienden necesidades sin producir bienes materiales: educación, salud, banca, turismo."),
        ("Agroexportación", "Venta al exterior de productos agrícolas, como el mango y el banano piuranos."),
    ]
    for t, d in glos:
        b.append(f'<tr><td>{t}</td><td>{d}</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>11. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos de dinero, precios e historia económica.</li>\n')
    b.append('      <li>Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre intercambio, especialización y dinero.</li>\n')
    b.append('      <li>Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de dinero y actividades económicas.</li>\n')
    b.append('      <li>Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de historia económica y dinero.</li>\n')
    b.append('      <li>Banco Central de Reserva del Perú (BCRP). Publicaciones sobre la historia de la moneda en el Perú y material de educación económica (referencia institucional general).</li>\n')
    b.append('      <li>Superintendencia de Banca, Seguros y AFP del Perú (SBS). Material educativo sobre dinero bancario y protección del usuario financiero (referencia institucional general).</li>\n')
    b.append('    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("El trueque consiste en:", "comprar con monedas antiguas.", "pagar con billetes de papel.", "pedir prestado en la bodega.", "intercambiar un bien por otro bien sin usar dinero.", "D"),
    ("El principal límite del trueque es la:", "falta de mercadería en los mercados.", "doble coincidencia de necesidades entre los intercambiadores.", "prohibición del Estado sobre el trueque.", "falta de billetes en circulación.", "C"),
    ("Las primeras monedas acuñadas aparecieron aproximadamente en:", "el siglo XX de nuestra era.", "el siglo VII antes de Cristo, en la región de Lidia.", "el siglo XXI antes de Cristo.", "el año 1922.", "B"),
    ("Para un pueblo de pescadores y otro de agricultores, el trueque funciona solo si:", "ambos quieren lo que el otro ofrece al mismo tiempo.", "el Estado imprime monedas.", "existe un banco en el pueblo.", "los productos tienen garantía.", "D"),
    ("El dinero resuelve el trueque porque actúa como:", "única fuente de riqueza.", "producto perecible.", "medio de cambio aceptado por todos, unidad de cuenta y reserva de valor.", "sustituto del trabajo.", "A"),
    ("En el Perú andino, el intercambio entre la costa y la sierra se realizaba sobre todo con:", "monedas de plata.", "billetes de papel.", "changas de productos de distintos pisos ecológicos.", "cheques.", "C"),
    ("El ayni y la minka en el mundo andino fueron principalmente:", "impuestos coloniales.", "instituciones de trabajo colectivo y recíproco.", "monedas de intercambio.", "mercados de la costa.", "B"),
    ("El dinero bancario es:", "el registrado en depósitos y transferencias de entidades financieras.", "el que se guarda bajo el colchón.", "el que circula solo en la feria.", "el trueque entre vecinos.", "A"),
    ("El Banco Central de Reserva del Perú (BCRP), creado en 1922, es la entidad que:", "fija las rentas de los trabajadores.", "vende los productos agroexportables.", "organiza las ferias locales.", "emite la moneda y los billetes nacionales y custodia su valor.", "D"),
    ("El orden cronológico correcto de las formas del dinero es:", "billete → trueque → moneda → banca.", "moneda → trueque → billete → banca.", "trueque → dinero mercancía → moneda → billete → dinero bancario y electrónico.", "banca → moneda → trueque.", "C"),
    ("La etapa en la que el ser humano dejó la recolección y empezó a cultivar la tierra se llama:", "revolución industrial.", "revolución agrícola.", "revolución de las telecomunicaciones.", "globalización.", "B"),
    ("La artesanía surgió cuando:", "las personas se especializaron en oficios como la cerámica y el tejido.", "apareció el dinero electrónico.", "el Estado construyó fábricas.", "los servicios dominaron la economía.", "A"),
    ("En la etapa industrial, la producción se caracteriza por:", "el trabajo exclusivamente familiar.", "el intercambio directo de bienes.", "el uso de máquinas y fábricas para producir en mayor escala.", "la recolección de frutos.", "C"),
    ("En el Perú actual, actividades de gran peso en la economía incluyen los servicios y la exportación de:", "billetes antiguos.", "cascabeles de trueque.", "monedas de Lidia.", "minerales y productos agroexportables.", "B"),
]

def cue_bloque_b_filas():
    return [
        ("El trueque exige que ambos participantes deseen lo que el otro ofrece.", "V"),
        ("Las primeras monedas de metal aparecieron después del papel moneda.", "F"),
        ("El dinero sirve como unidad de cuenta: permite fijar precios.", "V"),
        ("En el Perú prehispánico circuló moneda acuñada por el Estado.", "F"),
        ("El ayni y la minka fueron formas de trabajo colectivo andino.", "V"),
        ("La revolución industrial eliminó a la agricultura del Perú.", "F"),
        ("El BCRP emite la moneda nacional y custodia su valor.", "V"),
        ("El dinero electrónico, como los pagos con billetera móvil, es una etapa reciente del dinero.", "V"),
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
        "Intercambiar un bien por otro bien sin usar dinero se llama " + LINEA() + ".",
        "El principal límite del trueque se llama doble coincidencia de " + LINEA() + ".",
        "El dinero es aceptado por todos como medio de cambio, unidad de cuenta y " + LINEA() + " de valor.",
        "Las primeras piezas metálicas acuñadas con valor oficial se llaman " + LINEA() + ".",
        "El dinero registrado en depósitos y transferencias se llama dinero " + LINEA() + ".",
        "La etapa caracterizada por máquinas y fábricas es la revolución " + LINEA() + ".",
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
            '      <tr><td>1. Trueque ( )</td><td>A. Intercambio directo de bien por bien.</td></tr>'
            '<tr><td>2. Moneda ( )</td><td>B. Metal acuñado con valor oficial.</td></tr>'
            '<tr><td>3. Billete ( )</td><td>C. Papel impreso con valor oficial.</td></tr>'
            '<tr><td>4. Dinero bancario ( )</td><td>D. Depósitos y transferencias en entidades financieras.</td></tr>'
            '<tr><td>5. Ayni ( )</td><td>E. Trabajo colectivo y recíproco andino.</td></tr>'
            '<tr><td>6. Agroexportación ( )</td><td>F. Venta de productos agrícolas al exterior.</td></tr>\n'
            '    </table>\n')

def cue_bloque_e():
    return ('    <h3>Bloque E. Interpretación de información económica (4 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> observa la siguiente tabla y responde. (Ejemplo ilustrativo con datos de estudio.)</p>\n'
            '    <table class="datos">\n'
            '      <caption>Tabla 2. Etapas económicas de la región de Piura (datos de estudio)</caption>\n'
            '<tr><th>Época</th><th>Actividad típica</th><th>Producto de la región</th><th>Forma de intercambio</th></tr>\n'
            '<tr><td>Prehispánica</td><td>Agricultura y cerámica</td><td>Cerámica Vicús, maíz, sal</td><td>Changas entre costa y sierra</td></tr>\n'
            '<tr><td>Colonial</td><td>Comercio con moneda</td><td>Plata y tejidos</td><td>Moneda de plata</td></tr>\n'
            '<tr><td>República (siglo XX)</td><td>Petróleo y agricultura</td><td>Petróleo de Talara, algodón</td><td>Moneda y billete</td></tr>\n'
            '<tr><td>Actualidad</td><td>Agroexportación, turismo y servicios</td><td>Mango, banano, artesanía</td><td>Dinero bancario y electrónico</td></tr>\n'
            '    </table>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> ¿Qué forma de intercambio dominaba en la etapa prehispánica y qué producto cerámico caracterizó a la región?</p>\n'
            '      <p><strong>2.</strong> ¿En qué época de la tabla aparece la moneda y qué cambió respecto al trueque?</p>\n'
            '      <p><strong>3.</strong> Menciona dos productos de la columna «Producto de la región» y la época a la que pertenecen.</p>\n'
            '      <p><strong>4.</strong> ¿Qué actividad de la fila «Actualidad» no existía en la etapa colonial? Explica por qué.</p>\n'
            '      \n    </div>\n')

def cue_bloque_f():
    return ('    <h3>Bloque F. Ejercicios, casos y razonamiento (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> resuelve mostrando el procedimiento; en los casos, identifica el problema económico, las alternativas y una conclusión razonada.</p>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> (Ordenar) Ordena cronológicamente y escribe el problema que resolvió cada forma: billete, trueque, moneda, dinero electrónico, dinero mercancía.</p>\n'
            '      <p><strong>2.</strong> (Clasificar) Clasifica cada actividad por etapa: (a) chacra de maíz; (b) taller de cerámica de Chulucanas; (c) feria dominical; (d) refinería de Talara; (e) venta de boletos de avión; (f) banco de la esquina.</p>\n'
            '      <p><strong>3.</strong> (Caso) El abuelo de Rosa cuenta que en su juventud cambiaba papas por sal en las changas de sierra y costa; hoy Rosa paga su pasaje de la sierra a la costa con una transferencia desde su celular. Identifica las formas de intercambio de ambos, explica qué cambió y por qué el dinero facilita el proceso.</p>\n'
            '      <p><strong>4.</strong> (Razonar) ¿Por qué el trueque funciona en pueblos pequeños con pocos productos y se vuelve difícil en una economía grande y variada?</p>\n'
            '      <p><strong>5.</strong> (Diferenciar) Diferencia agricultura e industria con un ejemplo peruano de cada una y explica qué cambió en el trabajo de las personas.</p>\n'
            '      <p><strong>6.</strong> (Concluir) Redacta una conclusión de tres a cuatro líneas sobre por qué la historia del dinero es también la historia del intercambio y de las actividades económicas.</p>\n'
            '      \n    </div>\n')

def sol_cuest_rows():
    """Devuelve (filas_html, dist) del solucionario del cuestionario."""
    rows = []
    for i, (q, a, b, c, d, k) in enumerate(CUE_A, 1):
        just = {"A": a, "B": b, "C": c, "D": d}[k]
        texto = {
            "A": "La alternativa A define correctamente el concepto; las demás confunden gasto, deuda u otra función con el término.",
            "B": "La alternativa B corresponde a la definición o al dato estudiado; las otras opciones mezclan conceptos del tema.",
            "C": "La alternativa C expresa la idea correcta del apartado correspondiente de la separata.",
            "D": "La alternativa D es la única que respeta el orden y el criterio estudiados en el tema.",
        }[k]
        rows.append((f"A-{i}", k, f"{q} La respuesta correcta es «{just}». {texto}"))
    just_b = {
        1: "La doble coincidencia de necesidades es condición del trueque: enunciado verdadero.",
        2: "La moneda acuñada es anterior al billete. Corrección: las monedas aparecieron aproximadamente en el siglo VII a. C., mucho antes del papel moneda.",
        3: "La unidad de cuenta permite fijar precios y comparar valores: verdadero.",
        4: "No existió moneda estatal prehispánica. Corrección: el intercambio se organizó con changas y trabajo colectivo; la moneda llegó con la colonia.",
        5: "Ayni y minka fueron trabajo colectivo y recíproco: verdadero.",
        6: "Las etapas se suman, no reemplazan. Corrección: la agricultura sigue existiendo junto a la industria y los servicios.",
        7: "El BCRP emite la moneda y los billetes nacionales y custodia su valor: verdadero.",
        8: "Las billeteras móviles y transferencias son la etapa más reciente del dinero: verdadero.",
    }
    for i, (txt, k) in enumerate(cue_bloque_b_filas(), 1):
        rows.append((f"B-{i}", k, just_b[i]))
    just_c = {
        1: ("trueque", "Intercambio directo de bien por bien."),
        2: ("necesidades", "Doble coincidencia de necesidades: límite central del trueque."),
        3: ("reserva", "Reserva de valor: guardar valor para el futuro."),
        4: ("monedas", "Piezas metálicas acuñadas con peso y valor garantizados."),
        5: ("bancario", "Dinero bancario: depósitos y transferencias."),
        6: ("industrial", "Revolución industrial: máquinas y fábricas."),
    }
    for i, (pal, jus) in just_c.items():
        rows.append((f"C-{i}", pal, jus))
    rows.append(("D", "1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
                 "Clave completa: trueque (A), moneda (B), billete (C), dinero bancario (D), ayni (E), agroexportación (F). Cada letra se usa una sola vez."))
    just_e = {
        1: ("Changas entre costa y sierra; el producto cerámico es la cerámica Vicús.",
            "La fila prehispánica muestra las changas como forma de intercambio y la cerámica Vicús como producto característico."),
        2: ("Aparece en la época colonial; fija valores y elimina la necesidad de coincidir en deseos.",
            "La columna «Forma de intercambio» pasa de las changas a la moneda de plata; el dinero intermedia todo intercambio."),
        3: ("Se admite cualquier par correcto: cerámica Vicús (prehispánica), plata (colonial), petróleo de Talara o algodón (siglo XX), mango, banano o artesanía (actualidad).",
            "Los productos provienen de la tercera columna; cada uno pertenece a la época de su fila."),
        4: ("La agroexportación y el turismo con dinero bancario y electrónico; en la colonia no existían billeteras ni transferencias.",
            "La forma de intercambio de la actualidad (bancaria y electrónica) no existía en ninguna etapa anterior; el turismo moderno tampoco. Se admite cualquier respuesta equivalente."),
    }
    for i, (resp, jus) in just_e.items():
        rows.append((f"E-{i}", resp, jus))
    just_f = {
        1: ("Orden: trueque → dinero mercancía → moneda → billete → dinero electrónico.",
            "Cada forma resuelve un problema de la anterior: la doble coincidencia (mercancía), la verificación del valor (moneda), el transporte de montos (billete) y la velocidad con registro (electrónico)."),
        2: ("Respuesta esperada",
            "(a) agricultura; (b) artesanía; (c) comercio; (d) industria; (e) servicios (transporte); (f) servicios (banca). Cada ítem debe justificarse con la definición de la etapa."),
        3: ("Respuesta esperada",
            "El abuelo practicaba el trueque (changa de papas por sal) con los límites de coincidencia y división del valor; Rosa usa dinero electrónico. Lo que cambió es la forma del dinero: intermedia cualquier intercambio, fija precios en soles y registra el pago. El dinero facilita el proceso porque no exige que las dos partes deseen el producto de la otra."),
        4: ("Respuesta esperada",
            "En un pueblo pequeño, pocas personas y pocos productos facilitan coincidir en deseos; en una economía grande, la variedad de productos y de personas multiplica las combinaciones imposibles: sin dinero, cada intercambio requeriría encontrar al socio exacto."),
        5: ("Respuesta esperada",
            "Agricultura: chacra de mango en Tambogrande, trabajo al aire libre y según la temporada. Industria: refinería de Talara, trabajo con máquinas y procesos a gran escala. El cambio principal está en la herramienta de trabajo, en la escala de producción y en la especialización del trabajador."),
        6: ("Respuesta esperada",
            "Cada vez que el trueque se volvió insuficiente, la economía inventó una forma nueva de dinero; al mismo tiempo, las actividades económicas se diversificaron desde la agricultura hasta los servicios. La historia del dinero y la historia de las actividades económicas son la misma historia: la búsqueda de intercambiar mejor. Se admite cualquier conclusión equivalente."),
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
    b.append('    <p>Las tres prácticas evalúan los mismos aprendizajes (orden cronológico de las formas del intercambio y del dinero, límites del trueque y funciones del dinero, evolución de las actividades económicas y clasificación de ejemplos peruanos y piuranos por etapa) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los ejemplos históricos (Vicús, moneda colonial, BCRP 1922, Talara, agroexportación) son referencias de carácter general para la clase, no estadísticas. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir el ayni con el trueque, ubicar el billete antes de la moneda, creer que la industria reemplazó a la agricultura y considerar el dinero electrónico como dinero distinto del sol.</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist
