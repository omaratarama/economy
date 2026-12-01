#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el contenido del Tema 13 — Economía de mi localidad y del Perú (1.º de secundaria)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ed_share import OM, LINEA, dist_letras

NUM = "13"
NOMBRE = "Economía de mi localidad y del Perú"
CARPETA = "13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. De mi barrio al Perú.</strong> La economía es una cadena: la familia compra en la bodega y el mercado del barrio; estos comercios se abastecen en la ciudad (Piura); la región produce en el campo, la fábrica y el servicio; y el país conecta el mercado interno con las exportaciones al mundo. Esquema ilustrativo elaborado para el tema.</figcaption>
      <svg width="780" height="330" viewBox="0 0 780 330" role="img" aria-label="De mi barrio al Perú">
        <defs>
          <marker id="m13a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="18" y="40" width="165" height="92" rx="10" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="100" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">MI BARRIO</text>
        <text x="100" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">bodega, mercado,</text>
        <text x="100" y="104" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">talleres y transporte</text>
        <line x1="183" y1="86" x2="238" y2="86" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m13a)"/>
        <rect x="240" y="40" width="165" height="92" rx="10" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="322" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">MI CIUDAD</text>
        <text x="322" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Piura: comercios,</text>
        <text x="322" y="104" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">bancos y servicios</text>
        <line x1="405" y1="86" x2="460" y2="86" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m13a)"/>
        <rect x="462" y="40" width="165" height="92" rx="10" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="544" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">MI REGIÓN</text>
        <text x="544" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">campo, fábrica y</text>
        <text x="544" y="104" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">servicios (sectores)</text>
        <line x1="627" y1="86" x2="682" y2="86" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m13a)"/>
        <rect x="640" y="122" width="128" height="0" fill="none"/>
        <rect x="600" y="30" width="168" height="0" fill="none"/>
        <rect x="620" y="40" width="148" height="92" rx="10" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="694" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">EL PERÚ</text>
        <text x="694" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">mercado interno y</text>
        <text x="694" y="104" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">exportaciones</text>
        <rect x="60" y="180" width="660" height="70" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">El dinero y los productos recorren esta cadena todos los días</text>
        <text x="390" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">la propina se gasta en la bodega; la bodega compra en el mercado; el mercado recibe del campo y de la fábrica; parte de esa producción viaja al mundo</text>
        <text x="390" y="276" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">Cuando la economía local produce y vende más, suben el empleo y los ingresos de las familias.</text>
        <text x="390" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">Comprar local y pedir la boleta mantiene la cadena activa y formal.</text>
      </svg>
    </figure>'''

def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Los tres sectores en una región como Piura.</strong> Barras ilustrativas de la participación en el empleo: primario (campo y mar) 35%, secundario (industria y construcción) 15% y terciario (comercio y servicios) 50%. Estructura de estudio para aprender a leer la economía regional; no es estadística oficial.</figcaption>
      <svg width="700" height="320" viewBox="0 0 700 320" role="img" aria-label="Empleo por sectores económicos">
        <line x1="70" y1="270" x2="640" y2="270" stroke="#20242c" stroke-width="1.6"/>
        <line x1="70" y1="270" x2="70" y2="40" stroke="#20242c" stroke-width="1.6"/>
        <text x="340" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" fill="#20242c">Participación en el empleo por sector (estructura ilustrativa de estudio)</text>
        <text x="26" y="155" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" fill="#20242c" transform="rotate(-90 26 155)">Porcentaje</text>
        <rect x="120" y="165" width="100" height="105" fill="#3c6e3c"/>
        <text x="170" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#3c6e3c">35%</text>
        <text x="170" y="290" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Primario</text>
        <rect x="300" y="225" width="100" height="45" fill="#7a1e1e"/>
        <text x="350" y="218" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#7a1e1e">15%</text>
        <text x="350" y="290" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Secundario</text>
        <rect x="480" y="120" width="100" height="150" fill="#5b3d86"/>
        <text x="530" y="113" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#5b3d86">50%</text>
        <text x="530" y="290" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Terciario</text>
        <text x="90" y="24" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">Escala ilustrativa: 1 cm ≈ 5%. Datos de estudio.</text>
      </svg>
    </figure>'''

def separata_body():
    b = []
    b.append('<section class="parte parte-primera" id="parte1">\n')
    b.append('    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>\n')
    b.append('    <h3>1. Introducción</h3>\n')
    b.append('    <p>Durante el año, la economía apareció en conceptos: necesidades, bienes, escasez, factores, agentes, proceso, intercambio, dinero, presupuesto y consumo. Este tema cierra el ciclo mostrando que todo eso ocurre en un lugar concreto: en la bodega de la esquina, en el Mercado Modelo, en la chacra del valle del Chira y en los puertos y ferias que conectan Piura con el Perú y con el mundo.</p>\n')
    b.append('    <p>El estudiante aprenderá a leer su localidad con las herramientas del economista: reconocer las actividades económicas, ordenarlas por sectores, seguir la cadena que va de su barrio al país y entender por qué comprar local, formal y con boleta fortalece la economía de todos.</p>\n')
    b.append('    <h3>2. Propósito de aprendizaje</h3>\n')
    b.append('    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>\n')
    b.append('    <ul>\n')
    b.append('      <li>Reconocer las actividades económicas de su localidad y clasificarlas en los tres sectores.</li>\n')
    b.append('      <li>Explicar la conexión entre la localidad y el país: mercado interno y exportaciones.</li>\n')
    b.append('      <li>Comprender el PBI como la foto del valor de lo producido en el país en un año.</li>\n')
    b.append('      <li>Valorar la formalidad, la boleta y el consumo local como prácticas que fortalecen la economía.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>3. Desarrollo teórico del tema</h3>\n')
    b.append('    <h4>3.1 La economía se ve en el barrio</h4>\n')
    b.append('    <p>La economía no vive solo en los libros: está en la <strong>bodega</strong> que abre al alba, en la vendedora del <strong>mercado</strong> que pesa el mango, en el <strong>taller</strong> que repara bicicletas, en el <strong>transporte</strong> que mueve productos y personas, en la <strong>caja municipal</strong> que guarda el ahorro. Allí están los agentes económicos del tema 06 en acción: familias que consumen, empresas y comercios que producen y venden, y el Estado que construye pistas, vigila precios y recibe impuestos. Todo lo estudiado este año se puede observar caminando tres cuadras.</p>\n')
    b.append('    <div class="caja">\n      <div class="rotulo">Concepto importante</div>\n')
    b.append('      <p>Las actividades económicas se agrupan en tres sectores: el <strong>primario</strong> obtiene recursos de la naturaleza (campo y mar); el <strong>secundario</strong> transforma materias primas en productos (industria, construcción, artesanía); el <strong>terciario</strong> presta servicios (comercio, transporte, banca, educación, salud).</p>\n    </div>\n')
    b.append('    <h4>3.2 Los sectores económicos con ejemplos de Piura</h4>\n')
    b.append('    <p>En el <strong>sector primario</strong> trabajan el agricultor del Bajo Piura que cosecha mango, el productor de limón del valle del Chira, el pescador de Paita y el ganadero de la sierra piurana. En el <strong>sector secundario</strong> está la planta que convierte el mango en nectarina y pulpa, la fábrica de sombreros, la construcción y los artesanos de Catacaos y Chulucanas que transforman plata, cuero y barro. En el <strong>terciario</strong> están la vendedora del Mercado Modelo, el transportista, el banco, la bodega, el hotel de Máncora y el propio colegio. Ningún sector vive solo: la nectarina necesita el mango (primario), la planta (secundario) y el mercado y el camión (terciario).</p>\n')
    b.append('    <div class="caja ejemplo">\n      <div class="rotulo">Ejemplo</div>\n')
    b.append('      <p>El mango piurano inicia su viaje en la chacra del Bajo Piura (primario), se procesa como pulpa y nectarina en la planta (secundario), viaja por el puerto de Paita y llega a mercados de Europa y América (exportación). Un producto de la chacra local termina en la mesa de otro país.</p>\n    </div>\n')
    b.append('    <h4>3.3 De mi localidad al país: mercado interno y exportaciones</h4>\n')
    b.append('    <p>El <strong>mercado interno</strong> es el intercambio dentro del Perú: la canasta que compra la familia, el fiado del barrio, la feria de la ciudad. Las <strong>exportaciones</strong> son las ventas al exterior; las <strong>importaciones</strong>, las compras al exterior. El Perú exporta cobre y otros minerales, café, espárragos y, desde Piura, mango, limón y fosfatos de Sechura que sirven de materia prima para fertilizantes. Exportar trae <strong>divisas</strong> (moneda extranjera) que pagan las compras del país y sostienen el empleo regional; el mercado interno mantiene el día a día de los comercios. Ambos se necesitan: el campo que exporta también vende al mercado local.</p>\n')
    b.append('    <h4>3.4 El PBI en una línea</h4>\n')
    b.append('    <p>El <strong>Producto Bruto Interno (PBI)</strong> es la "foto" del valor de lo que el país produce en un año: suma el valor de los bienes y servicios producidos por los tres sectores. Se estudia a fondo en 3.º de secundaria; aquí basta la idea central: cuando la producción crece, hay más empleo, más ingresos y más recursos para el presupuesto público; cuando cae, las familias lo sienten en el bolsillo. El PBI lo mide y publica el INEI, y sus movimientos los explica el BCRP.</p>\n')
    b.append('    <div class="caja formula">\n      <div class="rotulo">Idea central del tema</div>\n')
    b.append('      <p>La economía de mi localidad es una pieza de la economía del país: producir y vender más —en el mercado local o en la exportación— crea empleo e ingresos; comprar local, formal y con boleta mantiene la cadena activa.</p>\n    </div>\n')
    b.append('    <h4>3.5 Participar en la economía local</h4>\n')
    b.append('    <p>Cada compra es un voto económico: comprar en la <strong>bodega y el mercado del barrio</strong> sostiene el empleo vecinal; pedir la <strong>boleta</strong> formaliza el comercio y alimenta el presupuesto público; comprar en la <strong>feria de Catacaos</strong> protege el precio justo del artesano; exigir <strong>formalidad</strong> (registro, comprobantes) abre a los negocios el acceso al crédito y a los contratos. La <strong>informalidad</strong> parece más fácil, pero deja al negocio sin crédito ni protección y al Estado sin recursos para servicios. Participar en la economía local es, también, una decisión de consumo responsable como las del tema anterior.</p>\n')
    b.append(figura1_sep())
    b.append('\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 1. Los tres sectores económicos con ejemplos de Piura y del Perú</caption>\n')
    b.append('<tr><th style="width:16%;">Sector</th><th style="width:28%;">Actividad</th><th style="width:28%;">Ejemplo de Piura</th><th style="width:28%;">Ejemplo del Perú</th></tr>\n')
    b.append('<tr><td>Primario</td><td>Obtener recursos de la naturaleza</td><td>Mango del Bajo Piura, limón del Chira, pesca de Paita</td><td>Cobre de las minas, café de los valles</td></tr>\n')
    b.append('<tr><td>Secundario</td><td>Transformar materias primas</td><td>Planta de nectarina, chape y filigrana de Catacaos, cerámica de Chulucanas</td><td>Fábrica de conservas, construcción</td></tr>\n')
    b.append('<tr><td>Terciario</td><td>Prestar servicios</td><td>Mercado Modelo, transporte, caja municipal, turismo de Máncora</td><td>Banca, comercio, educación</td></tr>\n')
    b.append('</table>\n')
    b.append('\n    <h3>4. Clasificaciones y características</h3>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 2. Mercado interno y exportación</caption>\n')
    b.append('<tr><th style="width:24%;">Aspecto</th><th style="width:38%;">Mercado interno</th><th style="width:38%;">Exportación</th></tr>\n')
    b.append('<tr><td>¿A quién se vende?</td><td>A los peruanos, en el barrio y el país</td><td>A compradores de otros países</td></tr>\n')
    b.append('<tr><td>Ejemplo regional</td><td>El mango vendido en el Mercado Modelo</td><td>La pulpa de mango que sale por Paita</td></tr>\n')
    b.append('<tr><td>Moneda</td><td>Soles</td><td>Divisas (dólares, euros)</td></tr>\n')
    b.append('<tr><td>¿Qué sostiene?</td><td>El día a día de los comercios locales</td><td>El ingreso de divisas y el empleo regional</td></tr>\n')
    b.append('</table>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 3. Negocio formal y negocio informal</caption>\n')
    b.append('<tr><th style="width:24%;">Aspecto</th><th style="width:38%;">Formal</th><th style="width:38%;">Informal</th></tr>\n')
    b.append('<tr><td>Registro</td><td>Registrado ante las autoridades</td><td>Sin registro</td></tr>\n')
    b.append('<tr><td>Comprobante</td><td>Emite boleta y factura</td><td>Rara vez emite comprobantes</td></tr>\n')
    b.append('<tr><td>Acceso</td><td>Accede a crédito y contratos</td><td>Sin crédito ni protección legal</td></tr>\n')
    b.append('<tr><td>Aporte</td><td>Impuestos que financian servicios</td><td>Sin aporte al presupuesto público</td></tr>\n')
    b.append('</table>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 4. Lo que mi localidad da y recibe del país</caption>\n')
    b.append('<tr><th style="width:30%;">Sentido</th><th style="width:70%;">Ejemplos</th></tr>\n')
    b.append('<tr><td>La localidad aporta al país</td><td>Alimentos (mango, limón), fosfatos para la agricultura, artesanía con valor cultural, turismo, energía del subsuelo</td></tr>\n')
    b.append('<tr><td>El país apoya a la localidad</td><td>Carreteras y puertos para salir al mercado, moneda única, presupuesto público para colegios y salud, protección del consumidor</td></tr>\n')
    b.append('</table>\n')
    b.append('\n    <h3>5. Gráficos y esquemas</h3>\n')
    b.append(figura2_sep())
    b.append('\n')
    b.append('    <p>Interpretación económica: la estructura por sectores muestra dónde trabaja la gente de la región; en regiones como Piura, el campo y los servicios pesan mucho, y cada exportación del primario sostiene empleos del terciario como el transporte y el comercio.</p>\n')
    b.append('    <h3>6. Aplicaciones al Perú</h3>\n')
    b.append('    <p>El <strong>INEI</strong> mide y publica el PBI y las estadísticas por región; el <strong>BCRP</strong> explica su evolución y cuida la moneda única del país. El Perú exporta minerales, productos agrícolas y pesqueros a más de un centenar de destinos, y tiene acuerdos comerciales que abren mercados: por eso el mango piurano puede llegar a Europa. El presupuesto público —que estudiamos en el tema 10— se financia con los impuestos que recogen las ventas formales, y regresa a las regiones como colegios, pistas y salud. La economía peruana es la suma de economías locales como la de Piura: cada feria, chacra y taller del barrio son su base.</p>\n')
    b.append('    <h3>7. Aplicaciones a Piura</h3>\n')
    b.append('    <p>Piura es un aula de economía abierta: el <strong>mango</strong> del Bajo Piura y del valle del Chira y el <strong>limón piurano</strong> viajan frescos a los mercados internos y al exterior; los <strong>fosfatos de Sechura</strong> son materia prima para fertilizantes que siembran el campo del país; el subsuelo del noroeste aporta recursos energéticos; el <strong>turismo</strong> de Máncora y Cabo Blanco mueve hoteles, restaurantes y transporte; la <strong>filigrana y el chape de Catacaos</strong> y la <strong>cerámica de Chulucanas</strong> convierten la tradición en producto con valor; el <strong>Mercado Modelo</strong> y las bodegas del barrio muestran el terciario en su versión diaria. Y la <strong>Caja Piura</strong>, caja municipal nacida aquí, recuerda que la economía local también ahorrar. Cuando el estudiante compra local y pide boleta, sostiene esta cadena.</p>\n')
    b.append('    <h3>8. Ejercicios resueltos</h3>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 1 — Clasificar actividades por sector</div>\n')
    b.append('      <p>Clasifica por sector: (a) el pescador de Paita; (b) la planta procesadora de mango; (c) la vendedora del Mercado Modelo.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>(a) Primario: obtiene el recurso del mar.</li>\n        <li>(b) Secundario: transforma la fruta en pulpa y nectarina.</li>\n        <li>(c) Terciario: presta el servicio de comercio.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: a — primario; b — secundario; c — terciario. La cadena necesita los tres.</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 2 — La cadena del mango</div>\n')
    b.append('      <p>Ordena la cadena del mango e identifica el sector de cada eslabón: el consumidor extranjero, el productor, el exportador, la procesadora.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Productor (primario) → procesadora (secundario) → exportador (terciario: comercio exterior) → consumidor extranjero.</li>\n        <li>El valor del producto crece en cada paso: la fruta se convierte en pulpa y la pulpa viaja embalada.</li>\n        <li>El puerto de Paita es el punto de salida; las divisas regresan al país.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: productor → procesadora → exportador → consumidor extranjero; primario, secundario y terciario trabajando juntos.</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 3 — Porcentaje en la feria escolar</div>\n')
    b.append('      <p>En la feria económica del colegio hay 12 puestos; 3 venden productos del campo (fruta y hortalizas). ¿Qué porcentaje de los puestos representa al sector primario?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Fracción: 3 de 12 = 3/12.</li>\n        <li>Porcentaje: 3/12 × 100 = 25%.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: 25% de los puestos es primario; el resto reparte secundario (artesanías, preparaciones) y terciario (venta).</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 4 — Comprar local</div>\n')
    b.append('      <p>Un estudiante puede comprar el mismo cuaderno en la bodega del barrio o caminar dos cuadras más hasta un gran establecimiento. ¿Qué ocurre en la economía local en cada caso?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>En la bodega: el dinero queda en el barrio; la bodega reabastece su mercadería y mantiene empleo vecinal.</li>\n        <li>Pedir boleta en ambos casos: registra el gasto y alimenta el circuito tributario.</li>\n        <li>Comparar precio y calidad es consumo responsable: comprar local no significa pagar de más.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: comprar local mantiene el dinero circulando en la comunidad; la decisión responsable combina precio, calidad y efecto local.</p>\n    </div>\n')
    b.append('    <h3>9. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>La economía de cada día —bodega, mercado, taller, transporte— es la economía real de la localidad.</li>\n')
    b.append('      <li>Las actividades se agrupan en tres sectores: primario (campo y mar), secundario (transformación) y terciario (servicios).</li>\n')
    b.append('      <li>La localidad se conecta con el país por el mercado interno y con el mundo por las exportaciones, que traen divisas.</li>\n')
    b.append('      <li>El PBI es la foto del valor de lo producido en el país en un año; crece cuando producen y venden más las localidades.</li>\n')
    b.append('      <li>Comprar local, exigir formalidad y pedir boleta fortalecen la economía de la comunidad y del Perú.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>10. Glosario de términos importantes</h3>\n')
    b.append('<table class="datos">\n      <caption>Glosario del tema</caption>\n')
    b.append('<tr><th style="width:28%;">Término</th><th style="width:72%;">Definición</th></tr>\n')
    glos = [
        ("Sector primario", "Actividades que obtienen recursos de la naturaleza: agricultura, ganadería, pesca, minería."),
        ("Sector secundario", "Actividades que transforman materias primas: industria, construcción, artesanía."),
        ("Sector terciario", "Actividades que prestan servicios: comercio, transporte, banca, educación, salud."),
        ("Economía local", "Las actividades económicas de la comunidad: barrio, distrito o región."),
        ("Mercado interno", "El intercambio de bienes y servicios dentro del país."),
        ("Exportación", "Venta de productos del país a compradores del exterior."),
        ("Importación", "Compra de productos del exterior por el país."),
        ("Divisa", "Moneda extranjera que ingresa al país por las exportaciones."),
        ("PBI", "Producto Bruto Interno: valor de los bienes y servicios producidos en el país en un año."),
        ("INEI", "Instituto Nacional de Estadística e Informática: mide y publica las estadísticas del Perú."),
        ("BCRP", "Banco Central de Reserva del Perú: cuida la estabilidad de la moneda."),
        ("Cadena productiva", "Los pasos que unen al productor con el consumidor final."),
        ("Formalidad", "Registrarse y emitir comprobantes conforme a las reglas."),
        ("Informalidad", "Operar sin registro ni comprobantes, sin acceso pleno a crédito y protección."),
        ("Boleta", "Comprobante de venta que respalda la compra y alimenta el circuito tributario."),
        ("Consumo local", "Comprar en el mercado y las ferias de la comunidad."),
        ("Feria", "Espacio de venta directa de productores y artesanos."),
        ("Puerto", "Punto de salida y llegada del comercio exterior, como Paita."),
    ]
    for t, d in glos:
        b.append(f'<tr><td>{t}</td><td>{d}</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>11. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos de producción, sectores y comercio.</li>\n')
    b.append('      <li>Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre especialización e intercambio.</li>\n')
    b.append('      <li>Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de producción y crecimiento.</li>\n')
    b.append('      <li>Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de cuentas nacionales y comercio exterior.</li>\n')
    b.append('      <li>Instituto Nacional de Estadística e Informática (INEI). Publicaciones estadísticas del Perú y de la región Piura (referencia institucional general).</li>\n')
    b.append('      <li>Banco Central de Reserva del Perú (BCRP). Informes de la economía regional Piura y material de educación económica (referencia institucional general).</li>\n')
    b.append('    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("El sector primario está formado por:", "las fábricas y la construcción.", "las actividades que obtienen recursos de la naturaleza.", "los bancos y el comercio.", "las oficinas del Estado.", "B"),
    ("Una procesadora de mango pertenece al sector:", "primario.", "secundario.", "terciario.", "informal.", "C"),
    ("La venta en el Mercado Modelo es actividad del sector:", "primario.", "secundario.", "terciario.", "exportador.", "D"),
    ("El mercado interno es:", "el intercambio dentro del país.", "la venta al extranjero.", "el mercado del dinero.", "el comercio exterior.", "A"),
    ("Exportar es:", "comprar productos del exterior.", "producir para la familia.", "guardar divisas en el banco.", "vender productos al exterior.", "D"),
    ("Un producto de exportación de Piura es:", "el mango.", "el auto ensamblado.", "el carbón de piedra.", "el teléfono importado.", "B"),
    ("El PBI mide:", "la población del país.", "los impuestos recaudados.", "el valor de lo producido en el país en un año.", "el precio del dólar.", "C"),
    ("Comprar en la bodega del barrio fortalece:", "la informalidad.", "la publicidad extranjera.", "el déficit público.", "la economía local.", "A"),
    ("Un negocio formal se caracteriza por:", "no emitir comprobantes.", "operar sin registro.", "registrarse y emitir boletas.", "no pagar nada al Estado.", "C"),
    ("La informalidad limita al negocio porque:", "sin registro no accede a crédito ni protección.", "emite demasiadas boletas.", "paga muchos impuestos.", "exporta sin permiso.", "D"),
    ("Los agentes económicos de mi localidad son:", "solo los bancos.", "familias, empresas y Estado que producen, comercian y consumen.", "solo el mercado central.", "solo los extranjeros.", "B"),
    ("El fosfato de Sechura se usa principalmente:", "como materia prima para fertilizantes de la agricultura.", "para fabricar juguetes.", "para construir viviendas.", "como combustible del transporte.", "A"),
    ("La cadena productiva del mango conecta:", "solo al vendedor del mercado.", "solo a la planta procesadora.", "al productor, la procesadora, el exportador y el consumidor.", "solo al Estado.", "C"),
    ("Cuando la economía local produce y vende más:", "bajan el empleo y los ingresos.", "suben el empleo y los ingresos de las familias.", "cierra el puerto de Paita.", "desaparece el mercado interno.", "B"),
]

def cue_bloque_b_filas():
    return [
        ("El sector primario obtiene recursos de la naturaleza.", "V"),
        ("El comercio es una actividad del sector secundario.", "F"),
        ("Exportar es vender productos al exterior.", "V"),
        ("El mango es un producto de exportación de Piura.", "V"),
        ("El PBI mide la población del país.", "F"),
        ("Comprar local fortalece la economía de la comunidad.", "V"),
        ("La informalidad facilita el acceso al crédito.", "F"),
        ("La feria de Catacaos muestra la economía local en acción.", "V"),
    ]

def cue_bloque_c():
    items = [
        "El sector que transforma materias primas en productos es el sector " + LINEA() + ".",
        "Vender productos del país al exterior se llama " + LINEA() + ".",
        "La actividad de obtener recursos del mar se llama " + LINEA() + ".",
        "El indicador que suma el valor de la producción del país en un año es el " + LINEA() + ".",
        "El comprobante que emite un negocio formal es la " + LINEA() + ".",
        "La cadena que une al productor con el consumidor final es la cadena " + LINEA() + ".",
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
            '      <tr><td>1. Pescador de Paita ( )</td><td>A. Sector primario.</td></tr>'
            '<tr><td>2. Planta procesadora ( )</td><td>B. Sector secundario.</td></tr>'
            '<tr><td>3. Vendedora del mercado ( )</td><td>C. Sector terciario.</td></tr>'
            '<tr><td>4. Exportador ( )</td><td>D. Vende al exterior.</td></tr>'
            '<tr><td>5. Municipalidad ( )</td><td>E. Estado local.</td></tr>'
            '<tr><td>6. Bodega del barrio ( )</td><td>F. Comercio vecinal.</td></tr>\n'
            '    </table>\n')

def cue_bloque_e():
    return ('    <h3>Bloque E. Interpretación de información económica (4 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> observa la siguiente tabla y responde. (Ejemplo ilustrativo con datos hipotéticos.)</p>\n'
            '    <table class="datos">\n'
            '      <caption>Tabla 2. La feria económica escolar del colegio (datos hipotéticos, en soles)</caption>\n'
            '<tr><th>Puesto</th><th>Producto</th><th>Sector</th><th>Venta del día</th></tr>\n'
            '<tr><td>1</td><td>Mango de la chacra</td><td>Primario</td><td>120</td></tr>\n'
            '<tr><td>2</td><td>Nectarina de mango embotellada</td><td>Secundario</td><td>180</td></tr>\n'
            '<tr><td>3</td><td>Bocaditos y jugos preparados</td><td>Terciario</td><td>240</td></tr>\n'
            '<tr><td>4</td><td>Artesanía en chape</td><td>Secundario</td><td>60</td></tr>\n'
            '    </table>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> ¿Qué sector tuvo la mayor venta del día y cuánto fue?</p>\n'
            '      <p><strong>2.</strong> ¿Cuánto vendió en conjunto el sector secundario?</p>\n'
            '      <p><strong>3.</strong> ¿Qué porcentaje del total de ventas (S/600) corresponde al sector primario?</p>\n'
            '      <p><strong>4.</strong> Explica cómo un puesto de esta feria podría conectarse con el mercado interno y otro con la exportación.</p>\n'
            '      \n    </div>\n')

def cue_bloque_f():
    return ('    <h3>Bloque F. Ejercicios numéricos, casos y razonamiento (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> resuelve mostrando el procedimiento; en los casos, identifica el problema económico, las alternativas y una conclusión razonada.</p>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> (Numérico) Doña Rosa vende 50 kg de mango a S/2 el kilo; la procesadora convierte ese mango en nectarina y la vende por S/220. Calcula cuánto recibió doña Rosa y el valor añadido por la procesadora.</p>\n'
            '      <p><strong>2.</strong> (Clasificar) Clasifica por sector: pesca artesanal; fábrica de sombreros; banca; construcción; ganadería; bodega del barrio.</p>\n'
            '      <p><strong>3.</strong> (Caso) Un distrito decide entre atraer una planta procesadora de frutas o solo más puestos de venta callejera. Identifica el problema económico, compara los efectos de cada opción sobre el empleo y los ingresos y concluye con una recomendación razonada.</p>\n'
            '      <p><strong>4.</strong> (Razonar) ¿Por qué comprar local y pedir boleta fortalece a la vez la economía de la localidad y la del país?</p>\n'
            '      <p><strong>5.</strong> (Diferenciar) Diferencia mercado interno y exportación con un ejemplo de cada uno desde Piura.</p>\n'
            '      <p><strong>6.</strong> (Concluir) Redacta una conclusión de tres a cuatro líneas sobre cómo tu localidad es parte de la economía del Perú, usando el ejemplo del mango.</p>\n'
            '      \n    </div>\n')

