#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 12 de 2.º de secundaria — Crédito y tasas de interés:
separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "12"
NOMBRE = "Crédito y tasas de interés"
CARPETA = "12_CREDITO_Y_TASAS_DE_INTERES"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El flujo del crédito y sus elementos.</strong> La entidad entrega hoy el principal al prestatario; este devuelve en cuotas periódicas que reúnen capital e interés. La tasa y el plazo ordenan el pago, y la SBS supervisa que la entidad informe sus tasas con claridad. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="360" viewBox="0 0 700 360" role="img" aria-label="Flujo del crédito con sus elementos">
        <defs>
          <marker id="m12a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="120" width="180" height="120" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="130" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">ENTIDAD</text>
        <text x="130" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">banco o caja</text>
        <text x="130" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">autorizada por la SBS</text>
        <text x="130" y="222" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">entrega el principal</text>
        <rect x="260" y="110" width="180" height="140" rx="9" fill="#fff7ec" stroke="#8a5a13" stroke-width="2"/>
        <text x="350" y="136" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">TASA Y PLAZO</text>
        <text x="350" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">la TEA informa el costo anual</text>
        <text x="350" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">el plazo ordena las cuotas</text>
        <text x="350" y="194" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">la garantía respalda</text>
        <text x="350" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">las reglas del préstamo</text>
        <rect x="480" y="120" width="180" height="120" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="570" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">PRESTATARIO</text>
        <text x="570" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">familia, emprendedor,</text>
        <text x="570" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">empresa que necesita</text>
        <text x="570" y="208" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">dinero para producir</text>
        <line x1="220" y1="160" x2="256" y2="160" stroke="#1f3a5f" stroke-width="2.2" marker-end="url(#m12a)"/>
        <text x="238" y="146" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#1f3a5f">principal hoy</text>
        <line x1="476" y1="210" x2="444" y2="210" stroke="#3c6e3c" stroke-width="2.2" marker-end="url(#m12a)"/>
        <text x="460" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#3c6e3c">cuotas: capital + interés</text>
        <rect x="40" y="30" width="620" height="46" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="350" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">SBS — SUPERVISIÓN DE LAS ENTIDADES QUE PRESTAN</text>
        <text x="350" y="68" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">exige información clara de las tasas para que el cliente compare antes de firmar</text>
        <text x="350" y="322" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: el crédito no es dinero extra; es dinero futuro comprometido con interés.</text>
        <text x="350" y="342" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema ilustrativo para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Cómo se calcula el interés simple, paso a paso (datos de estudio).</strong> La fórmula I = C × i × t multiplica el capital por la tasa por el tiempo. Ejemplo: S/400 al 1.5% mensual durante 5 meses generan S/30 de interés; el total a pagar es S/430. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="380" viewBox="0 0 700 380" role="img" aria-label="Pasos del cálculo del interés simple">
        <rect x="160" y="20" width="380" height="64" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="350" y="48" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" font-weight="bold" fill="#1f3a5f">I = C × i × t</text>
        <text x="350" y="70" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">interés = capital × tasa × tiempo</text>
        <line x1="350" y1="84" x2="350" y2="104" stroke="#1f3a5f" stroke-width="1.8"/>
        <rect x="30" y="110" width="150" height="92" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="105" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">paso 1: el capital</text>
        <text x="105" y="154" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">C = S/400</text>
        <text x="105" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">el monto recibido</text>
        <text x="105" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">hoy</text>
        <rect x="195" y="110" width="150" height="92" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="270" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">paso 2: la tasa</text>
        <text x="270" y="154" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">i = 1.5% mensual</text>
        <text x="270" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">como decimal: 0.015</text>
        <text x="270" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">por período</text>
        <rect x="360" y="110" width="150" height="92" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="435" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#5b3d86">paso 3: el tiempo</text>
        <text x="435" y="154" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">t = 5 meses</text>
        <text x="435" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">los períodos que</text>
        <text x="435" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">corren</text>
        <rect x="525" y="110" width="150" height="92" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="600" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">paso 4: multiplicar</text>
        <text x="600" y="154" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">I = 400 × 0.015 × 5</text>
        <text x="600" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">I = S/30</text>
        <text x="600" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">el costo</text>
        <rect x="120" y="230" width="460" height="70" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="2"/>
        <text x="350" y="258" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">Total a pagar = capital + interés</text>
        <text x="350" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">S/400 + S/30 = S/430, repartidos en las cuotas del plazo</text>
        <rect x="60" y="318" width="580" height="40" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="350" y="336" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Nota escolar: los contratos reales usan métodos propios; el interés simple es la base para entender el costo.</text>
        <text x="350" y="352" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">Cifras de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema 11 presentó el sistema financiero como el puente entre ahorradores y prestatarios, y definió el interés como el precio del dinero ajeno. Ahora surge la pregunta que todo prestatario debe hacerse: ¿cuánto cuesta, en cifras, usar ese dinero? El <strong>crédito</strong> permite recibir hoy un monto —para ampliar la bodega, comprar una cocina o construir el cuarto de la familia— y devolverlo más adelante en cuotas; la <strong>tasa de interés</strong> es la medida que traduce ese costo a porcentajes comparables.",
        "En Piura la pregunta se ve en la calle: el letrero del local que anuncia «crédito fácil», la tarjeta de la mamá, el microcrédito del mototaxi. Saber leer la tasa, calcular el interés simple y comprobar que la cuota quepa en el presupuesto es educación económica aplicada: diferencia un crédito que impulsa la producción de un préstamo que asfixia el bolsillo. Este tema entrega las herramientas para esa lectura prudente.",
    ]
    proposito = [
        "Explicar qué es el crédito y reconocer sus elementos: capital o principal, plazo, tasa de interés, cuota y garantía.",
        "Calcular el interés simple en situaciones cotidianas con la fórmula I = C × i × t.",
        "Comparar ofertas de crédito usando la TEA y reconocer los principales tipos de crédito del Perú.",
        "Aplicar reglas de prudencia para evitar el sobreendeudamiento y cuidar el historial de pago.",
    ]
    desarrollo = [
        ("3.1 El crédito: usar hoy el dinero de mañana", [
            "El <strong>crédito</strong> es el acuerdo por el cual una entidad entrega hoy dinero o un bien, y el cliente se compromete a devolver más adelante en pagos periódicos. Sus <strong>elementos</strong> son cinco: el <strong>capital o principal</strong>, que es el monto recibido; el <strong>plazo</strong>, el tiempo acordado para devolver; la <strong>tasa de interés</strong>, el costo expresado en porcentaje; la <strong>cuota</strong>, el pago periódico que reúne capital e interés; y la <strong>garantía</strong>, el respaldo que se entrega por el crédito, como la vivienda en un préstamo hipotecario.",
            "Un crédito bien elegido <strong>financia la producción</strong>: las herramientas del taller, la ampliación de la bodega, el capital de trabajo antes de la cosecha. Un crédito impulsivo solo traslada el deseo de hoy al apuro de mañana. La idea central es esta: el crédito no es dinero extra, es <strong>dinero futuro comprometido</strong>: cada cuota viene del ingreso de los meses siguientes.",
        ]),
        ("3.2 La tasa de interés: medir el costo del dinero", [
            "La <strong>tasa de interés</strong> expresa el costo del dinero en el tiempo como un porcentaje del capital: si la tasa mensual es 2%, cada S/100 prestado cuesta S/2 por mes. En el país, el Banco Central de Reserva fija su <strong>tasa de referencia</strong> de política monetaria, que influye en las tasas del mercado; y las entidades supervisadas deben informar sus tasas con claridad para que el cliente compare.",
            "Para comparar ofertas se usa la <strong>TEA</strong> (tasa efectiva anual): expresa el costo o rendimiento de la operación en base anual, de modo que dos entidades pueden compararse en la misma unidad. En los créditos, la comparación completa considera además la <strong>TCEA</strong> (tasa de costo efectivo anual), que incluye comisiones y gastos. Por eso la regla escolar es doble: comparar siempre la tasa anual y leer el contrato antes de firmar.",
        ]),
        ("3.3 El interés simple: calcular con la fórmula", [
            "El <strong>interés simple</strong> se calcula con la fórmula <strong>I = C × i × t</strong>: el capital (C) multiplicado por la tasa de cada período (i, escrita como decimal) por el número de períodos (t). El <strong>total a pagar</strong> es el capital más el interés. Si el plazo se alarga con la misma tasa, el interés total aumenta, porque multiplica por más tiempo; si la tasa sube con el mismo plazo, también aumenta.",
            "Ejemplo de estudio: S/400 al 1.5% mensual durante 5 meses. Aquí C = 400, i = 0.015 y t = 5, de modo que I = 400 × 0.015 × 5 = S/30, y el total a pagar es S/430, repartido en las cuotas. Los contratos reales usan métodos propios de cada entidad; el interés simple es la base escolar para entender de dónde sale el costo.",
        ]),
        ("3.4 Los tipos de crédito en el Perú", [
            "Según su destino, los créditos más conocidos del Perú son el <strong>crédito de consumo</strong>, para bienes durables del hogar como una cocina o un televisor; el <strong>crédito hipotecario</strong>, para comprar o construir vivienda, con la casa como garantía; el <strong>crédito empresarial</strong>, que financia la producción y el capital de trabajo de las bodegas y talleres; la <strong>tarjeta de crédito</strong>, que permite pagar compras hoy y cancelar en la fecha indicada; y el <strong>microcrédito</strong>, de montos pequeños para los pequeños emprendedores, ofrecido por cajas y microfinancieras.",
            "También se clasifican según la garantía —con garantía, como el hipotecario, o sin garantía, según el historial del cliente— y según la moneda, en soles o en dólares; pedir en dólares implica cuidar la variación del tipo de cambio. Elegir el tipo correcto depende de la necesidad: no se financia una casa con una tarjeta, ni una herramienta con un hipotecario.",
        ]),
        ("3.5 Prudencia: cuota, presupuesto e historial", [
            "La regla de estudio de la educación financiera sugiere que la suma de cuotas no supere cerca de <strong>un tercio del ingreso neto</strong> mensual. Cuando las cuotas superan lo que el ingreso puede atender, hay <strong>sobreendeudamiento</strong>: sus señales son los atrasos repetidos, los pagos que consumen más de la mitad del ingreso y la costumbre de pedir un crédito nuevo para pagar el anterior.",
            "Además, el historial de pagos del cliente se registra en las <strong>centrales de riesgo</strong>: pagar puntual cuida ese registro y abre mejores condiciones en el futuro; atrasar lo encarece o lo cierra. Antes de firmar: comparar la TEA entre entidades autorizadas, leer el contrato completo y comprobar que la entidad esté en la lista pública de la SBS. La prudencia también es parte de la educación económica.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. Los elementos del crédito",
        ["Elemento", "Qué es", "Ejemplo de estudio"],
        [20, 42, 38],
        [
            ("Capital o principal", "Monto que se recibe prestado y se devuelve.", "S/2,000 para ampliar la bodega."),
            ("Plazo", "Tiempo acordado para devolver en cuotas.", "Doce meses."),
            ("Tasa de interés", "Porcentaje que expresa el costo del dinero en el tiempo.", "24% de TEA (dato de estudio)."),
            ("Cuota", "Pago periódico que cubre capital e interés.", "S/210 cada mes."),
            ("Garantía", "Respaldo que se entrega por el crédito.", "La propia vivienda en el hipotecario."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Tipos de crédito en el Perú",
            ["Tipo", "Para qué sirve", "Ejemplo cotidiano"],
            [24, 40, 36],
            [
                ("Crédito de consumo", "Comprar bienes durables del hogar.", "Una cocina pagada en cuotas."),
                ("Crédito hipotecario", "Comprar o construir vivienda, con garantía hipotecaria.", "El cuarto propio que la familia construye."),
                ("Crédito empresarial", "Financiar la producción y el negocio.", "El capital de trabajo de la bodega."),
                ("Tarjeta de crédito", "Pagar compras hoy y cancelar en la fecha indicada.", "La compra del mercado de la mamá."),
                ("Microcrédito", "Montos pequeños para pequeños emprendedores.", "El crédito del mototaxi o del taller."),
            ]),
        (
            "Cuadro comparativo 3. El interés simple en acción (datos de estudio)",
            ["Capital (C)", "Tasa mensual (i)", "Plazo (t)", "Interés (I = C × i × t)", "Total a pagar"],
            [18, 20, 16, 24, 22],
            [
                ("S/200", "2%", "3 meses", "S/12", "S/212"),
                ("S/500", "2%", "2 meses", "S/20", "S/520"),
                ("S/1,000", "1.5%", "4 meses", "S/60", "S/1,060"),
            ]),
        (
            "Cuadro comparativo 4. Crédito prudente frente a sobreendeudamiento (datos de estudio)",
            ["Crédito prudente", "Alerta de sobreendeudamiento"],
            [50, 50],
            [
                ("La cuota cabe en el presupuesto, cerca de un tercio del ingreso o menos.", "Las cuotas consumen más de la mitad del ingreso."),
                ("Se comparó la TEA entre entidades autorizadas.", "Se firmó sin leer la tasa ni el contrato."),
                ("El pago es puntual y el historial se cuida.", "Se pide un crédito nuevo para pagar el anterior."),
                ("El crédito financia producción o una necesidad clara.", "El crédito cubre compras impulsivas repetidas."),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: el cuadro 4 muestra que el costo real de un crédito no está solo en la tasa, sino en la relación entre la cuota y el ingreso. Dos créditos con la misma TEA pueden comportarse distinto si el plazo cambia: más plazo alivia la cuota mensual pero aumenta el tiempo en que el interés corre. Por eso el pedido prudente compara tasa, plazo y presupuesto al mismo tiempo, y financia producción o necesidades claras en lugar de compras impulsivas.",
    ]
    peru = [
        "En el Perú, las entidades que ofrecen créditos están supervisadas por la SBS, que exige información clara de las tasas y mantiene comparaciones públicas para que el cliente elija; el BCRP fija la tasa de referencia de su política monetaria, que influye en el costo del dinero del mercado. La educación financiera oficial recomienda leer el contrato completo, comparar la TEA y —en los créditos— la TCEA, y comprobar la autorización de la entidad en la lista pública antes de firmar.",
    ]
    piura = [
        "Piura permite practicar la lectura prudente a la vuelta de la escuela: agencias de bancos y de cajas —como la caja municipal de la región— operan alrededor del mercado y de los distritos, y en la misma calle pueden ofrecerse tasas distintas para el mismo pedido. El ejercicio del estudiante es triple: comparar la TEA entre dos agencias, calcular el interés simple de un pedido pequeño y comprobar que la cuota quepa en el ingreso de la familia. Así, el letrero de «crédito fácil» deja de ser una tentación y se vuelve un caso de análisis.",
    ]
    ejercicios = [
        ejercicio_res(1, "Calcular el interés simple",
                      "El taller pide S/400 al 1.5% mensual por 5 meses. Calcule el interés simple y el total a pagar.",
                      ["Identifique los datos: C = 400, i = 0.015, t = 5.",
                       "Aplique la fórmula: I = C × i × t = 400 × 0.015 × 5 = S/30.",
                       "Sume: total a pagar = 400 + 30 = S/430."],
                      "El interés simple es S/30 y el total a pagar es S/430, repartido en las cuotas del plazo."),
        ejercicio_res(2, "Comparar dos ofertas con la TEA",
                      "Para ampliar la bodega se ofrecen dos créditos del mismo monto: oferta A con 24% de TEA y oferta B con 30% de TEA, ambas de entidades autorizadas. ¿Cuál conviene y por qué?",
                      ["La TEA expresa el costo anual: a mayor TEA, mayor costo por la misma deuda.",
                       "La oferta A tiene menor TEA, así que el costo total del préstamo es menor.",
                       "Conviene revisar además la cuota frente al ingreso y las comisiones del contrato."],
                      "Conviene la oferta A: con la misma deuda, la TEA menor implica un costo total menor; ambas entidades están autorizadas, así que la comparación es válida."),
        ejercicio_res(3, "¿Cabe la cuota en el presupuesto?",
                      "El emprendedor gana S/1,200 al mes y le ofrecen una cuota de S/500. ¿Qué aconseja la regla del tercio?",
                      ["Calcule la proporción: 500 ÷ 1,200 ≈ 0.417, es decir, cerca del 41.7% del ingreso.",
                       "La regla de estudio sugiere no superar cerca de un tercio, alrededor del 33.3%.",
                       "La cuota supera la regla: conviene ampliar el plazo comparando el costo total, reducir el monto o no tomar el crédito."],
                      "La cuota consume cerca del 41.7% del ingreso, por encima de la regla del tercio: antes de firmar, conviene revisar el plazo o el monto."),
        ejercicio_res(4, "El valor de pagar a tiempo",
                      "Dos emprendedores pidieron el mismo crédito; uno paga puntual y el otro acumula atrasos. ¿Qué consecuencias trae cada conducta?",
                      ["El historial de pagos se registra en las centrales de riesgo.",
                       "El cliente puntual cuida su registro: el próximo crédito llega más fácil y en mejores condiciones.",
                       "El cliente con atrasos enfrenta créditos más caros o negados, y cuotas de penalidad."],
                      "Pagar a tiempo es una inversión invisible: cuida el historial y abarata los créditos futuros."),
    ]
    sintesis = [
        "El crédito es dinero que se recibe hoy y se devuelve más adelante en cuotas, con capital e interés.",
        "La tasa de interés mide el costo del dinero en el tiempo; la TEA permite comparar ofertas anuales entre entidades.",
        "El interés simple se calcula con I = C × i × t: capital, tasa y tiempo.",
        "En el Perú existen créditos de consumo, hipotecarios, empresariales, tarjetas y microcréditos, ofrecidos por entidades supervisadas por la SBS.",
        "La prudencia evita el sobreendeudamiento: la cuota cabe en el presupuesto, se compara la tasa y se paga a tiempo.",
    ]
    glosario = [
        ("Crédito", "Dinero o bien que se recibe hoy y se devuelve más adelante en cuotas, con interés."),
        ("Capital o principal", "Monto que se recibe prestado y se devuelve."),
        ("Plazo", "Tiempo acordado para devolver el crédito."),
        ("Tasa de interés", "Porcentaje que expresa el costo del dinero en el tiempo."),
        ("TEA", "Tasa efectiva anual: base para comparar el costo de las operaciones."),
        ("TCEA", "Tasa de costo efectivo anual del crédito: incluye comisiones y gastos."),
        ("Interés", "Pago por el uso del dinero ajeno."),
        ("Interés simple", "Interés que se calcula con I = C × i × t."),
        ("Cuota", "Pago periódico que cubre capital e interés."),
        ("Garantía", "Respaldo que se entrega por el crédito, como la vivienda."),
        ("Crédito de consumo", "Financia bienes durables del hogar."),
        ("Crédito hipotecario", "Financia vivienda, con garantía hipotecaria."),
        ("Crédito empresarial", "Financia la producción y el negocio."),
        ("Tarjeta de crédito", "Permite pagar compras hoy y cancelar en la fecha indicada."),
        ("Microcrédito", "Crédito de montos pequeños para pequeños emprendedores."),
        ("Sobreendeudamiento", "Situación en que las cuotas superan la capacidad de pago."),
        ("Central de riesgos", "Donde se registra el historial de pagos del cliente."),
        ("Tasa de referencia", "Tasa de política monetaria que fija el BCRP."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre ahorro, inversión y el sistema financiero.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre ahorro, interés y crédito.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de dinero, interés e instituciones financieras.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de dinero y política monetaria.",
        "Superintendencia de Banca, Seguros y AFP (SBS). Información sobre comparación de tasas de interés y educación financiera (referencia institucional general).",
        "Banco Central de Reserva del Perú (BCRP). Notas informativas sobre la tasa de referencia de política monetaria (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/B: 4/C: 4/D: 3)
# =====================================================================
CUE_A = [
    ("El crédito consiste en:", "guardar el dinero sin usarlo nunca.",
     "recibir un subsidio del Estado.",
     "recibir hoy dinero o un bien y devolverlo más adelante en cuotas, con interés.",
     "vender productos sin comprobante.", "C"),
    ("El monto que se recibe prestado y se devuelve se llama:", "capital o principal.",
     "garantía.",
     "cuota.",
     "TEA.", "A"),
    ("La tasa de interés expresa:", "el nombre de la entidad.",
     "el destino del crédito.",
     "la fecha de fundación de la agencia.",
     "el costo del dinero en el tiempo, en porcentaje.", "D"),
    ("La TEA sirve para:", "comparar ofertas de crédito entre entidades en base anual.",
     "medir el peso del local.",
     "calcular la altura del edificio.",
     "contar los clientes del mes.", "B"),
    ("Con interés simple, S/200 al 2% mensual durante 3 meses generan un interés de:", "S/6.",
     "S/20.",
     "S/12.",
     "S/200.", "C"),
    ("El crédito hipotecario se usa sobre todo para:", "comprar o construir vivienda.",
     "comprar golosinas.",
     "pagar el pasaje diario.",
     "financiar una fiesta.", "A"),
    ("La tarjeta de crédito permite:", "robar dinero de la entidad.",
     "olvidar las deudas.",
     "pagar sin registrar nada.",
     "pagar compras hoy y cancelarlas en la fecha indicada.", "D"),
    ("El microcrédito está dirigido a:", "las grandes corporaciones.",
     "los pequeños emprendedores.",
     "los ministerios.",
     "las embajadas.", "B"),
    ("La garantía de un crédito es:", "una fiesta de celebración.",
     "un regalo de la entidad.",
     "el respaldo que se entrega por el crédito.",
     "el horario de atención.", "C"),
    ("Hay sobreendeudamiento cuando:", "las cuotas superan lo que el ingreso puede atender.",
     "el negocio crece mucho.",
     "se ahorra cada mes.",
     "la TEA es baja.", "A"),
    ("Pagar las cuotas a tiempo:", "no tiene ningún efecto.",
     "cancela la supervisión de la SBS.",
     "aumenta la garantía.",
     "cuida el historial del cliente en las centrales de riesgo.", "D"),
    ("La SBS, en materia de créditos:", "presta a las bodegas del barrio.",
     "supervisa a las entidades y publica información para comparar tasas.",
     "cobra las cuotas de los clientes.",
     "fabrica tarjetas de crédito.", "B"),
    ("Antes de firmar un crédito conviene:", "firmar sin leer, por confianza.",
     "pedirlo a un vecino sin papeles.",
     "comparar la TEA, leer el contrato y comprobar que la entidad esté autorizada.",
     "pagar un adelanto a un desconocido.", "C"),
    ("La ganancia del intermediario financiero proviene de:", "la diferencia entre lo que paga por los depósitos y lo que cobra por los créditos.",
     "la venta de golosinas en la agencia.",
     "los regalos de los clientes.",
     "la fabricación de monedas.", "B"),
]

def filas_b():
    return [
        ("El crédito permite usar hoy un bien o un dinero y pagarlo más adelante.", "V"),
        ("La tasa de interés se expresa en soles, no en porcentajes.", "F"),
        ("La TEA permite comparar el costo anual de ofertas de distintas entidades.", "V"),
        ("En el interés simple solo se paga el interés, nunca el capital.", "F"),
        ("El crédito hipotecario se destina sobre todo a la vivienda.", "V"),
        ("Si las cuotas consumen más de la mitad del ingreso, no hay ningún problema.", "F"),
        ("Pagar a tiempo cuida el historial del cliente en las centrales de riesgo.", "V"),
        ("La entidad puede entregar un crédito sin revisar la capacidad de pago del cliente.", "F"),
    ]

items_c = [
    "El monto que se recibe prestado se llama capital o " + LINEA() + ".",
    "El pago por el uso del dinero ajeno es el " + LINEA() + ".",
    "La " + LINEA() + " expresa el costo anual del crédito y permite comparar ofertas.",
    "En el interés simple, el interés se calcula con I = C × i × " + LINEA() + ".",
    "El crédito para comprar o construir vivienda se llama crédito " + LINEA() + ".",
    "Cuando las cuotas superan lo que el ingreso puede atender, hay " + LINEA() + ".",
]

pares_d = [
    ("Capital o principal ( )", "A. Pago periódico que cubre capital e interés."),
    ("Tasa de interés ( )", "B. Tasa efectiva anual: base para comparar ofertas."),
    ("TEA ( )", "C. Respaldo que se entrega por el crédito."),
    ("Cuota ( )", "D. Monto que se recibe prestado y se devuelve."),
    ("Garantía ( )", "E. Porcentaje que mide el costo del dinero en el tiempo."),
    ("Sobreendeudamiento ( )", "F. Situación en que las cuotas superan la capacidad de pago."),
]

bloque_e = (
    "Tabla 1. Dos ofertas para ampliar la bodega (datos de estudio, montos redondeados)",
    ["Oferta", "Monto", "TEA", "Cuota mensual (12 meses)", "Entidad autorizada por la SBS"],
    [
        ("A", "S/2,000", "24%", "S/210", "Sí"),
        ("B", "S/2,000", "30%", "S/220", "Sí"),
    ],
    [
        "¿Qué oferta conviene al emprendedor y por qué?",
        "¿Qué significa TEA y qué permite comparar?",
        "Si el ingreso mensual del emprendedor es S/600, ¿la cuota de la oferta A cabe en la regla del tercio? Explique.",
        "¿Quién supervisa a las entidades y dónde se comprueba su autorización?",
    ])

items_f = [
    "(Leer) Con la Tabla 1, explique qué oferta conviene y qué dos datos se compararon.",
    "(Clasificar) Clasifique por destino: comprar una cocina, comprar vivienda, ampliar la bodega, pagar en la tienda con plástico.",
    "(Caso) La familia ya paga dos créditos y las cuotas consumen más de la mitad del ingreso. Identifique el problema, proponga dos alternativas y redacte una conclusión.",
    "(Razonar) ¿Por qué el crédito «no es dinero gratis», aunque el letrero lo sugiera?",
    "(Diferenciar) Diferencia capital y cuota, y tasa de interés y TEA.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre el uso prudente del crédito.",
]

just_b = {
    1: ("V", "Esa es la definición del crédito: uso hoy, pago en el futuro."),
    2: ("F", "Es un porcentaje. Corrección: la tasa expresa el costo del dinero como porcentaje del capital."),
    3: ("V", "La base anual es la unidad común para comparar ofertas entre entidades."),
    4: ("F", "Se paga también el capital. Corrección: la cuota reúne capital e interés; el total a pagar suma los dos."),
    5: ("V", "Es su destino principal, con la vivienda como garantía frecuente."),
    6: ("F", "Es una alerta. Corrección: cuando las cuotas superan cerca de un tercio del ingreso hay riesgo de sobreendeudamiento."),
    7: ("V", "El registro puntual abre mejores condiciones en los créditos futuros."),
    8: ("F", "Debe evaluarla. Corrección: la entidad revisa la capacidad de pago antes de aprobar; es parte de su prudencia."),
}

just_c = [
    ("principal", "El otro nombre del capital: el monto prestado."),
    ("interés", "El precio del dinero ajeno."),
    ("TEA", "Tasa efectiva anual: base para comparar ofertas."),
    ("t", "El tiempo: capital, tasa y tiempo multiplicados."),
    ("hipotecario", "Con la vivienda como garantía frecuente."),
    ("sobreendeudamiento", "Las cuotas superan la capacidad de pago."),
]

d_resp = ("1-D; 2-E; 3-B; 4-A; 5-C; 6-F",
          "Clave completa: capital (D), tasa de interés (E), TEA (B), cuota (A), garantía (C), sobreendeudamiento (F). Cada letra se usa una sola vez.")

just_e = {
    1: ("La oferta A, porque con el mismo monto su TEA es menor.",
        "La TEA menor implica un costo total menor por la misma deuda; ambas entidades están autorizadas, así que la comparación es válida."),
    2: ("Tasa efectiva anual: expresa el costo de la operación en base anual.",
        "Permite comparar ofertas de distintas entidades en una misma unidad, sin dejarse confundir por anuncios."),
    3: ("No: S/210 de S/600 son cerca del 35%, por encima de un tercio.",
        "La regla de estudio sugiere no superar cerca de un tercio del ingreso; convendría un plazo mayor con cuota menor o un monto menor, comparando siempre el costo total."),
    4: ("La SBS, y la autorización se comprueba en su lista pública.",
        "La SBS autoriza y supervisa a las entidades; la lista pública es gratuita y confirma que la entidad opera legalmente."),
}

just_f = {
    1: ("Respuesta esperada",
        "Conviene la A: mismo monto, menor TEA y menor cuota. Se compararon el costo anual (TEA) y la cuota mensual; ambas entidades están autorizadas."),
    2: ("Respuesta esperada",
        "Cocina: crédito de consumo. Vivienda: crédito hipotecario. Ampliar la bodega: crédito empresarial. Pagar con plástico en la tienda: tarjeta de crédito."),
    3: ("Respuesta esperada",
        "Problema: sobreendeudamiento. Alternativas: renegociar plazos o consolidar los créditos en uno con cuota menor; recortar gastos hasta ordenar el presupuesto. Conclusión: la suma de cuotas no debe superar la capacidad de pago. Se admite cualquier análisis equivalente."),
    4: ("Respuesta esperada",
        "Porque el dinero prestado se devuelve con interés: es dinero futuro comprometido. La entidad cobra por prestar y el tiempo también cuesta; «sin costo» solo existe si el contrato lo dice de verdad, y eso se lee antes de firmar."),
    5: ("Respuesta esperada",
        "El capital es el monto total prestado; la cuota es el pago periódico que lo devuelve con interés. La tasa de interés mide el costo en porcentaje; la TEA lo expresa en base anual para comparar ofertas."),
    6: ("Respuesta esperada",
        "El crédito prudente financia producción o necesidades claras, con la TEA comparada, la cuota dentro del presupuesto y pagos puntuales. Así el crédito impulsa el proyecto en lugar de asfixiar el bolsillo. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (elementos del crédito, tasa de interés y TEA, cálculo del interés simple con I = C × i × t, tipos de crédito del Perú y reglas de prudencia frente al sobreendeudamiento) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado de cálculo (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Los montos y las tasas de las tablas son datos de estudio, no estadísticas oficiales. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir capital con cuota, sumar la tasa sin considerar el tiempo y firmar sin comparar la TEA. El tema 13 estudia al consumidor y la informalidad económica.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
