#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el contenido del Tema 12 — Consumo responsable (1.º de secundaria)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ed_share import OM, LINEA, dist_letras

NUM = "12"
NOMBRE = "Consumo responsable"
CARPETA = "12_CONSUMO_RESPONSABLE"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Del impulso a la decisión responsable.</strong> El anuncio y el antojo empujan a comprar de inmediato; la pausa de las tres preguntas abre alternativas; la decisión final puede ser comprar, esperar, comparar o no comprar. Esquema ilustrativo elaborado para el tema.</figcaption>
      <svg width="780" height="340" viewBox="0 0 780 340" role="img" aria-label="Del impulso a la decisión responsable">
        <defs>
          <marker id="m12a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="20" y="40" width="190" height="90" rx="10" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="115" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">EL IMPULSO</text>
        <text x="115" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">el anuncio, la oferta,</text>
        <text x="115" y="104" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">el antojo del momento</text>
        <line x1="210" y1="85" x2="268" y2="85" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m12a)"/>
        <rect x="270" y="26" width="240" height="118" rx="10" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="390" y="52" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">LA PAUSA: tres preguntas</text>
        <text x="390" y="76" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">¿Lo necesito o solo lo deseo?</text>
        <text x="390" y="94" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">¿Puedo pagarlo sin romper el presupuesto?</text>
        <text x="390" y="112" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">¿Hay una mejor opción de precio y calidad?</text>
        <text x="390" y="132" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">segundos que ahorran soles</text>
        <line x1="510" y1="85" x2="568" y2="85" stroke="#1f3a5f" stroke-width="2" marker-end="url(#m12a)"/>
        <rect x="570" y="40" width="190" height="90" rx="10" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="665" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">LA DECISIÓN</text>
        <text x="665" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">comprar · esperar</text>
        <text x="665" y="104" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">comparar · no comprar</text>
        <line x1="665" y1="130" x2="665" y2="188" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m12a)"/>
        <rect x="160" y="190" width="460" height="66" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">CONSUMO RESPONSABLE</text>
        <text x="390" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">cuida el bolsillo (presupuesto y ahorro), el ambiente (agua, luz, residuos) y la economía local</text>
        <text x="390" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">pedir la boleta protege el reclamo y ordena el gasto</text>
        <text x="390" y="292" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">El consumo por necesidad sostiene; el consumo impulsivo vacía.</text>
        <text x="390" y="314" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">La diferencia está en la pausa, no en el monto.</text>
      </svg>
    </figure>'''

def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Gasto de antojos del mes: impulsivo frente a planificado.</strong> Barras hipotéticas de un estudiante: con compra impulsiva gastó S/120 en antojos; con lista y pausa de las tres preguntas gastó S/70. La brecha (S/50) se convierte en ahorro para su meta. Datos de estudio, no estadística oficial.</figcaption>
      <svg width="700" height="320" viewBox="0 0 700 320" role="img" aria-label="Gasto impulsivo frente a gasto planificado">
        <line x1="70" y1="270" x2="640" y2="270" stroke="#20242c" stroke-width="1.6"/>
        <line x1="70" y1="270" x2="70" y2="30" stroke="#20242c" stroke-width="1.6"/>
        <text x="340" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" fill="#20242c">Gasto mensual de antojos de un estudiante (datos hipotéticos)</text>
        <text x="26" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" fill="#20242c" transform="rotate(-90 26 150)">Soles</text>
        <rect x="160" y="30" width="100" height="240" fill="#7a1e1e"/>
        <text x="210" y="23" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#7a1e1e">120</text>
        <text x="210" y="290" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" fill="#20242c">Consumo impulsivo</text>
        <rect x="420" y="130" width="100" height="140" fill="#3c6e3c"/>
        <text x="470" y="123" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#3c6e3c">70</text>
        <text x="470" y="290" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" fill="#20242c">Consumo planificado</text>
        <line x1="270" y1="100" x2="410" y2="100" stroke="#8b97a8" stroke-width="1.2" stroke-dasharray="4,4"/>
        <text x="340" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">brecha: S/50 = ahorro</text>
        <text x="90" y="24" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">Escala ilustrativa: 1 cm ≈ S/2.4. Datos de estudio.</text>
      </svg>
    </figure>'''

def separata_body():
    b = []
    b.append('<section class="parte parte-primera" id="parte1">\n')
    b.append('    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>\n')
    b.append('    <h3>1. Introducción</h3>\n')
    b.append('    <p>Todos los días, al comprar el recreo, recargar el celular o elegir entre dos marcas, el estudiante ejerce una función económica: <strong>consumir</strong>. En los temas anteriores se estudió el circuito del dinero familiar (ingresos, gastos, presupuesto y ahorro); este tema estudia el momento en que el dinero sale: <strong>la decisión de compra</strong>. El consumo responsable no significa no gastar: significa decidir mejor, cuidando el bolsillo, los derechos propios y el entorno.</p>\n')
    b.append('    <p>El tema prepara al estudiante para defenderse de las compras impulsivas, leer con ojo crítico la publicidad, conocer sus derechos como consumidor y practicar hábitos que protegen su meta de ahorro y su localidad.</p>\n')
    b.append('    <h3>2. Propósito de aprendizaje</h3>\n')
    b.append('    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>\n')
    b.append('    <ul>\n')
    b.append('      <li>Distinguir el consumo por necesidad del consumo impulsivo y del deseo creado por la publicidad.</li>\n')
    b.append('      <li>Aplicar las tres preguntas del consumidor responsable antes de comprar.</li>\n')
    b.append('      <li>Reconocer los derechos básicos del consumidor: información, boleta, garantía y reclamo.</li>\n')
    b.append('      <li>Practicar hábitos de consumo sostenible que cuidan el bolsillo, el ambiente y la economía local.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>3. Desarrollo teórico del tema</h3>\n')
    b.append('    <h4>3.1 Consumir es decidir</h4>\n')
    b.append('    <p>El <strong>consumo</strong> es el uso de bienes y servicios para satisfacer necesidades y deseos; el que decide qué y cuánto consumir es el <strong>consumidor</strong>. Como toda decisión económica, consumir implica elegir: el dinero gastado en un antojo ya no está disponible para otra cosa (el costo de oportunidad de los temas anteriores). Por eso el consumidor <strong>informado</strong> compara, pregunta y planifica, mientras el consumidor <strong>impulsivo</strong> compra sin pensar y luego descubre que su presupuesto no alcanza.</p>\n')
    b.append('    <div class="caja">\n      <div class="rotulo">Concepto importante</div>\n')
    b.append('      <p>Consumo responsable es decidir la compra con información y planificación: satisface la necesidad con el mejor uso del dinero, respeta el presupuesto y sus derechos, y evita el gasto impulsivo.</p>\n    </div>\n')
    b.append('    <h4>3.2 Las preguntas del consumidor responsable</h4>\n')
    b.append('    <p>Antes de comprar, el consumidor responsable se detiene unos segundos y responde tres preguntas: <strong>¿lo necesito o solo lo deseo?</strong> (prioridad); <strong>¿puedo pagarlo sin romper el presupuesto?</strong> (capacidad); <strong>¿hay una mejor opción de precio y calidad?</strong> (comparación). La pausa convierte el impulso en decisión: si las tres respuestas son favorables, compra con tranquilidad; si no, espera, compara o descarta. La lista de compras escrita es la versión familiar de esta pausa.</p>\n')
    b.append('    <div class="caja ejemplo">\n      <div class="rotulo">Ejemplo</div>\n')
    b.append('      <p>Un estudiante con S/15 de propina ve un anuncio de bebida helada "solo hoy S/5". Pregunta: ¿la necesito? No; el agua de mi botella sacia lo mismo. ¿Puedo pagarla sin afectar mi semana? Gastaría un tercio de la propina en un deseo. ¿Hay mejor opción? El jugo natural de la juguera del mercado cuesta S/2. La pausa le ahorró S/3 y un arrepentimiento.</p>\n    </div>\n')
    b.append('    <h4>3.3 La publicidad y el deseo creado</h4>\n')
    b.append('    <p>La <strong>publicidad</strong> es información que busca atraer la atención y persuadir: es útil cuando informa precios y características, pero también <strong>crea deseos</strong> que no existían ("oferta solo hoy", "todos la tienen"). El deseo creado no es necesidad: comprarlo sin pausa produce el <strong>consumo impulsivo</strong> que rompe el presupuesto y abandona la meta de ahorro. El consumidor informado no se opone a la publicidad: la lee con criterio, compara lo anunciado con lo que realmente necesita y decide con su presupuesto en la mano.</p>\n')
    b.append('    <h4>3.4 Derechos básicos del consumidor</h4>\n')
    b.append('    <p>Consumir también es un acto con derechos: recibir <strong>información clara</strong> del producto (precio, contenido, fecha de vencimiento), <strong>pedir la boleta</strong> como comprobante de la compra, exigir la <strong>garantía</strong> cuando corresponde y presentar un <strong>reclamo</strong> si el producto falla. En el Perú, el <strong>Indecopi</strong> es la institución que protege al consumidor y atiende sus reclamos. La boleta no es un papel de más: es el respaldo del reclamo y, además, alimenta el circuito tributario que financia servicios públicos.</p>\n')
    b.append('    <div class="caja formula">\n      <div class="rotulo">Idea central del tema</div>\n')
    b.append('      <p>La diferencia entre consumir bien y mal no está en el monto, sino en la decisión: la pausa de las tres preguntas convierte el impulso en elección informada, y la boleta convierte la compra en un derecho protegido.</p>\n    </div>\n')
    b.append('    <h4>3.5 Consumo responsable y sostenible</h4>\n')
    b.append('    <p>El consumo responsable se extiende a los recursos: <strong>ahorrar agua y luz</strong> (especialmente en el verano), <strong>reusar</strong> botellas, carpetas y cuadernos a medio usar, <strong>reciclar</strong> residuos y <strong>comprar local</strong> (en el mercado y la feria de la comunidad), porque cada compra local sostiene el empleo y los ingresos del barrio. Consumir sostenible es dejar huella en el bolsillo y no en el ambiente: menos residuos, menos gastos evitables y más economía local fortalecida.</p>\n')
    b.append(figura1_sep())
    b.append('\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 1. Consumo por necesidad frente a consumo impulsivo</caption>\n')
    b.append('<tr><th style="width:24%;">Aspecto</th><th style="width:38%;">Consumo por necesidad</th><th style="width:38%;">Consumo impulsivo</th></tr>\n')
    b.append('<tr><td>¿Qué lo guía?</td><td>El presupuesto y la lista de compras</td><td>El antojo, la oferta y el "solo hoy"</td></tr>\n')
    b.append('<tr><td>¿Hay pausa?</td><td>Sí: las tres preguntas antes de comprar</td><td>No: se decide en el momento</td></tr>\n')
    b.append('<tr><td>¿Qué produce?</td><td>Decisión informada y ahorro posible</td><td>Gasto evitable y arrepentimiento</td></tr>\n')
    b.append('<tr><td>Ejemplo</td><td>La canasta con lista, el colegio</td><td>La golosina vista por la ventana</td></tr>\n')
    b.append('</table>\n')
    b.append('\n    <h3>4. Clasificaciones y características</h3>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 2. Las tres preguntas del consumidor antes de comprar</caption>\n')
    b.append('<tr><th style="width:34%;">Pregunta</th><th style="width:36%;">¿Qué revisa?</th><th style="width:30%;">¿Qué evita?</th></tr>\n')
    b.append('<tr><td>¿Lo necesito o solo lo deseo?</td><td>La prioridad del gasto</td><td>El deseo creado por la publicidad</td></tr>\n')
    b.append('<tr><td>¿Puedo pagarlo sin romper el presupuesto?</td><td>La capacidad real del bolsillo</td><td>El déficit y el fiado innecesario</td></tr>\n')
    b.append('<tr><td>¿Hay mejor opción de precio y calidad?</td><td>La comparación entre alternativas</td><td>Pagar de más por apuro</td></tr>\n')
    b.append('</table>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 3. Derechos básicos del consumidor</caption>\n')
    b.append('<tr><th style="width:30%;">Derecho</th><th style="width:70%;">Ejemplo de ejercicio</th></tr>\n')
    b.append('<tr><td>Información clara</td><td>Leer precio, contenido y vencimiento antes de comprar</td></tr>\n')
    b.append('<tr><td>Comprobante (boleta)</td><td>Pedir la boleta en cada compra, grande o pequeña</td></tr>\n')
    b.append('<tr><td>Garantía</td><td>Exigir el cambio o la reparación de un producto defectuoso</td></tr>\n')
    b.append('<tr><td>Reclamo</td><td>Presentar el reclamo en el establecimiento o ante el Indecopi</td></tr>\n')
    b.append('</table>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 4. Hábitos de consumo sostenible en casa</caption>\n')
    b.append('<tr><th style="width:30%;">Hábito</th><th style="width:70%;">Beneficio económico y ambiental</th></tr>\n')
    b.append('<tr><td>Ahorrar agua y luz</td><td>Baja los gastos fijos del verano y cuida recursos</td></tr>\n')
    b.append('<tr><td>Reusar botellas y cuadernos</td><td>Reduce compras evitables y residuos</td></tr>\n')
    b.append('<tr><td>Reciclar y separar residuos</td><td>Menos basura y materiales que vuelven al uso</td></tr>\n')
    b.append('<tr><td>Comprar en el mercado local</td><td>Sostiene el empleo e ingresos del barrio y la región</td></tr>\n')
    b.append('</table>\n')
    b.append('\n    <h3>5. Gráficos y esquemas</h3>\n')
    b.append(figura2_sep())
    b.append('\n')
    b.append('    <p>Interpretación económica: la brecha entre ambas barras no la produce el ingreso, sino la decisión: la pausa de las tres preguntas y la lista de compras convierten gasto impulsivo en ahorro para la meta.</p>\n')
    b.append('    <h3>6. Aplicaciones al Perú</h3>\n')
    b.append('    <p>En el Perú, el <strong>Indecopi</strong> protege a los consumidores: atiende reclamos, supervisa precios e información y difunde la Ley de Protección al Consumidor entre la ciudadanía; sus módulos de información y canales de reclamo están disponibles en mercados y plazas. El <strong>etiquetado</strong> de productos informa contenido y vencimientos, y la <strong>boleta</strong> respalda garantías y reclamos. El consumo de energía y agua crece en el verano; las campañas públicas de consumo eficiente muestran que apagar equipos y reparar fugas baja el recibo. Los programas de reciclaje y reuso de envases crecen en colegios y municipios: consumir sostenible se aprende practicando en la escuela.</p>\n')
    b.append('    <h3>7. Aplicaciones a Piura</h3>\n')
    b.append('    <p>El calor piurano pone a prueba el consumo responsable: las bebidas heladas y el agua embotellada se venden más en verano, y una <strong>botella reutilizable</strong> llena en casa cuesta centavos frente a S/1.50 por botella diaria; en un mes escolar, la diferencia paga un cuaderno. En el <strong>Mercado Modelo</strong> y las bodegas del barrio, comparar precios entre puestos es la pausa hecha costumbre; en la <strong>feria de Catacaos</strong>, comprar directo al artesano protege el precio justo y sostiene la filigrana y el chape. El fiado del barrio exige registro para no romper el presupuesto. Y ante un producto dañado, el consumidor piurano reclama: la boleta y el Indecopi están para eso.</p>\n')
    b.append('    <h3>8. Ejercicios resueltos</h3>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 1 — Aplicar las tres preguntas</div>\n')
    b.append('      <p>Un estudiante con S/20 de propina semanal ve audífonos "en oferta solo hoy" a S/45. Su meta de ahorro es S/30 para los cuadernos del mes. ¿Qué decide un consumidor responsable?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>¿Lo necesito? No: tengo audífonos; es un deseo creado por la oferta.</li>\n        <li>¿Puedo pagarlo sin romper el presupuesto? No: S/45 superan dos semanas de propina y abandonan la meta de S/30.</li>\n        <li>¿Hay mejor opción? Sí: comparar más tarde, sin la presión del "solo hoy".</li>\n      </ol>\n')
    b.append('      <p>Respuesta: esperar y comparar; la oferta que apura es la que más se arrepiente.</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 2 — Calcular el ahorro de un hábito</div>\n')
    b.append('      <p>Un estudiante compra una botella de agua de S/1.50 cada día de clase (20 días al mes). Si usa una botella reutilizable que cuesta S/12 una sola vez, ¿cuánto ahorra el primer mes y los siguientes?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Gasto actual: 20 × 1.50 = S/30 al mes.</li>\n        <li>Primer mes con botella reutilizable: 30 − 12 = S/18 de ahorro.</li>\n        <li>Meses siguientes: el ahorro completo, S/30 al mes.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: ahorra S/18 el primer mes y S/30 los siguientes; el hábito también cuida el ambiente (menos botellas desechadas).</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 3 — Ejercer los derechos</div>\n')
    b.append('      <p>Una familia compró una plancha con boleta; al tercer día dejó de funcionar. ¿Qué pasos corresponde seguir?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Presentar la boleta: es el respaldo de la compra.</li>\n        <li>Solicitar el cambio o la reparación por garantía en el establecimiento.</li>\n        <li>Si el establecimiento no responde, presentar el reclamo ante el Indecopi.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: boleta, garantía y reclamo; los derechos se ejercen con documentos, no con discusiones.</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 4 — Planificar el gasto de antojos</div>\n')
    b.append('      <p>Un estudiante gasta en promedio S/40 al mes en antojos impulsivos. Propone un plan: lista semanal de S/6 (S/24 al mes) y la pausa de las tres preguntas. ¿Cuánto libera y hacia dónde puede ir?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Gasto planificado: 4 semanas × 6 = S/24.</li>\n        <li>Ahorro liberado: 40 − 24 = S/16 al mes.</li>\n        <li>Destino sugerido: la meta de ahorro del estudiante o el fondo familiar de emergencia.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: el plan libera S/16 mensuales; el consumo responsable conecta el presupuesto con la meta de ahorro del tema anterior.</p>\n    </div>\n')
    b.append('    <h3>9. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>Consumir es una decisión económica: cada compra tiene un costo de oportunidad en el presupuesto.</li>\n')
    b.append('      <li>La pausa de las tres preguntas (¿lo necesito?, ¿puedo pagarlo?, ¿hay mejor opción?) convierte el impulso en decisión informada.</li>\n')
    b.append('      <li>La publicidad informa, pero también crea deseos; el consumidor la lee con criterio y decide con su presupuesto.</li>\n')
    b.append('      <li>Los derechos del consumidor (información, boleta, garantía, reclamo) se ejercen con documentos; el Indecopi protege al consumidor peruano.</li>\n')
    b.append('      <li>El consumo sostenible cuida el bolsillo y el ambiente: agua, luz, reuso, reciclaje y compras locales fortalecen la economía del barrio.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>10. Glosario de términos importantes</h3>\n')
    b.append('<table class="datos">\n      <caption>Glosario del tema</caption>\n')
    b.append('<tr><th style="width:28%;">Término</th><th style="width:72%;">Definición</th></tr>\n')
    glos = [
        ("Consumo", "Uso de bienes y servicios para satisfacer necesidades y deseos."),
        ("Consumidor", "Persona que compra y utiliza bienes y servicios."),
        ("Consumo responsable", "Decidir la compra con información, planificación y respeto al presupuesto y a los derechos."),
        ("Consumo impulsivo", "Compra no planificada que responde a un deseo del momento."),
        ("Publicidad", "Información persuasiva que atrae la atención y puede crear deseos de compra."),
        ("Deseo creado", "Gusto por un producto que nace del anuncio, no de una necesidad previa."),
        ("Costo de oportunidad", "Lo que se deja de comprar al elegir otra cosa con el mismo dinero."),
        ("Precio", "Cantidad de dinero que se paga por un bien o servicio."),
        ("Calidad", "Capacidad del producto para cumplir su función con duración."),
        ("Comparar precios", "Revisar alternativas antes de comprar para decidir mejor."),
        ("Lista de compras", "Plan escrito de lo que se comprará, que frena el impulso."),
        ("Boleta", "Comprobante de la compra que respalda reclamos y ordena el gasto."),
        ("Garantía", "Compromiso del vendedor de reparar o cambiar un producto defectuoso."),
        ("Reclamo", "Petición formal del consumidor cuando el producto o servicio falla."),
        ("Indecopi", "Institución peruana que protege a los consumidores y atiende sus reclamos."),
        ("Consumo sostenible", "Consumir cuidando los recursos: agua, luz, residuos y economía local."),
        ("Reusar", "Volver a usar un producto o envase en lugar de desechá-lo y comprar otro."),
        ("Consumo local", "Comprar en el mercado y las ferias de la comunidad, fortaleciendo su economía."),
    ]
    for t, d in glos:
        b.append(f'<tr><td>{t}</td><td>{d}</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>11. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos de la teoría del consumidor y de las decisiones de compra.</li>\n')
    b.append('      <li>Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre decisiones racionales y costo de oportunidad.</li>\n')
    b.append('      <li>Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de elección del consumidor y demanda.</li>\n')
    b.append('      <li>Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de consumo y decisiones familiares.</li>\n')
    b.append('      <li>Instituto Nacional de Defensa de la Competencia y de la Protección de la Propiedad Intelectual (Indecopi). Material educativo sobre los derechos del consumidor (referencia institucional general).</li>\n')
    b.append('      <li>Ministerio del Ambiente del Perú (MINAM). Material educativo sobre consumo sostenible y gestión de residuos (referencia institucional general).</li>\n')
    b.append('    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 4/3/4/3)
# =====================================================================
CUE_A = [
    ("Consumir es:", "decidir cómo usar el dinero para satisfacer necesidades y deseos.", "producir bienes para la venta.", "guardar dinero sin destino.", "cobrar impuestos a las ventas.", "A"),
    ("El consumo responsable empieza por:", "comprar primero y pensar después.", "comprar siempre la marca más cara.", "evitar todas las compras.", "preguntarse si se necesita y si se puede pagar.", "D"),
    ("La publicidad busca:", "atraer la atención y persuadir, incluso creando deseos.", "bajar los impuestos de la bodega.", "reemplazar al presupuesto familiar.", "prohibir las compras impulsivas.", "A"),
    ("El consumo impulsivo es:", "comprar con lista de compras.", "comprar sin planificación por un deseo del momento.", "comparar precios entre puestos.", "esperar la oferta del mes siguiente.", "B"),
    ("¿Cuál es un derecho básico del consumidor?", "Fijar los precios del mercado.", "Recibir información clara y pedir la boleta.", "Comprar sin pagar impuestos.", "Cambiar de opinión sin garantía.", "B"),
    ("Ante un producto dañado y con boleta, el consumidor puede:", "devolverlo sin reclamar nada.", "aceptar la pérdida y ya.", "venderlo a otro.", "pedir el cambio o reparación y reclamar ante el Indecopi.", "D"),
    ("Comparar precios antes de comprar permite:", "decidir mejor y ahorrar.", "gastar más rápido.", "evitar pedir la boleta.", "romper el presupuesto.", "A"),
    ("Reutilizar botellas y reciclar son hábitos de:", "consumo impulsivo.", "publicidad.", "consumo sostenible.", "inconformidad.", "C"),
    ("Comprar en la feria de Catacaos al artesano fortalece:", "la publicidad del barrio.", "la economía local.", "la informalidad.", "las ofertas del mes.", "B"),
    ("¿Cuál de estas preguntas NO es del consumidor responsable?", "¿Lo necesito o solo lo deseo?", "¿Puedo pagarlo sin romper el presupuesto?", "¿Hay mejor opción de precio y calidad?", "¿Lo compro rápido antes de pensarlo?", "D"),
    ("El fiado sin control puede:", "aumentar el ahorro del mes.", "reemplazar la boleta.", "romper el presupuesto con deudas olvidadas.", "bajar los precios.", "C"),
    ("Comprar por 'oferta' algo que no se necesita es:", "un derecho del consumidor.", "un hábito sostenible.", "un deseo creado por la publicidad.", "una decisión del presupuesto.", "C"),
    ("La boleta sirve para:", "subir el precio del producto.", "garantizar el reclamo y ordenar el gasto.", "sustituir al Indecopi.", "registrar la publicidad.", "C"),
    ("El consumo sostenible cuida:", "el bolsillo y el ambiente: agua, luz y residuos.", "solo la marca del producto.", "la oferta del momento.", "la deuda del fiado.", "A"),
]

def cue_bloque_b_filas():
    return [
        ("Consumir es una decisión económica como producir o ahorrar.", "V"),
        ("La publicidad solo informa; nunca busca crear deseos.", "F"),
        ("El consumo impulsivo rompe el presupuesto y abandona la meta de ahorro.", "V"),
        ("Comprar por oferta siempre es consumo responsable.", "F"),
        ("El consumidor puede pedir la boleta en cada compra.", "V"),
        ("Reusar y reciclar son hábitos de consumo sostenible.", "V"),
        ("Ante un reclamo, la boleta no sirve de nada.", "F"),
        ("Comparar precios es parte del consumo responsable.", "V"),
    ]

def cue_bloque_c():
    items = [
        "La persona que compra y utiliza bienes y servicios es el " + LINEA() + ".",
        "La compra no planificada que responde a un deseo del momento es el consumo " + LINEA() + ".",
        "La " + LINEA() + " atrae la atención y puede crear deseos de compra.",
        "El documento que respalda el reclamo del consumidor es la " + LINEA() + ".",
        "La institución peruana que protege al consumidor es el " + LINEA() + ".",
        "El consumo que cuida el bolsillo y el ambiente se llama consumo " + LINEA() + ".",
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
            '      <tr><td>1. Consumo impulsivo ( )</td><td>A. Comprar sin planificación.</td></tr>'
            '<tr><td>2. Boleta ( )</td><td>B. Respaldo del reclamo.</td></tr>'
            '<tr><td>3. Indecopi ( )</td><td>C. Protección del consumidor.</td></tr>'
            '<tr><td>4. Comparar precios ( )</td><td>D. Decisión informada y ahorro.</td></tr>'
            '<tr><td>5. Reusar ( )</td><td>E. Hábito sostenible.</td></tr>'
            '<tr><td>6. Consumo local ( )</td><td>F. Fortalece la economía del barrio.</td></tr>\n'
            '    </table>\n')

def cue_bloque_e():
    return ('    <h3>Bloque E. Interpretación de información económica (4 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> observa la siguiente tabla y responde. (Ejemplo ilustrativo con datos hipotéticos.)</p>\n'
            '    <table class="datos">\n'
            '      <caption>Tabla 2. Registro de consumo de antojos de un estudiante (datos hipotéticos, en soles)</caption>\n'
            '<tr><th>Semana</th><th>Gasto impulsivo</th><th>Gasto planificado</th><th>Ahorro logrado</th></tr>\n'
            '<tr><td>1</td><td>30</td><td>20</td><td>10</td></tr>\n'
            '<tr><td>2</td><td>35</td><td>15</td><td>20</td></tr>\n'
            '<tr><td>3</td><td>25</td><td>20</td><td>5</td></tr>\n'
            '<tr><td>4</td><td>30</td><td>15</td><td>15</td></tr>\n'
            '<tr><td>Suma del mes</td><td>120</td><td>70</td><td>50</td></tr>\n'
            '    </table>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> ¿Cuánto gastó el estudiante de forma impulsiva y cuánto de forma planificada en el mes?</p>\n'
            '      <p><strong>2.</strong> ¿Cuánto ahorró con el plan frente a su consumo impulsivo habitual?</p>\n'
            '      <p><strong>3.</strong> ¿Qué semana muestra el mejor control y qué diferencia tuvo?</p>\n'
            '      <p><strong>4.</strong> ¿Qué hábito explica la diferencia entre ambas columnas? Propón la regla que lo sostiene.</p>\n'
            '      \n    </div>\n')

def cue_bloque_f():
    return ('    <h3>Bloque F. Ejercicios numéricos, casos y razonamiento (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> resuelve mostrando el procedimiento; en los casos, identifica el problema económico, las alternativas y una conclusión razonada.</p>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> (Numérico) Un estudiante compra agua embotellada a S/1.50 cada día de clase (20 días). Calcula el gasto mensual, el ahorro del primer mes si usa una botella reutilizable de S/12 y el ahorro de los meses siguientes.</p>\n'
            '      <p><strong>2.</strong> (Clasificar) Clasifica cada caso en consumo impulsivo, consumo responsable, ejercicio de un derecho o hábito sostenible: (a) comprar un juguete en oferta sin necesidad; (b) comprar la canasta con lista; (c) pedir la boleta; (d) reclamar por un producto dañado; (e) reutilizar los cuadernos del año; (f) comprar golosinas por antojo.</p>\n'
            '      <p><strong>3.</strong> (Caso) María ve audífonos "solo hoy S/45"; tiene ahorrados S/50 para los útiles del año (meta S/60). Aplica las tres preguntas del consumidor y decide con razones.</p>\n'
            '      <p><strong>4.</strong> (Razonar) ¿Por qué la publicidad "crea deseos" y cómo defiende el presupuesto al consumidor? Razona la diferencia entre deseo creado y necesidad.</p>\n'
            '      <p><strong>5.</strong> (Diferenciar) Diferencia precio y valor con el dicho "lo barato que se rompe sale caro" y un ejemplo de tu casa.</p>\n'
            '      <p><strong>6.</strong> (Concluir) Redacta una conclusión de tres a cuatro líneas sobre cómo el consumo responsable conecta el presupuesto y el ahorro de los temas anteriores, con un ejemplo de tu semana.</p>\n'
            '      \n    </div>\n')

def sol_cuest_rows():
    rows = []
    just_a = {
        1: ("Consumir es decidir el uso del dinero; producir, guardar sin destino y cobrar impuestos son otras funciones.",
            "Consumo es el uso de bienes y servicios para necesidades y deseos: una decisión económica."),
        2: ("El consumo responsable comienza con la pausa: ¿lo necesito y puedo pagarlo?",
            "Las tres preguntas del consumidor abren la decisión; comprar sin pensar, evitar toda compra o mirar la marca no lo definen."),
        3: ("La publicidad atrae y persuade; puede informar, pero también crear deseos.",
            "El resto de opciones le asigna funciones que no tiene."),
        4: ("El consumo impulsivo es la compra sin planificación por un deseo del momento.",
            "Con lista, comparación y espera se actúa de forma responsable, no impulsiva."),
        5: ("Información clara y boleta son derechos básicos del consumidor.",
            "Fijar precios, evadir comprobantes o comprar sin garantía no son derechos."),
        6: ("Con boleta corresponde cambio o reparación y, si no hay respuesta, reclamar ante el Indecopi.",
            "La boleta es el respaldo que activa la garantía y el reclamo."),
        7: ("Comparar precios permite decidir mejor y ahorrar.",
            "Comparación es pausa y criterio, no gasto rápido ni evasión de comprobantes."),
        8: ("Reusar y reciclar son hábitos de consumo sostenible.",
            "Cuidan recursos y reducen compras evitables; no son impulso ni publicidad."),
        9: ("Comprar directo al artesano de la feria fortalece la economía local.",
            "El dinero queda en la comunidad y sostiene el empleo del barrio."),
        10: ("La pregunta '¿lo compro rápido antes de pensarlo?' es la del impulso, no del consumidor responsable.",
            "Las otras tres son la pausa que estudia el tema."),
        11: ("El fiado sin control genera deudas olvidadas que rompen el presupuesto.",
            "Sin registro, el mes siguiente empieza gastado."),
        12: ("Comprar por oferta algo innecesario es un deseo creado por la publicidad.",
            "La oferta no convierte el deseo en necesidad."),
        13: ("La boleta garantiza el reclamo y ordena el gasto.",
            "No sube precios ni sustituye al Indecopi ni registra publicidad."),
        14: ("El consumo sostenible cuida el bolsillo y el ambiente: agua, luz y residuos.",
            "No depende de la marca ni de la oferta."),
    }
    for i, (q, a, bb, c, d, k) in enumerate(CUE_A, 1):
        resp = {"A": a, "B": bb, "C": c, "D": d}[k]
        rows.append((f"A-{i}", k, f"{q} La respuesta correcta es «{resp}». {just_a[i][1]}"))
    just_b = {
        1: "Consumir decide el uso de recursos escasos: es decisión económica.",
        2: "La publicidad persigue y persuade. Corrección: la publicidad busca atraer la atención y puede crear deseos de compra.",
        3: "El impulso gasta sin plan y abandona metas: verdadero.",
        4: "La oferta solo es responsable si hay necesidad. Corrección: comprar por oferta sin necesidad es deseo creado.",
        5: "Pedir la boleta es derecho del consumidor: verdadero.",
        6: "Reuso y reciclaje son sostenibles: verdadero.",
        7: "La boleta es el respaldo del reclamo. Corrección: sin boleta, reclamar es más difícil; con ella, la garantía se activa.",
        8: "Comparar precios es pausa y criterio: parte del consumo responsable.",
    }
    for i, (txt, k) in enumerate(cue_bloque_b_filas(), 1):
        rows.append((f"B-{i}", k, just_b[i]))
    just_c = [
        ("consumidor", "Quien compra y utiliza bienes y servicios."),
        ("impulsivo", "Compra no planificada por un deseo del momento."),
        ("publicidad", "Información persuasiva que atrae y puede crear deseos."),
        ("boleta", "Comprobante que respalda reclamos y garantías."),
        ("Indecopi", "Institución de protección del consumidor en el Perú."),
        ("sostenible", "Cuida el bolsillo y el ambiente."),
    ]
    for i, (pal, jus) in enumerate(just_c, 1):
        rows.append((f"C-{i}", pal, jus))
    rows.append(("D", "1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
                 "Clave completa: impulso (A), boleta (B), Indecopi (C), comparar (D), reusar (E), consumo local (F). Cada letra se usa una sola vez."))
    just_e = {
        1: ("Impulsivo: S/120; planificado: S/70.",
            "Se suman las cuatro semanas de cada columna: 30+35+25+30 = 120 y 20+15+20+15 = 70."),
        2: ("S/50 de ahorro frente a su patrón impulsivo.",
            "120 − 70 = 50; la brecha del mes es el ahorro logrado."),
        3: ("La semana 2: gasto planificado de S/15 y ahorro de S/20.",
            "Es la semana con menor gasto planificado y mayor ahorro; el control fue más firme."),
        4: ("La lista de compras y la pausa de las tres preguntas.",
            "El plan escrito y la pausa convierten el antojo en decisión; se admite cualquier regla equivalente que se revise cada semana."),
    }
    for i, (resp, jus) in just_e.items():
        rows.append((f"E-{i}", resp, jus))
    just_f = {
        1: ("Gasto mensual: S/30; primer mes: ahorro de S/18; meses siguientes: S/30.",
            "20 × 1.50 = 30; primer mes: 30 − 12 = 18; después la botella ya está pagada y el ahorro completo es S/30."),
        2: ("Respuesta esperada",
            "(a) consumo impulsivo (deseo creado); (b) consumo responsable (lista y plan); (c) ejercicio de un derecho (boleta); (d) ejercicio de un derecho (reclamo y garantía); (e) hábito sostenible (reusar); (f) consumo impulsivo (antojo). Cada ítem debe justificarse."),
        3: ("Respuesta esperada",
            "¿Lo necesita? No, su meta es la de los útiles. ¿Puede pagarlo sin romper el presupuesto? Comprarlo dejaría la meta incompleta. ¿Hay mejor opción? Comparar después, sin la presión del 'solo hoy'. Decisión razonada: esperar y comparar; si tras la pausa sigue deseándolo y el presupuesto lo permite, lo planifica, no lo improvisa."),
        4: ("Respuesta esperada",
             "La publicidad trabaja con emociones y urgencias ('solo hoy') que crean deseos que no existían; el presupuesto funciona como filtro: si el gasto no está planificado, el deseo creado no pasa. La necesidad nace antes del anuncio; el deseo creado, después."),
        5: ("Respuesta esperada",
            "El precio es lo que se paga hoy; el valor es la utilidad y duración del producto. Lo barato que se rompe obliga a comprar dos veces: sale caro. Ejemplo: un cuaderno de S/2 con hojas flojas frente a uno de S/4 que dura el año."),
        6: ("Respuesta esperada",
            "El consumo responsable ejecuta lo que el presupuesto planifica: al pausar y comparar, el gasto de antojos baja y el ahorro de la meta sube; pedir boleta protege ese consumo. Se admite cualquier conclusión equivalente con ejemplo propio."),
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
    b.append('    <p>Las tres prácticas evalúan los mismos aprendizajes (distinción entre consumo por necesidad, consumo impulsivo y deseo creado; aplicación de las tres preguntas del consumidor; derechos del consumidor con boleta, garantía y reclamo; y hábitos de consumo sostenible en casa y en la localidad) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los casos de compra y los montos son hipotéticos y sirven para practicar la decisión del consumidor; no representan estadísticas oficiales. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: creer que toda oferta es conveniente, confundir precio con valor, comprar sin boleta y pensar que el consumo responsable es no consumir.</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist
