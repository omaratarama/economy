#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera los seis archivos del Tema 11 — Presupuesto y ahorro (1.º de secundaria)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ed_share import (BASE, doc_html, escribir, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_SEP, DOC_CUE, DOC_PRA, DOC_APU,
                      SUB_SEP, SUB_CUE, SUB_PRA, SUB_APU)

NUM = "11"
NOMBRE = "Presupuesto y ahorro"
CARPETA = "11_PRESUPUESTO_Y_AHORRO"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. La regla orientativa del presupuesto.</strong> Barras apiladas sobre un ingreso de S/1,000: cerca de la mitad para necesidades (S/500), un tercio para deseos (S/300) y una quinta parte para ahorro (S/200). La regla ayuda a empezar; cada familia la adapta a su realidad. Datos de estudio, no estadística oficial.</figcaption>
      <svg width="760" height="300" viewBox="0 0 760 300" role="img" aria-label="Regla orientativa del presupuesto">
        <rect x="80" y="120" width="300" height="70" fill="#3c6e3c"/>
        <rect x="380" y="120" width="180" height="70" fill="#7a1e1e"/>
        <rect x="560" y="120" width="120" height="70" fill="#5b3d86"/>
        <text x="230" y="105" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">Necesidades — S/500</text>
        <text x="470" y="105" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">Deseos — S/300</text>
        <text x="620" y="105" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">Ahorro — S/200</text>
        <text x="230" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" font-weight="bold" fill="#ffffff">50%</text>
        <text x="470" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" font-weight="bold" fill="#ffffff">30%</text>
        <text x="620" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" font-weight="bold" fill="#ffffff">20%</text>
        <text x="230" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">canasta, luz, colegio</text>
        <text x="470" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">recreo, fiestas, caprichos</text>
        <text x="620" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">para metas e imprevistos</text>
        <line x1="80" y1="205" x2="680" y2="205" stroke="#8b97a8" stroke-width="1.2"/>
        <text x="80" y="225" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">Ingreso del periodo: S/1,000 (dato hipotético de estudio).</text>
        <text x="380" y="248" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">La barra verde se atiende primero; la violeta se separa antes de gastar los deseos.</text>
        <text x="380" y="270" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Si el ingreso cambia, los porcentajes se adaptan; el orden no.</text>
      </svg>
    </figure>'''

def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El ahorro acumulado semana a semana.</strong> Un estudiante ahorra S/7 por semana; las barras muestran el acumulado (7, 14, 21, 28, 35 y 42) y la línea punteada marca la meta de S/40. La meta se cruza en la semana 6: la constancia alcanza objetivos que el impulso abandonaría. Datos de estudio, no estadística oficial.</figcaption>
      <svg width="700" height="320" viewBox="0 0 700 320" role="img" aria-label="Ahorro acumulado semanal">
        <line x1="70" y1="270" x2="640" y2="270" stroke="#20242c" stroke-width="1.6"/>
        <line x1="70" y1="270" x2="70" y2="40" stroke="#20242c" stroke-width="1.6"/>
        <text x="340" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" fill="#20242c">Ahorro acumulado del estudiante (datos hipotéticos)</text>
        <text x="26" y="155" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" fill="#20242c" transform="rotate(-90 26 155)">Soles</text>
        <rect x="100" y="235" width="60" height="35" fill="#5b3d86"/>
        <rect x="180" y="200" width="60" height="70" fill="#5b3d86"/>
        <rect x="260" y="165" width="60" height="105" fill="#5b3d86"/>
        <rect x="340" y="130" width="60" height="140" fill="#5b3d86"/>
        <rect x="420" y="95" width="60" height="175" fill="#5b3d86"/>
        <rect x="500" y="60" width="60" height="210" fill="#5b3d86"/>
        <text x="130" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">7</text>
        <text x="210" y="193" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">14</text>
        <text x="290" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">21</text>
        <text x="370" y="123" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">28</text>
        <text x="450" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">35</text>
        <text x="530" y="53" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">42</text>
        <text x="130" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Semana 1</text>
        <text x="210" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Semana 2</text>
        <text x="290" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Semana 3</text>
        <text x="370" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Semana 4</text>
        <text x="450" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Semana 5</text>
        <text x="530" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Semana 6</text>
        <line x1="70" y1="70" x2="640" y2="70" stroke="#8b97a8" stroke-width="1" stroke-dasharray="5,4"/>
        <text x="636" y="65" text-anchor="end" font-family="Segoe UI, Arial" font-size="11" fill="#4a5361">meta: S/40</text>
        <text x="90" y="30" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">Escala ilustrativa: 1 cm ≈ S/7. Datos de estudio.</text>
      </svg>
    </figure>'''

def separata_body():
    b = []
    b.append('<section class="parte parte-primera" id="parte1">\n')
    b.append('    <h2 class="parte-titulo">SEPARATA TEÓRICA</h2>\n')
    b.append('    <h3>1. Introducción</h3>\n')
    b.append('    <p>En el tema anterior la familia aprendió a mirar su dinero: los ingresos que entran y los gastos que salen, con el balance como resultado. Este tema da el paso siguiente: <strong>planificar antes de gastar con el presupuesto</strong> y convertir el balance positivo en <strong>ahorro</strong>, es decir, en dinero reservado con un destino concreto. El ahorro no es lujo de gente con dinero sobrante: es una decisión que se practica desde la propina semanal hasta el presupuesto de la familia.</p>\n')
    b.append('    <p>El tema cierra el ciclo del dinero personal que comenzó con los ingresos y gastos: registrar, planificar, ahorrar y alcanzar metas. Estas habilidades, unidas a los hábitos de consumo que se estudiarán después, forman la base de la educación financiera del estudiante preuniversitario.</p>\n')
    b.append('    <h3>2. Propósito de aprendizaje</h3>\n')
    b.append('    <p>Al terminar de estudiar este material, el estudiante será capaz de:</p>\n')
    b.append('    <ul>\n')
    b.append('      <li>Elaborar un presupuesto simple ordenado por prioridades y revisarlo cada periodo.</li>\n')
    b.append('      <li>Definir metas de ahorro con monto, plazo y destino, y calcular el ahorro acumulado.</li>\n')
    b.append('      <li>Comparar la alcancía y la cuenta de ahorros, y explicar qué es el interés simple.</li>\n')
    b.append('      <li>Reconocer los obstáculos del ahorro y practicar el hábito de ahorrar primero.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>3. Desarrollo teórico del tema</h3>\n')
    b.append('    <h4>3.1 El presupuesto paso a paso</h4>\n')
    b.append('    <p>El <strong>presupuesto</strong> es el plan de ingresos y gastos de un periodo (semana o mes), elaborado <strong>antes</strong> de gastar. Sus pasos son: registrar los ingresos esperados; listar los gastos de <strong>necesidad</strong> primero y los de <strong>deseo</strong> después; calcular el balance previsto (ingresos − gastos); y ajustar el plan hasta que sea viable. El presupuesto no termina al escribirlo: se compara cada semana con el registro real de gastos y se corrige. Un presupuesto que nunca se revisa es solo una promesa.</p>\n')
    b.append('    <div class="caja">\n      <div class="rotulo">Concepto importante</div>\n')
    b.append('      <p>El presupuesto es el plan previo del dinero; el ahorro es la parte del ingreso que no se gasta y se reserva con un destino. Ambos se sostienen con el mismo registro: saber cuánto entra, cuánto sale y en qué se va.</p>\n    </div>\n')
    b.append('    <h4>3.2 El ahorro: la parte que se reserva</h4>\n')
    b.append('    <p><strong>Ahorrar</strong> es separar una parte del ingreso en lugar de gastarla. Sirve para tres fines: alcanzar <strong>metas</strong> (los útiles escolares, una bicicleta, los estudios), enfrentar <strong>imprevistos</strong> (una medicina, una reparación) y reunir <strong>capital</strong> para el futuro (empezar un pequeño negocio). Por eso el ahorro no es "lo que sobra": si se espera a ver qué sobra al final del mes, normalmente no sobra nada. La regla práctica es <strong>ahorrar primero</strong>: en cuanto entra el ingreso, se separa la parte del ahorro y se gasta el resto.</p>\n')
    b.append('    <div class="caja ejemplo">\n      <div class="rotulo">Ejemplo</div>\n')
    b.append('      <p>En una casa de Piura, la familia decide ahorrar S/20 cada mes desde septiembre para la campaña escolar de enero: la meta es S/100, con plazo de cinco meses y destino claro. Cuando llega enero, la caja de útiles está lista sin deudas y sin apuros.</p>\n    </div>\n')
    b.append('    <h4>3.3 Metas de ahorro: monto, plazo y destino</h4>\n')
    b.append('    <p>Una <strong>meta de ahorro</strong> completa responde tres preguntas: <strong>¿cuánto?</strong> (el monto total), <strong>¿para cuándo?</strong> (el plazo) y <strong>¿para qué?</strong> (el destino). Con esas tres respuestas se calcula el ahorro periódico: se divide el monto entre el número de semanas o meses del plazo. Las metas de <strong>corto plazo</strong> se cumplen en pocas semanas (un cuaderno, un regalo); las de <strong>mediano plazo</strong> toman algunos meses (la campaña escolar, un pasaje); las de <strong>largo plazo</strong> toman años (los estudios superiores), y enseñan que las metas grandes se construyen con pequeños depósitos constantes.</p>\n')
    b.append('    <div class="caja formula">\n      <div class="rotulo">Fórmula del tema</div>\n')
    b.append('      <p>Ahorro del periodo = ingresos − gastos. Ahorro acumulado = ahorro periódico × número de periodos. Interés simple = depósito × tasa × tiempo. Con estas tres operaciones se planifica el ahorro de la familia y del estudiante.</p>\n    </div>\n')
    b.append('    <h4>3.4 ¿Dónde guardar el ahorro? Alcancía y cuenta de ahorros</h4>\n')
    b.append('    <p>La <strong>alcancía</strong> enseña el hábito: es fácil, está a la vista y funciona para metas cortas; pero no protege el dinero, no genera interés y tienta a retirarlo. La <strong>cuenta de ahorros</strong> en una entidad financiera protege el dinero, puede generar <strong>interés</strong> (la ganancia que paga por los depósitos) y crea el hábito de los comprobantes; su retiro exige un esfuerzo mayor, lo que ayuda a no gastar por impulso. Para los imprevistos conviene un <strong>fondo de emergencia</strong>: un ahorro separado, solo para necesidades urgentes, que no se toca para deseos.</p>\n')
    b.append('    <h4>3.5 Obstáculos del ahorro y hábitos que lo sostienen</h4>\n')
    b.append('    <p>Los obstáculos más comunes son el <strong>gasto impulsivo</strong> (comprar sin planificación), el <strong>fiado sin registro</strong> (deudas que se olvidan) y la creencia de que el ahorro necesita montos grandes. Los hábitos que lo sostienen: ahorrar primero al recibir el ingreso; registrar cada gasto, incluso los pequeños; comparar precios antes de comprar; definir metas con monto, plazo y destino; y dejar el fondo de emergencia intacto mientras no haya emergencia. El ahorro es una rutina, no un acto de fuerza de voluntad.</p>\n')
    b.append(figura1_sep())
    b.append('\n')
    b.append('    <table class="datos">\n      <caption>Cuadro comparativo 1. Horizontes de las metas de ahorro</caption>\n')
    b.append('<tr><th style="width:22%;">Horizonte</th><th style="width:24%;">Plazo típico</th><th style="width:28%;">Ejemplo del estudiante</th><th style="width:26%;">Qué exige</th></tr>\n')
    b.append('<tr><td>Corto plazo</td><td>Días o semanas</td><td>Un cuaderno, un regalo de cumpleaños</td><td>Constancia inmediata y montos pequeños</td></tr>\n')
    b.append('<tr><td>Mediano plazo</td><td>Meses</td><td>La campaña escolar de enero, un pasaje</td><td>Ahorro periódico y revisión mensual</td></tr>\n')
    b.append('<tr><td>Largo plazo</td><td>Años</td><td>Los estudios superiores, un negocio propio</td><td>Paciencia, depósitos constantes e interés a favor</td></tr>\n')
    b.append('</table>\n')
    b.append('\n    <h3>4. Clasificaciones y características</h3>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 2. Alcancía y cuenta de ahorros</caption>\n')
    b.append('<tr><th style="width:24%;">Aspecto</th><th style="width:38%;">Alcancía</th><th style="width:38%;">Cuenta de ahorros</th></tr>\n')
    b.append('<tr><td>¿Protege el dinero?</td><td>Poco: está a la vista y se rompe fácil</td><td>Sí: la entidad financiera lo custodia</td></tr>\n')
    b.append('<tr><td>¿Genera interés?</td><td>No</td><td>Puede generar interés sobre los depósitos</td></tr>\n')
    b.append('<tr><td>¿Ayuda contra el impulso?</td><td>No: retirar es fácil y tentador</td><td>Sí: el retiro exige trámite y tiempo</td></tr>\n')
    b.append('<tr><td>Uso recomendado</td><td>Iniciar el hábito y metas muy cortas</td><td>Metas de mediano y largo plazo, fondo de emergencia</td></tr>\n')
    b.append('</table>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 3. Fuentes del ahorro familiar</caption>\n')
    b.append('<tr><th style="width:24%;">Fuente</th><th style="width:40%;">¿Cómo funciona?</th><th style="width:36%;">Ejemplo</th></tr>\n')
    b.append('<tr><td>Recortar deseos</td><td>Reducir gastos de deseo sin tocar las necesidades</td><td>Bajar las salidas de S/60 a S/40 al mes</td></tr>\n')
    b.append('<tr><td>Comparar precios</td><td>Comprar igual por menos, liberando dinero</td><td>La canasta del mercado en lugar de otra opción</td></tr>\n')
    b.append('<tr><td>Ingresos extra</td><td>Ventas o trabajos adicionales destinados al ahorro</td><td>La venta de repostería del fin de semana</td></tr>\n')
    b.append('</table>\n')
    b.append('<table class="datos">\n      <caption>Cuadro comparativo 4. Errores frecuentes al ahorrar y su corrección</caption>\n')
    b.append('<tr><th style="width:30%;">Error</th><th style="width:32%;">Consecuencia</th><th style="width:38%;">Práctica correcta</th></tr>\n')
    b.append('<tr><td>Ahorrar lo que sobra</td><td>Casi nunca sobra: el ahorro no ocurre</td><td>Ahorrar primero, al recibir el ingreso</td></tr>\n')
    b.append('<tr><td>Meta sin plazo ni destino</td><td>El ahorro se dispersa y se abandona</td><td>Definir monto, plazo y destino</td></tr>\n')
    b.append('<tr><td>Usar el fondo de emergencia en deseos</td><td>No hay reserva cuando llega la urgencia</td><td>Separar el fondo y tocarlo solo en emergencias</td></tr>\n')
    b.append('<tr><td>Fiado sin registro</td><td>Deudas olvidadas que rompen el presupuesto</td><td>Anotar cada fiado con fecha y monto</td></tr>\n')
    b.append('</table>\n')
    b.append('\n    <h3>5. Gráficos y esquemas</h3>\n')
    b.append(figura2_sep())
    b.append('\n')
    b.append('    <p>Interpretación económica: el ahorro acumulado crece por decisión constante, no por montos grandes; cada barra es pequeña, pero la serie completa cruza la meta. Esa es la lógica de las metas de largo plazo y también del fondo de emergencia.</p>\n')
    b.append('    <h3>6. Aplicaciones al Perú</h3>\n')
    b.append('    <p>En el Perú, la educación financiera del BCRP y de la SBS enseña desde el colegio el hábito de planificar y ahorrar. Las cuentas de ahorro del sistema financiero protegen el dinero y pueden generar interés, y los depósitos cuentan con mecanismos de protección para los usuarios; guardar el dinero sin registro ni protección es más vulnerable a imprevistos y al gasto impulsivo. Las <strong>cajas municipales y rurales</strong> acercan el servicio a distritos donde los bancos llegan menos, y muchas familias usan el ahorro como <strong>capital</strong> para su pequeño negocio: el dinero guardado se convierte en mercadería, herramientas o mejoras del puesto. La regla de ahorrar primero funciona igual en el hogar, en el negocio y en el Estado, que también presupuesta antes de gastar.</p>\n')
    b.append('    <h3>7. Aplicaciones a Piura</h3>\n')
    b.append('    <p>Piura conoce el valor del ahorro con nombre propio: la <strong>Caja Piura</strong>, caja municipal nacida en esta región, sirve desde hace décadas a familias y pequeños comerciantes que guardan y hacen crecer su dinero. En los mercados de la ciudad, las vendedoras separan cada día una parte de la venta para la campaña escolar de enero; en Catacaos, los artesanos de la filigrana y del chape ahorran para comprar materiales y capital de trabajo. La temporada de lluvias recuerda la importancia del <strong>fondo de emergencia</strong>: una casa que guarda una pequeña reserva afronta mejor una reparación o un traslado. Para el estudiante, la práctica inmediata es la meta de la propina: definir monto, plazo y destino, y separar el ahorro el mismo día en que recibe el dinero.</p>\n')
    b.append('    <h3>8. Ejercicios resueltos</h3>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 1 — Calcular el ahorro acumulado y el plazo</div>\n')
    b.append('      <p>Un estudiante recibe S/20 de propina por semana y gasta S/14. Quiere reunir S/48 para un par de cuadernos especiales. ¿Cuánto ahorra por semana y en cuántas semanas alcanza la meta?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Ahorro semanal: 20 − 14 = S/6.</li>\n        <li>Plazo: 48 ÷ 6 = 8 semanas.</li>\n        <li>Comprobación: 6 × 8 = S/48.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: ahorra S/6 por semana y alcanza la meta en 8 semanas.</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 2 — Aplicar la regla orientativa</div>\n')
    b.append('      <p>Una familia tiene un ingreso mensual de S/900. Reparte con la regla orientativa: la mitad para necesidades, un tercio para deseos y una quinta parte para ahorro. Calcula cada parte.</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Necesidades: 900 × 0.5 = S/450.</li>\n        <li>Deseos: 900 × 0.3 = S/270.</li>\n        <li>Ahorro: 900 × 0.2 = S/180.</li>\n        <li>Comprobación: 450 + 270 + 180 = S/900.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: S/450 de necesidades, S/270 de deseos y S/180 de ahorro; cada familia ajusta los porcentajes a su realidad.</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 3 — Decidir dónde guardar</div>\n')
    b.append('      <p>Un estudiante recibió S/120 de regalo y lo guardará durante seis meses para comprar una bicicleta usada. Su abuela le ofrece una alcancía; su tía le recomienda abrir una cuenta de ahorros. ¿Qué conviene y por qué?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Plazo de seis meses = mediano plazo: el dinero debe protegerse.</li>\n        <li>La alcancía está a la vista: tienta a gastar por impulso y no genera interés.</li>\n        <li>La cuenta protege el dinero, puede generar interés y el retiro exige tiempo: frena el impulso.</li>\n        <li>Complemento razonable: dejar una pequeña parte en casa para gastos menores.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: para un plazo de seis meses, la cuenta de ahorros protege la meta; la alcancía sirve para iniciar el hábito, no para cuidar metas de mediano plazo.</p>\n    </div>\n')
    b.append('    <div class="ejercicio">\n      <div class="rotulo">Ejercicio resuelto 4 — Calcular el interés simple</div>\n')
    b.append('      <p>Una familia deposita S/200 en una cuenta que paga 2% de interés simple cada mes. Si no retira nada, ¿cuánto interés gana en 4 meses y cuánto tendrá?</p>\n')
    b.append('      <ol class="procedimiento">\n        <li>Interés mensual: 200 × 0.02 = S/4.</li>\n        <li>Interés de 4 meses: 4 × 4 = S/16.</li>\n        <li>Total en la cuenta: 200 + 16 = S/216.</li>\n      </ol>\n')
    b.append('      <p>Respuesta: gana S/16 de interés y termina con S/216; el interés premia la constancia del ahorro.</p>\n    </div>\n')
    b.append('    <h3>9. Síntesis: ideas fundamentales</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>El presupuesto planifica antes de gastar: registra ingresos, ordena gastos por prioridad y calcula el balance previsto.</li>\n')
    b.append('      <li>El ahorro es la parte del ingreso que no se gasta; se practica ahorrando primero, no esperando lo que sobra.</li>\n')
    b.append('      <li>Una meta de ahorro completa indica monto, plazo y destino; el acumulado se calcula multiplicando el ahorro periódico por el número de periodos.</li>\n')
    b.append('      <li>La alcancía inicia el hábito; la cuenta de ahorros protege el dinero y puede generar interés simple: depósito × tasa × tiempo.</li>\n')
    b.append('      <li>El fondo de emergencia, el registro de gastos y la comparación de precios sostienen el hábito frente al impulso y al fiado.</li>\n')
    b.append('    </ul>\n')
    b.append('    <h3>10. Glosario de términos importantes</h3>\n')
    b.append('<table class="datos">\n      <caption>Glosario del tema</caption>\n')
    b.append('<tr><th style="width:28%;">Término</th><th style="width:72%;">Definición</th></tr>\n')
    glos = [
        ("Presupuesto", "Plan de ingresos y gastos de un periodo, elaborado antes de gastar y revisado después."),
        ("Ahorro", "Parte del ingreso que no se gasta y se reserva con un destino."),
        ("Ahorrar primero", "Separar la parte del ahorro en cuanto entra el ingreso, antes de gastar el resto."),
        ("Meta de ahorro", "Objetivo definido con monto, plazo y destino."),
        ("Horizonte de plazo", "Tiempo previsto para alcanzar la meta: corto, mediano o largo plazo."),
        ("Ahorro acumulado", "Suma del ahorro periódico a lo largo de los periodos."),
        ("Alcancía", "Recipiente para guardar dinero en casa; inicia el hábito, pero no protege ni genera interés."),
        ("Cuenta de ahorros", "Depósito en una entidad financiera que protege el dinero y puede generar interés."),
        ("Depósito", "Dinero que se ingresa a una cuenta para guardarlo."),
        ("Retiro", "Salida de dinero de una cuenta."),
        ("Interés", "Ganancia que paga la entidad financiera por los depósitos guardados."),
        ("Tasa de interés", "Porcentaje que se aplica al depósito para calcular el interés."),
        ("Interés simple", "Interés que se calcula sobre el depósito inicial: depósito × tasa × tiempo."),
        ("Fondo de emergencia", "Ahorro separado y reservado solo para necesidades urgentes e imprevistas."),
        ("Gasto impulsivo", "Compra no planificada que responde a un deseo del momento."),
        ("Fiado", "Crédito informal del barrio o la bodega; exige registro para no olvidar la deuda."),
        ("Capital", "Dinero ahorrado que se destina a producir más ingresos, como un negocio."),
    ]
    for t, d in glos:
        b.append(f'<tr><td>{t}</td><td>{d}</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>11. Bibliografía y fuentes consultadas</h3>\n')
    b.append('    <ul>\n')
    b.append('      <li>Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos de ahorro e inversión y de decisiones intertemporales.</li>\n')
    b.append('      <li>Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre ahorro, capital y decisiones racionales.</li>\n')
    b.append('      <li>Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de decisiones de consumo y ahorro de las familias.</li>\n')
    b.append('      <li>Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de consumo, ahorro e inversión.</li>\n')
    b.append('      <li>Superintendencia de Banca, Seguros y AFP del Perú (SBS). Material educativo de educación financiera sobre cuentas de ahorro y protección del usuario (referencia institucional general).</li>\n')
    b.append('      <li>Banco Central de Reserva del Perú (BCRP). Publicaciones de educación económica sobre presupuesto y ahorro (referencia institucional general).</li>\n')
    b.append('    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/4/4/3)
# =====================================================================
CUE_A = [
    ("El presupuesto familiar se elabora:", "después de gastar el mes.", "solo cuando sobra dinero.", "únicamente por el Estado.", "antes de gastar, planificando ingresos y gastos.", "D"),
    ("El ahorro es:", "la deuda con la bodega.", "la parte del ingreso que no se gasta y se reserva.", "el gasto de la canasta.", "el impuesto de la boleta.", "B"),
    ("Una meta de ahorro completa indica:", "solo el monto.", "solo el destino.", "monto, plazo y destino.", "solo el plazo.", "C"),
    ("Si cada semana ahorro S/6, en 8 semanas acumulo:", "S/32.", "S/42.", "S/46.", "S/48.", "D"),
    ("Frente a la alcancía, la cuenta de ahorros:", "no protege el dinero.", "es más fácil de gastar por impulso.", "protege el dinero y puede generar interés.", "no permite retiros.", "C"),
    ("El interés simple de S/200 al 2% mensual, por un mes, es:", "S/2.", "S/20.", "S/4.", "S/40.", "C"),
    ("La regla de 'ahorrar lo que sobra' suele fallar porque:", "los ingresos son muy altos.", "al final del periodo casi nunca sobra nada sin planificación.", "el ahorro se calcula con impuestos.", "las alcancías son caras.", "B"),
    ("La regla orientativa reparte el ingreso entre:", "impuestos, multas y boletas.", "deudas, fiados y sobregiros.", "necesidades, deseos y ahorro.", "alquiler, luz y agua.", "C"),
    ("El fondo de emergencia sirve para:", "cubrir imprevistos como una medicina o una reparación.", "comprar por impulso en las fiestas.", "pagar los deseos del fin de semana.", "prestar dinero al negocio ajeno.", "A"),
    ("El gasto impulsivo es el principal enemigo del ahorro porque:", "es un gasto de necesidad.", "siempre es pequeño.", "lo aprueba el presupuesto.", "gasta en deseos sin planificación.", "D"),
    ("En el presupuesto, ¿qué gastos se listan primero?", "Los de deseo del fin de semana.", "Los de necesidad.", "Los imprevistos de salud.", "Los de recreación.", "B"),
    ("El fiado sin registro provoca:", "deudas que se olvidan y rompen el presupuesto.", "más ahorro al final del mes.", "menos gastos de necesidad.", "ingresos extra para la familia.", "A"),
    ("Una meta de mediano plazo para un estudiante sería ahorrar para:", "la campaña escolar del año siguiente.", "la golosina del recreo de hoy.", "el pasaje de esta semana.", "el fiado de la bodega.", "A"),
    ("Pedir la boleta y registrar los gastos ayudan al ahorro porque:", "aumentan el ingreso del periodo.", "permiten saber en qué se va el dinero y corregir el plan.", "eliminan los gastos fijos.", "suben los precios de la bodega.", "B"),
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
        "La parte del ingreso que no se gasta y se reserva se llama " + LINEA() + ".",
        "El plan de ingresos y gastos elaborado antes de gastar es el " + LINEA() + ".",
        "El objetivo de ahorro definido con monto, plazo y destino es la " + LINEA() + ".",
        "El dinero que gana una cuenta de ahorros por los depósitos se llama " + LINEA() + ".",
        "El dinero reservado solo para imprevistos urgentes es el " + LINEA() + ".",
        "Guardar el dinero en un recipiente de casa, sin interés ni protección, es la " + LINEA() + ".",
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
            '      <tr><td>1. Meta de ahorro ( )</td><td>A. Monto, plazo y destino.</td></tr>'
            '<tr><td>2. Alcancía ( )</td><td>B. Guardar en casa sin interés ni protección.</td></tr>'
            '<tr><td>3. Cuenta de ahorros ( )</td><td>C. Depósito protegido con posible interés.</td></tr>'
            '<tr><td>4. Interés ( )</td><td>D. Ganancia del capital depositado.</td></tr>'
            '<tr><td>5. Fondo de emergencia ( )</td><td>E. Reserva solo para imprevistos.</td></tr>'
            '<tr><td>6. Presupuesto ( )</td><td>F. Plan previo de ingresos y gastos.</td></tr>\n'
            '    </table>\n')

def cue_bloque_e():
    return ('    <h3>Bloque E. Interpretación de información económica (4 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> observa la siguiente tabla y responde. (Ejemplo ilustrativo con datos hipotéticos.)</p>\n'
            '    <table class="datos">\n'
            '      <caption>Tabla 2. Plan de ahorro semanal del estudiante Salas (datos hipotéticos, en soles)</caption>\n'
            '<tr><th>Semana</th><th>Propina</th><th>Gastos</th><th>Ahorro de la semana</th><th>Ahorro acumulado</th></tr>\n'
            '<tr><td>1</td><td>20</td><td>14</td><td>6</td><td>6</td></tr>\n'
            '<tr><td>2</td><td>20</td><td>14</td><td>6</td><td>12</td></tr>\n'
            '<tr><td>3</td><td>20</td><td>12</td><td>8</td><td>20</td></tr>\n'
            '<tr><td>4</td><td>20</td><td>14</td><td>6</td><td>26</td></tr>\n'
            '    </table>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> Calcula el ahorro acumulado de las cuatro semanas y comprueba la última fila.</p>\n'
            '      <p><strong>2.</strong> La meta del estudiante es S/32 para unos cuadernos. ¿Cuánto falta y cuántas semanas adicionales necesita con su ahorro habitual?</p>\n'
            '      <p><strong>3.</strong> ¿Qué decisión de la semana 3 aumentó el ahorro de esa semana y por qué?</p>\n'
            '      <p><strong>4.</strong> Propón una regla sencilla para que el ahorro de este estudiante no dependa de la voluntad del momento.</p>\n'
            '      \n    </div>\n')

def cue_bloque_f():
    return ('    <h3>Bloque F. Ejercicios numéricos, casos y razonamiento (6 preguntas)</h3>\n'
            '    <p><em>Instrucciones:</em> resuelve mostrando el procedimiento; en los casos, identifica el problema económico, las alternativas y una conclusión razonada.</p>\n'
            '    <div class="item-pregunta">\n'
            '      <p><strong>1.</strong> (Numérico) Un estudiante recibe S/25 por semana y gasta S/12 en el recreo, S/6 en transporte y S/5 en golosinas. Calcula su balance semanal y las semanas que necesita para una meta de S/24 si recorta las golosinas de S/5 a S/1.</p>\n'
            '      <p><strong>2.</strong> (Clasificar) Clasifica cada destino del dinero: (a) la alcancía del abuelo; (b) un depósito en la cuenta de ahorros; (c) la golosina comprada por impulso; (d) la caja para los útiles de enero; (e) el fiado pendiente de la bodega; (f) el interés que pagó la cuenta.</p>\n'
            '      <p><strong>3.</strong> (Caso) La familia Vega tiene un superávit de S/50 al mes y no sabe dónde guardarlo: unos sugieren la alcancía, otros una cuenta de ahorros y otros seguir el fiado del barrio. Identifica el problema, compara las tres opciones y recomienda una con razones.</p>\n'
            '      <p><strong>4.</strong> (Razonar) ¿Por qué "ahorrar primero" funciona mejor que "ahorrar lo que sobra"? Razona la diferencia con un ejemplo propio.</p>\n'
            '      <p><strong>5.</strong> (Diferenciar) Diferencia una meta de corto plazo y una de largo plazo con un ejemplo de tu vida y explica cómo cambia la constancia que exige cada una.</p>\n'
            '      <p><strong>6.</strong> (Concluir) Redacta una conclusión de tres a cuatro líneas sobre cómo el presupuesto convierte una meta de ahorro en un plan posible, con un ejemplo de tu semana.</p>\n'
            '      \n    </div>\n')

def sol_cuest_rows():
    """Devuelve (filas_html, dist) del solucionario del cuestionario."""
    rows = []
    for i, (q, a, b, c, d, k) in enumerate(CUE_A, 1):
        just = {"A": a, "B": b, "C": c, "D": d}[k]
        texto = {
            "A": "La alternativa A define correctamente el concepto; las demás confunden gasto, deuda o impuesto con el término.",
            "B": "La alternativa B corresponde a la definición estudiada; las otras opciones mezclan conceptos del tema.",
            "C": "La alternativa C expresa la idea correcta del apartado correspondiente de la separata.",
            "D": "La alternativa D es la única que respeta el orden y el criterio estudiados en el tema.",
        }[k]
        rows.append((f"A-{i}", k, f"{q} La respuesta correcta es «{just}». {texto}"))
    just_b = {
        1: "El presupuesto planifica antes y se revisa después: enunciado verdadero.",
        2: "La alcancía no genera interés; solo la cuenta de ahorros puede hacerlo. Corrección: la cuenta de ahorros puede generar interés; la alcancía, no.",
        3: "Ahorro es la parte no gastada del ingreso: verdadero.",
        4: "El interés simple depende del tiempo. Corrección: a mayor tiempo, mayor interés acumulado.",
        5: "Monto, plazo y destino completan una meta de ahorro: verdadero.",
        6: "El fondo de emergencia es solo para imprevistos. Corrección: los deseos se cubren con el presupuesto de ocio, nunca con el fondo.",
        7: "El registro revela gastos pequeños que pueden convertirse en ahorro: verdadero.",
        8: "Con déficit no hay ahorro posible. Corrección: primero se corrige el déficit recortando deseos; después se ahorra.",
    }
    for i, (txt, k) in enumerate(cue_bloque_b_filas(), 1):
        rows.append((f"B-{i}", k, just_b[i]))
    just_c = {
        1: ("ahorro", "Parte del ingreso que no se gasta."),
        2: ("presupuesto", "Plan previo de ingresos y gastos."),
        3: ("meta", "Objetivo con monto, plazo y destino."),
        4: ("interés", "Ganancia que paga la entidad por el depósito."),
        5: ("fondo de emergencia", "Reserva solo para imprevistos."),
        6: ("alcancía", "Recipiente de casa sin interés ni protección."),
    }
    for i, (pal, jus) in just_c.items():
        rows.append((f"C-{i}", pal, jus))
    rows.append(("D", "1-A; 2-B; 3-C; 4-D; 5-E; 6-F",
                 "Clave completa: meta (A), alcancía (B), cuenta de ahorros (C), interés (D), fondo de emergencia (E), presupuesto (F). Cada letra se usa una sola vez."))
    just_e = {
        1: ("Ahorro acumulado: 6 + 6 + 8 + 6 = S/26; coincide con la última fila.",
            "Se suma el ahorro de cada semana: 6 + 6 + 8 + 6 = 26; el acumulado de la semana 4 es 26."),
        2: ("Falta S/6; una semana adicional con su ahorro habitual de S/6.",
            "32 − 26 = 6; con S/6 por semana alcanza la meta en una semana más (semana 5)."),
        3: ("Redujo sus gastos de S/14 a S/12: recortó un deseo y su ahorro subió a S/8.",
            "La propina es constante; la diferencia proviene del gasto: al gastar menos, el ahorro semanal sube."),
        4: ("Ahorrar primero: separar S/6 apenas recibe la propina.",
            "La regla de ahorrar primero convierte el ahorro en decisión fija y el resto en gasto disponible. Se admite cualquier regla equivalente."),
    }
    for i, (resp, jus) in just_e.items():
        rows.append((f"E-{i}", resp, jus))
    just_f = {
        1: ("Balance actual: 25 − (12 + 6 + 5) = S/2; con el recorte de golosinas ahorra S/6; meta de S/24 en 4 semanas.",
            "Gastos actuales: 23; balance: 2. Recortar golosinas de 5 a 1 libera S/4: ahorro de S/6 semanales. 24 ÷ 6 = 4 semanas."),
        2: ("Respuesta esperada",
            "(a) ahorro en casa sin interés (alcancía); (b) ahorro protegido en cuenta; (c) gasto impulsivo de deseo; (d) meta de mediano plazo; (e) deuda informal sin registro; (f) ingreso del capital ahorrado. Cada ítem debe justificarse."),
        3: ("Respuesta esperada",
            "Problema: dónde guardar un superávit de S/50 mensual. La alcancía es fácil pero no protege ni genera interés; el fiado es deuda, no ahorro; la cuenta protege, puede generar interés y frena el retiro impulsivo. Recomendación: depositar en la cuenta, dejando una pequeña parte en casa para gastos menores."),
        4: ("Respuesta esperada",
            "Ahorrar primero separa el ahorro como un compromiso fijo del presupuesto; ahorrar lo que sobra deja el ahorro al final, cuando casi nunca queda nada. La primera versión convierte el ahorro en decisión; la segunda, en casualidad."),
        5: ("Respuesta esperada",
            "Corto plazo: pocos días o semanas (un cuaderno): exige constancia inmediata. Largo plazo: años (los estudios superiores): exige depósitos constantes y paciencia; el interés ayuda a la meta grande. Se admite cualquier ejemplo propio equivalente."),
        6: ("Respuesta esperada",
            "El presupuesto fija primero el ahorro de la meta y ordena los deseos alrededor de ella; al registrar y revisar cada semana, la meta deja de ser un deseo y se vuelve un plan con fechas. Se admite cualquier conclusión equivalente con ejemplo propio."),
    }
    for i, (resp, jus) in just_f.items():
        rows.append((f"F-{i}", resp, jus))
    return rows

def cue_bloque_b_filas():
    return [
        ("El presupuesto se elabora antes de gastar y se revisa cada periodo.", "V"),
        ("La alcancía genera intereses como una cuenta de ahorros.", "F"),
        ("El ahorro es la parte del ingreso que no se gasta.", "V"),
        ("El interés simple de un depósito es igual sin importar el tiempo.", "F"),
        ("Una meta de ahorro completa indica monto, plazo y destino.", "V"),
        ("El fondo de emergencia puede usarse para deseos de fin de semana.", "F"),
        ("Registrar los gastos ayuda a descubrir dinero que se puede ahorrar.", "V"),
        ("Si el balance del mes es déficit, la familia puede ahorrar ese mes sin ajustes.", "F"),
    ]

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
    b.append('    <p>Las tres prácticas evalúan los mismos aprendizajes (elaboración del presupuesto por pasos, definición de metas de ahorro con monto, plazo y destino, cálculo del ahorro acumulado y del interés simple básico, comparación entre alcancía y cuenta de ahorros, y hábitos como ahorrar primero y registrar los gastos) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Todas las cifras de presupuesto y ahorro son hipotéticas y sirven para practicar los cálculos del tema; no representan estadísticas oficiales. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir la alcancía con la cuenta de ahorros, ahorrar lo que sobra, usar el fondo de emergencia para deseos y olvidar el plazo de la meta.</p>\n')
    b.append('  </section>\n')
    return "".join(b), dist