def sol_cuest_rows():
    rows = []
    just_a = {
        1: "Primario es obtener recursos de la naturaleza; fábricas, bancos y oficinas pertenecen a otros sectores.",
        2: "La procesadora transforma la fruta: sector secundario.",
        3: "El comercio es servicio: sector terciario.",
        4: "Mercado interno es el intercambio dentro del país; exportar es vender afuera.",
        5: "Exportación es la venta de productos del país al exterior.",
        6: "El mango piurano es producto de exportación; los otros son importados o no son productos comerciales del caso.",
        7: "El PBI mide el valor de la producción del país en un año.",
        8: "Cada compra local sostiene el empleo y los ingresos del barrio.",
        9: "Formalidad: registro y comprobantes; abre crédito y protección.",
        10: "Sin registro no hay acceso pleno a crédito ni protección legal.",
        11: "Familias, empresas y Estado son los agentes económicos de la localidad.",
        12: "El fosfato es materia prima de fertilizantes para la agricultura.",
        13: "La cadena productiva une productor, procesadora, exportador y consumidor.",
        14: "Más producción y ventas generan empleo e ingresos en la localidad.",
    }
    for i, (q, a, bb, c, d, k) in enumerate(CUE_A, 1):
        resp = {"A": a, "B": bb, "C": c, "D": d}[k]
        rows.append((f"A-{i}", k, f"{q} La respuesta correcta es «{resp}». {just_a[i]}"))
    just_b = {
        1: "Agricultura, ganadería, pesca y minería son primarias: verdadero.",
        2: "El comercio es servicio. Corrección: el comercio es actividad del sector terciario.",
        3: "Exportación es venta al exterior: verdadero.",
        4: "El mango piurano sale por Paita a mercados externos: verdadero.",
        5: "El PBI no mide población. Corrección: el PBI mide el valor de lo producido en el país en un año.",
        6: "El dinero queda en la comunidad y sostiene el empleo: verdadero.",
        7: "Es lo contrario. Corrección: la formalidad facilita el acceso al crédito y a los contratos.",
        8: "La feria muestra productores, artesanos y vendedores juntos: verdadero.",
    }
    for i, (txt, k) in enumerate(cue_bloque_b_filas(), 1):
        rows.append((f"B-{i}", k, just_b[i]))
    just_c = [
        ("secundario", "Transforma materias primas en productos."),
        ("exportación", "Venta de productos del país al exterior."),
        ("pesca", "Obtención de recursos del mar; actividad primaria."),
        ("PBI", "Valor de la producción del país en un año."),
        ("boleta", "Comprobante de venta del negocio formal."),
        ("productiva", "Une al productor con el consumidor final."),
    ]
    for i, (pal, jus) in enumerate(just_c, 1):
        rows.append((f"C-{i}", pal, jus))
    rows.append(("D", "1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
                 "Clave completa: pescador (A), planta (B), vendedora (C), exportador (D), municipalidad (E), bodega (F). Cada letra se usa una sola vez."))
    just_e = {
        1: ("El terciario: S/240 en bocaditos y jugos.",
            "Es la venta más alta de la feria: 240 frente a 120, 180 y 60."),
        2: ("S/240 (180 de la nectarina + 60 del chape).",
            "Ambos puestos transforman materia prima: la fruta embotellada y la artesanía."),
        3: ("20% del total.",
            "120 ÷ 600 × 100 = 20%; el primario aporta la quinta parte de las ventas de la feria."),
        4: ("Respuesta esperada",
            "El puesto del mango fresco vende al mercado interno (familias del barrio); la nectarina embotellada podría salir por Paita a compradores del exterior. Se admite cualquier explicación equivalente."),
    }
    for i, (resp, jus) in just_e.items():
        rows.append((f"E-{i}", resp, jus))
    just_f = {
        1: ("Doña Rosa recibió S/100; el valor añadido fue S/120.",
            "50 × 2 = 100; 220 − 100 = 120: la transformación añadió valor antes de la venta."),
        2: ("Respuesta esperada",
            "Pesca y ganadería: primario; fábrica de sombreros y construcción: secundario; banca y bodega: terciario. Cada ítem debe justificarse."),
        3: ("Respuesta esperada",
            "Problema: elegir entre añadir transformación (planta) o solo comercio (puestos). La planta genera empleos del secundario, valor añadido y posibles exportaciones; los puestos dan empleo terciario inmediato pero con menos valor añadido. Recomendación razonada: la planta, complementada con la venta local, sostiene más la economía del distrito."),
        4: ("Respuesta esperada",
            "Comprar local mantiene el dinero circulando en el barrio y sostiene el empleo; la boleta formaliza la venta, alimenta el presupuesto público y ese regresa como servicios a todas las regiones, incluida la localidad."),
        5: ("Respuesta esperada",
            "Mercado interno: el mango vendido en el Mercado Modelo a las familias piuranas; exportación: la pulpa o el mango fresco que sale por el puerto de Paita a compradores del exterior."),
        6: ("Respuesta esperada",
            "La chacra del Bajo Piura (primario), la planta (secundario), el comercio y el puerto (terciario) y las divisas que regresan muestran que la economía local es una pieza del país; cuando el mango viaja, Piura produce para el Perú y para el mundo. Se admite cualquier conclusión equivalente."),
    }
    for i, (resp, jus) in just_f.items():
        rows.append((f"F-{i}", resp, jus))
    return rows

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

def cuestionario_body():
    items_a = ""
    for i, (q, a, bb, c, d, k) in enumerate(CUE_A, 1):
        items_a += OM(i, q, [a, bb, c, d])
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
    b.append('    <p>Las tres prácticas evalúan los mismos aprendizajes (clasificación de actividades en los tres sectores, conexión entre localidad y país por mercado interno y exportaciones, lectura del PBI como valor de la producción, distinción entre formalidad e informalidad, y valoración del consumo local con boleta) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los datos de ferias, ventas y precios son hipotéticos y sirven para practicar cálculos e interpretación; no representan estadísticas oficiales. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir comercio con sector secundario, creer que el PBI mide la población, pensar que la informalidad da acceso al crédito y olvidar el papel del puerto en la exportación.</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist
