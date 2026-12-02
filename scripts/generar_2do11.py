#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 11 de 2.º de secundaria — Sistema financiero e intermediarios
financieros: separata y cuestionario."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (OM, AP, LINEA, tabla_datos, ejercicio_res,
                        separata_body as sep_body, sol_cuest_rows)

NUM = "11"
NOMBRE = "Sistema financiero e intermediarios financieros"
CARPETA = "11_SISTEMA_FINANCIERO_E_INTERMEDIARIOS_FINANCIEROS"

# =====================================================================
# SEPARATA
# =====================================================================
def figura1_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. El flujo de la intermediación financiera.</strong> Las familias que ahorran entregan sus depósitos a la entidad financiera, y esta los coloca como créditos entre quienes necesitan dinero para producir o consumir. La SBS supervisa a las entidades para proteger a los depositantes. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="360" viewBox="0 0 700 360" role="img" aria-label="Flujo de la intermediación financiera">
        <defs>
          <marker id="m11a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="120" width="180" height="120" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="130" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">AHORRADORES</text>
        <text x="130" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">familias y negocios</text>
        <text x="130" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">que guardan dinero</text>
        <text x="130" y="222" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">entregan depósitos</text>
        <rect x="260" y="110" width="180" height="140" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="350" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">INTERMEDIARIO</text>
        <text x="350" y="160" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">banco, caja, financiera</text>
        <text x="350" y="182" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">recibe depósitos</text>
        <text x="350" y="200" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">y otorga créditos</text>
        <text x="350" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">el puente del dinero</text>
        <rect x="480" y="120" width="180" height="120" rx="9" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="570" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">PRESTATARIOS</text>
        <text x="570" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">emprendedores, familias,</text>
        <text x="570" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">empresas que necesitan</text>
        <text x="570" y="208" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">dinero para producir</text>
        <line x1="220" y1="180" x2="256" y2="180" stroke="#3c6e3c" stroke-width="2.2" marker-end="url(#m11a)"/>
        <text x="238" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#3c6e3c">depósito</text>
        <line x1="444" y1="180" x2="476" y2="180" stroke="#8a5a13" stroke-width="2.2" marker-end="url(#m11a)"/>
        <text x="460" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#8a5a13">crédito</text>
        <rect x="40" y="30" width="620" height="46" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="350" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">SBS — SUPERINTENDENCIA DE BANCA, SEGUROS Y AFP</text>
        <text x="350" y="68" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">autoriza a las entidades y supervisa que cuiden el dinero del público</text>
        <text x="350" y="322" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">Regla para recordar: quien ahorra presta sin saberlo; el intermediario conecta a los dos lados.</text>
        <text x="350" y="342" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema ilustrativo para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def figura2_sep():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Las entidades del sistema financiero peruano (visión escolar).</strong> Arriba, el Banco Central de Reserva del Perú maneja la moneda y no atiende al público; la SBS autoriza y supervisa. Abajo, las entidades que sí atienden al público: banca múltiple, cajas municipales —como Caja Piura—, cajas rurales, financieras y microfinancieras. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="380" viewBox="0 0 700 380" role="img" aria-label="Entidades del sistema financiero peruano">
        <defs>
          <marker id="m11b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="150" y="20" width="400" height="54" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="350" y="42" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">BCRP — BANCO CENTRAL DE RESERVA</text>
        <text x="350" y="62" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">maneja la moneda y la estabilidad: no ofrece cuentas al público</text>
        <rect x="150" y="90" width="400" height="46" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="350" y="110" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">SBS — AUTORIZA Y SUPERVISA A TODAS</text>
        <text x="350" y="128" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">revisa que cuiden el dinero de los depositantes</text>
        <line x1="350" y1="136" x2="350" y2="156" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m11b)"/>
        <rect x="40" y="160" width="200" height="130" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="140" y="186" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">BANCA MÚLTIPLE</text>
        <text x="140" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">las más grandes</text>
        <text x="140" y="224" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">todos los servicios:</text>
        <text x="140" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">ahorro, crédito, pagos</text>
        <text x="140" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">agencias en toda la ciudad</text>
        <rect x="250" y="160" width="200" height="130" rx="9" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="350" y="186" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">CAJAS MUNICIPALES</text>
        <text x="350" y="206" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">fuerza en su región</text>
        <text x="350" y="224" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">ahorro y crédito</text>
        <text x="350" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">cerca del barrio</text>
        <text x="350" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">Caja Piura, en Piura</text>
        <rect x="460" y="160" width="200" height="130" rx="9" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="560" y="186" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#5b3d86">FINANCIERAS Y</text>
        <text x="560" y="202" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#5b3d86">MICROFINANCIERAS</text>
        <text x="560" y="224" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">créditos pequeños</text>
        <text x="560" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">a emprendedores</text>
        <text x="560" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">también supervisadas</text>
        <rect x="40" y="306" width="620" height="46" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="350" y="326" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Regla de seguridad: solo se entrega dinero a entidades autorizadas por la SBS; la lista es pública y se consulta sin costo.</text>
        <text x="350" y="344" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">Propuestas de ganancias increíbles fuera de esa lista: señal de alerta.</text>
      </svg>
    </figure>'''


def separata_body():
    intro = [
        "El tema 01 contó cómo el trueque dio paso al dinero y el tema 09 de 1.º repasó sus funciones. Ahora aparece una pregunta cotidiana: ¿dónde guardan su dinero las familias y las tiendas? Muchas lo hacen en una entidad financiera; pocas lo guardan bajo el colchón, porque ahí no genera nada y puede perderse. Y del otro lado están quienes necesitan dinero para producir: la dependienta que quiere ampliar su puesto, el agricultor que necesita semillas, la familia que construirá su cuarto. El <strong>sistema financiero</strong> es el puente entre esos dos grupos.",
        "En Piura la intermediación se ve en cada barrio: la agencia de la caja municipal cerca del mercado, la tarjeta que paga el pasaje, el QR en la bodega de la esquina. Comprender quiénes son los intermediarios, qué servicios ofrecen y quién los supervisa es parte de la educación económica del ciudadano: protege el ahorro de la familia y evita las ofertas de dinero fácil que terminan en pérdidas.",
    ]
    proposito = [
        "Explicar qué es el sistema financiero y por qué existe la intermediación financiera.",
        "Describir el papel del depósito y del crédito como las dos caras del intermediario.",
        "Identificar las entidades del sistema financiero peruano y el papel del BCRP y de la SBS.",
        "Reconocer los servicios financieros de uso diario y las reglas de seguridad del ahorro.",
    ]
    desarrollo = [
        ("3.1 Ahorradores y prestatarios: la necesidad de encontrarse", [
            "En toda economía conviven dos grupos. Los <strong>ahorradores</strong> reciben más dinero del que gastan y buscan dónde guardarlo con seguridad: la familia que aparta S/50 cada semana, la tienda que junta capital para el inventario. Los <strong>prestatarios</strong> necesitan dinero que aún no tienen: el emprendedor que amplía su bodega, el agricultor que compra semillas antes de la cosecha, la familia que construirá su cuarto. El uno tiene el dinero sin usarlo hoy; el otro lo necesita hoy para mañana producir más.",
            "Sin un puente entre ambos, el ahorro queda dormido y la producción se frena. Ese puente es la <strong>intermediación financiera</strong>: las entidades especializadas reciben el dinero de los ahorradores (<strong>depósitos</strong>) y lo colocan entre quienes lo necesitan (<strong>créditos</strong>). El ahorrador presta sin saberlo, a través de la entidad; el prestatario recibe dinero que en realidad es el ahorro de muchas familias.",
        ]),
        ("3.2 La intermediación financiera y el interés", [
            "¿Por qué las familias entregan su dinero a una entidad en lugar de guardarlo en casa? Primero, por <strong>seguridad</strong>: la bóveda y los sistemas de la entidad protegen mejor que un cajón. Segundo, por el <strong>interés</strong>: la entidad paga una recompensa por el depósito, porque usa ese dinero para prestar. ¿Y por qué el prestatario acepta pagar interés? Porque recibe hoy el dinero que le permite producir o resolver, y pagará con lo que ese dinero le ayude a generar. El <strong>interés</strong> es, en términos sencillos, el <strong>precio del dinero ajeno</strong>: lo recibe el ahorrador por prestar y lo paga el prestatario por usar. El detalle de las tasas de interés se estudiará a fondo en el tema 12.",
            "La entidad no regala nada: obtiene su ganancia de la diferencia entre lo que paga por los depósitos y lo que cobra por los créditos. Para que ese circuito funcione con confianza, alguien debe vigilar que la entidad sea sólida y honesta. Esa vigilancia es la supervisión.",
        ]),
        ("3.3 Las entidades del sistema financiero peruano", [
            "El sistema financiero peruano tiene varias clases de entidades que atienden al público. La <strong>banca múltiple</strong> reúne a las entidades más grandes y ofrece la gama completa de servicios: ahorro, crédito, transferencias y pagos en todo el país. Las <strong>cajas municipales</strong> nacieron para acercar el ahorro y el crédito a las ciudades de provincia y concentran su fuerza en su región: en Piura funciona la <strong>Caja Piura</strong>, presente en mercados, barrios y distritos. Las <strong>financieras y microfinancieras</strong> se especializan en créditos pequeños para emprendedores, y las <strong>cajas rurales</strong> atienden zonas agrícolas.",
            "Fuera del público están dos instituciones clave. El <strong>Banco Central de Reserva del Perú (BCRP)</strong> es el banco central: administra las reservas internacionales y cuida la estabilidad de la moneda; no ofrece cuentas de ahorro ni atiende al público. La <strong>Superintendencia de Banca, Seguros y AFP (SBS)</strong> es la autoridad que <strong>autoriza</strong> el funcionamiento de las entidades y las <strong>supervisa</strong> permanentemente: revisa que cuiden el dinero de los depositantes. Toda entidad que opera con autorización de la SBS aparece en una lista pública, que se consulta sin costo.",
        ]),
        ("3.4 Los servicios para la familia y para la empresa", [
            "El intermediario ofrece servicios de dos direcciones. Para el ahorro: la <strong>cuenta de ahorros</strong>, que permite depositar y retirar con seguridad y genera intereses; el <strong>depósito a plazo fijo</strong>, donde el dinero se deja guardado un tiempo acordado a cambio de un interés mayor. Para el financiamiento: los <strong>créditos</strong>, montos que la entidad presta y el cliente devuelve en plazos con interés. Y para el movimiento diario: <strong>pagos y transferencias</strong>, cada vez más digitales: tarjetas, aplicaciones y pagos con código QR en bodegas y ferias, como los que hoy se ven en el centro de Piura.",
            "Cada servicio responde a una situación distinta. La dependienta que junta ventas usa la cuenta de ahorros; la familia con meta anual usa el plazo fijo; el emprendedor pide un crédito para ampliar; el joven paga su pasaje con QR. Elegir el servicio correcto es una decisión económica diaria.",
        ]),
        ("3.5 La supervisión y el ahorro protegido", [
            "La confianza es el insumo más valioso del sistema financiero. Por eso la SBS <strong>autoriza</strong> a las entidades y las <strong>supervisa</strong>: revisa sus cuentas, su capital y su forma de operar. Además, existe el <strong>Fondo de Seguro de Depósitos</strong>, que cubre una parte de los depósitos de cada cliente hasta un límite establecido si una entidad autorizada entra en problemas: es una capa adicional de protección para el pequeño ahorrador.",
            "La regla de seguridad del ciudadano es simple: solo se entrega dinero a entidades <strong>autorizadas por la SBS</strong>, y se desconfía de propuestas que prometen ganancias increíbles, cobran adelantado o funcionan fuera de la lista pública. Las llamadas pirámides y las entidades no autorizadas no tienen supervisión ni protección alguna: quien deposita ahí puede perder todo. La prudencia también es parte de la educación económica.",
        ]),
    ]
    cuadro1 = (
        "Cuadro comparativo 1. El depósito frente al crédito",
        ["Aspecto", "Depósito (ahorro)", "Crédito (préstamo)"],
        [22, 39, 39],
        [
            ("Quién entrega el dinero", "El ahorrador, a la entidad.", "La entidad, al prestatario."),
            ("Quién lo recibe", "La entidad financiera.", "El emprendedor, la familia o la empresa."),
            ("A favor de quién corre el interés", "Del ahorrador: la entidad paga por usar su dinero.", "De la entidad: el cliente paga por usar el dinero."),
            ("Ejemplo", "La cuenta de ahorros de la dependienta.", "El préstamo para ampliar la bodega."),
        ])
    cuadros = [
        (
            "Cuadro comparativo 2. Entidades del sistema financiero peruano",
            ["Entidad", "Característica principal", "Ejemplo o referencia"],
            [26, 40, 34],
            [
                ("Banca múltiple", "Las más grandes: todos los servicios en todo el país.", "Bancos con agencias en cada ciudad."),
                ("Caja municipal", "Fuerza en su región: ahorro y crédito cerca del barrio.", "Caja Piura, en Piura."),
                ("Financiera y microfinanciera", "Créditos pequeños a emprendedores.", "Entidades supervisadas por la SBS."),
                ("BCRP", "Banco central: maneja la moneda; no atiende al público.", "No ofrece cuentas de ahorro."),
                ("SBS", "Autoriza y supervisa a todas las entidades.", "Lista pública de entidades autorizadas."),
            ]),
        (
            "Cuadro comparativo 3. Servicios del intermediario financiero",
            ["Servicio", "Para qué sirve", "Ejemplo cotidiano"],
            [24, 38, 38],
            [
                ("Cuenta de ahorros", "Guardar dinero con seguridad y retirarlo cuando se necesite.", "Las ventas semanales de la dependienta."),
                ("Plazo fijo", "Dejar el dinero guardado un tiempo acordado a cambio de más interés.", "El ahorro anual para la matrícula."),
                ("Crédito", "Recibir hoy dinero que se devuelve en plazos con interés.", "El préstamo para ampliar la bodega."),
                ("Pagos y transferencias", "Mover dinero sin efectivo: tarjetas, aplicaciones, QR.", "El pago del pasaje o de la bodega del barrio."),
            ]),
        (
            "Cuadro comparativo 4. Situaciones de Piura y el servicio que encaja (datos de estudio)",
            ["Situación", "Servicio que encaja", "Entidad probable"],
            [40, 30, 30],
            [
                ("La dependienta guarda S/50 de sus ventas cada semana", "Cuenta de ahorros", "Caja municipal o banco del barrio"),
                ("El emprendedor necesita S/2,000 para ampliar su bodega", "Crédito para negocio", "Caja municipal o microfinanciera"),
                ("La familia junta desde enero para la matrícula", "Plazo fijo", "Entidad autorizada de la ciudad"),
                ("El joven paga el pasaje con QR en la bodega", "Pago digital o transferencia", "Banca digital de la entidad autorizada"),
            ]),
    ]
    interpretacion = [
        "Interpretación económica: el cuadro 4 muestra que cada situación de la vida diaria tiene un servicio financiero correspondiente. Cuando el ahorro pequeño de muchas familias se junta en una entidad autorizada, se convierte en el crédito que financia la bodega del emprendedor y la matrícula protegida de la familia. La intermediación no cambia quién gasta y quién produce: ordena el dinero de modo que lo que hoy sobra trabaje donde hoy falta. Por eso la supervisión de la SBS importa a cada depositante, incluso al que solo guarda S/50 a la semana.",
    ]
    peru = [
        "En el Perú, el sistema financiero se organiza bajo la supervisión de la SBS, que mantiene la lista pública de entidades autorizadas y las supervisa de manera permanente. El BCRP, por su parte, cuida la estabilidad de la moneda que todos usamos, y el Fondo de Seguro de Depósitos protege una parte del ahorro de cada cliente hasta el límite establecido. Esta arquitectura busca que la confianza sostenga la intermediación: que la familia siga depositando, el emprendedor siga pidiendo crédito y el dinero circule. La educación financiera oficial recomienda verificar siempre la autorización de la entidad antes de entregar dinero.",
    ]
    piura = [
        "Piura muestra la intermediación a escala de barrio: la Caja Piura nació en esta ciudad y atiende con fuerza su región; agencias de bancos y de microfinancieras operan en el centro y en los distritos; y el pago con QR llegó a las bodegas y puestos del mercado. El ejercicio del estudiante es observar y preguntar: dónde guarda su dinero la familia, qué entidad presta en el barrio, cómo comprueba que está autorizada. Con esas tres preguntas, el sistema financiero deja de ser un edificio lejano y se vuelve parte de la economía de la propia calle.",
    ]
    ejercicios = [
        ejercicio_res(1, "Explicar la intermediación",
                      "La dependienta ahorra S/50 cada semana en una caja municipal; el emprendedor del barrio pide S/2,000 para ampliar su bodega. Explique cómo conecta la entidad a los dos y qué gana cada uno.",
                      ["Muchos depósitos como los de la dependienta forman el fondo que la entidad puede prestar.",
                       "La entidad coloca S/2,000 como crédito al emprendedor, con el compromiso de devolución en plazos.",
                       "La dependienta gana seguridad e interés; el emprendedor gana el dinero hoy para producir más; la entidad gana la diferencia entre lo que paga y lo que cobra."],
                      "La intermediación convierte el ahorro pequeño de muchas familias en el crédito grande que necesita la producción."),
        ejercicio_res(2, "Clasificar entidades",
                      "Clasifique: (a) una entidad grande con agencias en todo el país y todos los servicios; (b) una caja con fuerza en Piura que atiende al mercado central; (c) la institución que emite y cuida la moneda; (d) la autoridad que autoriza y supervisa.",
                      ["(a) Banca múltiple.",
                       "(b) Caja municipal (Caja Piura, en nuestro caso).",
                       "(c) BCRP, el banco central: no atiende al público.",
                       "(d) SBS, la supervisora."],
                      "Banca múltiple, caja municipal, BCRP y SBS: cuatro papeles distintos dentro del sistema."),
        ejercicio_res(3, "Reconocer la alerta",
                      "Un conocido ofrece «duplicar el dinero en un mes» desde una casa del barrio, sin autorización de la SBS. ¿Qué riesgos existen y cómo se comprueba una entidad?",
                      ["No hay supervisión: nadie revisa dónde va el dinero ni garantiza su devolución.",
                       "Sin autorización no opera el Fondo de Seguro de Depósitos ni protección alguna.",
                       "Se comprueba en la lista pública de entidades autorizadas de la SBS, y se desconfía de ganancias increíbles."],
                      "El dinero solo se entrega a entidades autorizadas por la SBS: fuera de la lista, el riesgo de perderlo es total."),
        ejercicio_res(4, "El colchón frente a la cuenta",
                      "Compare guardar el ahorro bajo el colchón con depositarlo en una cuenta de ahorros de una entidad autorizada.",
                      ["Bajo el colchón el dinero no genera interés y está expuesto al robo o a la pérdida.",
                       "En la cuenta autorizada el dinero está protegido, genera interés y puede usarse para pagar con tarjeta o QR.",
                       "Además, el depósito se convierte en crédito para otros: el ahorro personal ayuda a producir en el barrio."],
                      "La cuenta autorizada protege, genera interés y pone el ahorro a trabajar; el colchón solo acumula riesgo."),
    ]
    sintesis = [
        "El sistema financiero conecta a los ahorradores con los prestatarios mediante la intermediación financiera.",
        "El depósito es el dinero que el ahorrador entrega a la entidad; el crédito es el dinero que la entidad presta al prestatario.",
        "El interés es el precio del dinero ajeno: lo paga el prestatario y lo recibe el ahorrador.",
        "En el Perú atienden al público la banca múltiple, las cajas municipales —como Caja Piura—, las financieras y las microfinancieras; el BCRP maneja la moneda y no atiende al público.",
        "La SBS autoriza y supervisa a las entidades, y el Fondo de Seguro de Depósitos protege una parte del ahorro: solo se entrega dinero a entidades autorizadas.",
    ]
    glosario = [
        ("Sistema financiero", "Conjunto de entidades que conectan el ahorro con el crédito."),
        ("Intermediación financiera", "Recibir depósitos y otorgar créditos con ellos."),
        ("Intermediario financiero", "Entidad que hace de puente entre ahorradores y prestatarios."),
        ("Depósito", "Dinero que el ahorrador entrega a la entidad para que lo guarde."),
        ("Ahorro", "Parte del ingreso que no se gasta y se guarda para el futuro."),
        ("Cuenta de ahorros", "Servicio para guardar y retirar dinero con seguridad e interés."),
        ("Plazo fijo", "Depósito que se deja guardado un tiempo acordado a cambio de más interés."),
        ("Crédito", "Dinero que la entidad presta y el cliente devuelve en plazos."),
        ("Prestatario", "Quien recibe el crédito y se compromete a devolverlo."),
        ("Interés", "Precio del dinero ajeno: se paga por usar el crédito y se recibe por el depósito."),
        ("Tasa de interés", "Porcentaje que expresa el interés respecto al monto (tema 12)."),
        ("Banca múltiple", "Entidades grandes con todos los servicios financieros."),
        ("Caja municipal", "Entidad regional de ahorro y crédito; en Piura, Caja Piura."),
        ("Financiera", "Entidad especializada, en especial en créditos pequeños."),
        ("Microfinanciera", "Entidad que financia a los pequeños emprendedores."),
        ("BCRP", "Banco Central de Reserva del Perú: maneja la moneda; no atiende al público."),
        ("SBS", "Superintendencia de Banca, Seguros y AFP: autoriza y supervisa a las entidades."),
        ("Fondo de Seguro de Depósitos", "Cubre una parte de los depósitos hasta un límite establecido."),
    ]
    biblio = [
        "Mankiw, N. G. (2020). <em>Principios de economía</em> (8.ª ed.). Cengage Learning. Capítulos sobre el sistema financiero, el ahorro y la inversión.",
        "Frank, R. y Bernanke, B. (2012). <em>Principios de economía</em> (5.ª ed.). McGraw-Hill. Capítulos sobre ahorro, inversión y sistema financiero.",
        "Parkin, M. (2018). <em>Economía</em> (13.ª ed.). Pearson Educación. Capítulos de dinero, bancos e instituciones financieras.",
        "Samuelson, P. A., y Nordhaus, W. D. (2010). <em>Economía con aplicaciones a Latinoamérica</em> (19.ª ed.). McGraw-Hill. Capítulos de dinero y banca.",
        "Banco Central de Reserva del Perú (BCRP). Información institucional sobre la moneda y la estabilidad (referencia institucional general).",
        "Superintendencia de Banca, Seguros y AFP (SBS). Información sobre entidades autorizadas, supervisión y educación financiera (referencia institucional general).",
    ]
    return sep_body(intro, proposito, desarrollo, figura1_sep(), cuadro1,
                    cuadros, figura2_sep(), interpretacion, peru, piura,
                    ejercicios, sintesis, glosario, biblio)

# =====================================================================
# CUESTIONARIO (44 preguntas; claves A: 3/B: 4/C: 3/D: 4)
# =====================================================================
CUE_A = [
    ("El sistema financiero conecta principalmente a:", "los vendedores de un mismo mercado.",
     "los importadores con las aduanas.",
     "los ahorradores con los prestatarios.",
     "los docentes con los estudiantes.", "C"),
    ("La intermediación financiera consiste en:", "fabricar billetes y monedas.",
     "recibir depósitos y otorgar créditos con ellos.",
     "fijar los precios de los alimentos.",
     "cobrar los impuestos del país.", "B"),
    ("El interés se entiende, en términos sencillos, como:", "una multa de la municipalidad.",
     "un descuento de la tienda.",
     "un impuesto al ahorro.",
     "el precio del dinero ajeno: se paga por usar el crédito.", "D"),
    ("Una caja municipal con fuerza en su región, como la de Piura, ofrece:", "ahorro y crédito cerca del barrio.",
     "billetes y monedas nuevas al público.",
     "tarifas del agua potable.",
     "pasaportes y documentos.", "A"),
    ("El Banco Central de Reserva del Perú (BCRP):", "ofrece cuentas de ahorro en sus agencias.",
     "presta dinero a los bodegueros del barrio.",
     "cobra las tarifas del transporte.",
     "maneja la moneda y no atiende al público.", "D"),
    ("La SBS, dentro del sistema financiero:", "autoriza el funcionamiento de las entidades y las supervisa.",
     "vende productos financieros en el mercado.",
     "regula los precios de la feria.",
     "organiza las ferias escolares.", "B"),
    ("La cuenta de ahorros sirve para:", "guardar dinero con seguridad, retirarlo cuando se necesite y recibir interés.",
     "perder el dinero cada mes.",
     "obligar a la familia a gastar.",
     "sustituir al sueldo del trabajo.", "A"),
    ("El Fondo de Seguro de Depósitos:", "devuelve el doble del depósito siempre.",
     "solo protege a los bancos grandes.",
     "cubre una parte de los depósitos de cada cliente hasta un límite establecido.",
     "es un fondo para construir depósitos de agua.", "C"),
    ("Entregar dinero a una entidad que no está autorizada por la SBS implica:", "una ganancia garantizada.",
     "el mismo riesgo que en un banco autorizado.",
     "un ahorro con doble interés.",
     "un alto riesgo de perderlo, sin supervisión ni protección.", "D"),
    ("El pago con QR en la bodega del barrio es un ejemplo de:", "trueque moderno.",
     "pagos y transferencias digitales que ofrece la banca.",
     "un impuesto municipal.",
     "un tipo de moneda nueva.", "B"),
    ("Guardar el ahorro bajo el colchón en lugar de una entidad autorizada:", "genera intereses y protección.",
     "es la forma más segura de invertir.",
     "no genera interés y expone el dinero al robo o la pérdida.",
     "duplica el dinero cada mes.", "A"),
    ("Un emprendedor que necesita dinero hoy para ampliar su negocio solicita:", "un depósito a plazo fijo.",
     "una cuenta de ahorros.",
     "un crédito a la entidad autorizada.",
     "una transferencia al extranjero.", "C"),
    ("Las cajas rurales y las financieras, en el Perú:", "operan sin autorización alguna.",
     "solo atienden a las grandes empresas.",
     "emiten la moneda nacional.",
     "también están supervisadas por la SBS.", "D"),
    ("El ahorro de muchas familias depositado en entidades autorizadas ayuda al país porque:", "se convierte en el crédito que financia la producción.",
     "se guarda sin uso en las bóvedas para siempre.",
     "reduce el número de tiendas del barrio.",
     "elimina la necesidad de trabajar.", "B"),
]

def filas_b():
    return [
        ("El sistema financiero conecta a los que ahorran con los que necesitan dinero.", "V"),
        ("La entidad financiera guarda el dinero del ahorrador sin utilizarlo nunca.", "F"),
        ("El interés es el pago por el uso del dinero ajeno.", "V"),
        ("El BCRP ofrece cuentas de ahorro al público en sus agencias.", "F"),
        ("La SBS autoriza y supervisa a las entidades del sistema financiero.", "V"),
        ("Las cajas municipales concentran su fuerza en su región, como Caja Piura en Piura.", "V"),
        ("Una propuesta de ganancias increíbles desde una entidad sin autorización es segura.", "F"),
        ("El depósito bajo el colchón genera intereses y protección.", "F"),
    ]

items_c = [
    "La actividad de recibir depósitos y otorgar créditos se llama " + LINEA() + " financiera.",
    "El " + LINEA() + " es el pago por el uso del dinero ajeno.",
    "El banco central del Perú, que maneja la moneda, es el " + LINEA() + ".",
    "La " + LINEA() + " autoriza y supervisa a las entidades financieras.",
    "En Piura, la caja municipal se conoce como Caja " + LINEA() + ".",
    "El Fondo de Seguro de " + LINEA() + " protege una parte de los depósitos hasta un límite.",
]

pares_d = [
    ("Banca múltiple ( )", "A. Dinero que la entidad presta."),
    ("Caja municipal ( )", "B. Banco central: maneja la moneda."),
    ("BCRP ( )", "C. Entidad grande con todos los servicios."),
    ("SBS ( )", "D. Dinero que el ahorrador guarda en la entidad."),
    ("Depósito ( )", "E. Autoriza y supervisa a las entidades."),
    ("Crédito ( )", "F. Atiende con fuerza a su región: Caja Piura."),
]

bloque_e = (
    "Tabla 1. Situaciones de ahorro y crédito en una ciudad (datos de estudio)",
    ["Persona o negocio", "Situación", "Servicio que encaja"],
    [
        ("Dependienta del mercado", "Guarda S/50 de sus ventas cada semana", "Cuenta de ahorros"),
        ("Emprendedor de la bodega", "Necesita S/2,000 para ampliar su negocio", "Crédito para negocio"),
        ("Familia con meta anual", "Junta desde enero para la matrícula del colegio", "Plazo fijo"),
        ("Joven con celular", "Paga el pasaje del barrio con QR", "Pago digital o transferencia"),
    ],
    [
        "¿Cuál de las cuatro situaciones es un depósito y cuál un crédito?",
        "¿Qué entidad regional de Piura podría atender a la dependienta?",
        "¿Por qué la cuenta de la familia es más segura y útil que el colchón?",
        "¿Qué institución supervisa a la entidad que presta los S/2,000 al emprendedor?",
    ])

items_f = [
    "(Leer) Con la Tabla 1, explique qué servicio encaja en cada situación y por qué.",
    "(Clasificar) Clasifique quiénes atienden al público y quiénes no: banca múltiple, caja municipal, BCRP, SBS.",
    "(Caso) Un conocido ofrece «duplicar el dinero en un mes» desde una casa del barrio, sin autorización. ¿Qué riesgos existen?, ¿cómo se comprueba una entidad?, ¿qué se recomienda a la familia?",
    "(Razonar) ¿Por qué el ahorro pequeño de muchas familias puede financiar el crédito grande de un negocio?",
    "(Diferenciar) Diferencia depósito y crédito por quién entrega el dinero, quién lo recibe y a favor de quién corre el interés.",
    "(Concluir) Redacta una conclusión de tres a cuatro líneas sobre la función del sistema financiero para las familias y para el país.",
]

just_b = {
    1: ("V", "Esa es la función central: intermediar entre ahorradores y prestatarios."),
    2: ("F", "Lo usa. Corrección: la entidad coloca los depósitos como créditos; así funciona la intermediación."),
    3: ("V", "El interés paga el uso del dinero ajeno: lo recibe el ahorrador y lo paga el prestatario."),
    4: ("F", "No atiende al público. Corrección: el BCRP maneja la moneda; las cuentas las ofrecen bancos y cajas."),
    5: ("V", "Es su función: autoriza el funcionamiento y supervisa de manera permanente."),
    6: ("V", "Las cajas municipales nacieron para acercar el servicio a las ciudades de provincia."),
    7: ("F", "Es una alerta. Corrección: sin autorización de la SBS no hay supervisión ni protección; puede perderse todo."),
    8: ("F", "No genera interés. Corrección: en el colchón el dinero está expuesto al robo y no produce nada."),
}

just_c = [
    ("intermediación", "La función central del intermediario financiero."),
    ("interés", "Precio del dinero ajeno."),
    ("BCRP", "Banco Central de Reserva del Perú."),
    ("SBS", "Superintendencia de Banca, Seguros y AFP."),
    ("Piura", "La caja municipal de nuestra región."),
    ("Depósitos", "Cubre una parte del ahorro hasta el límite establecido."),
]

d_resp = ("1-C; 2-F; 3-B; 4-E; 5-D; 6-A",
          "Clave completa: banca múltiple (C), caja municipal (F), BCRP (B), SBS (E), depósito (D), crédito (A). Cada letra se usa una sola vez.")

just_e = {
    1: ("Son depósitos los de la dependienta y la familia; es un crédito el del emprendedor.",
        "En los depósitos el dinero entra a la entidad; en el crédito, la entidad lo presta y se devuelve en plazos."),
    2: ("Una caja municipal, como Caja Piura en nuestra región.",
        "Las cajas municipales concentran su fuerza regional y atienden cerca del mercado y del barrio."),
    3: ("Porque está protegida, genera interés y puede moverse con tarjeta o QR.",
        "En el colchón el dinero no produce nada y corre riesgo; en la entidad autorizada se protege y trabaja."),
    4: ("La SBS, que autoriza y supervisa a las entidades.",
        "Toda entidad que presta con autorización está bajo supervisión permanente de la SBS."),
}

just_f = {
    1: ("Respuesta esperada",
        "Dependienta: cuenta de ahorros (guarda poco cada semana y lo retira cuando necesita). Emprendedor: crédito (necesita hoy un monto mayor y lo devolverá en plazos). Familia: plazo fijo (meta anual, no toca el dinero). Joven: pago digital (mueve montos pequeños cada día)."),
    2: ("Respuesta esperada",
        "Atienden al público: banca múltiple y caja municipal (y también financieras y microfinancieras). No atienden al público: el BCRP maneja la moneda; la SBS autoriza y supervisa, no vende servicios."),
    3: ("Respuesta esperada",
        "Riesgos: sin supervisión, sin Fondo de Seguro de Depósitos, alta probabilidad de pérdida total; es el patrón de las pirámides. Se comprueba en la lista pública de entidades autorizadas de la SBS. Se recomienda no entregar dinero y acudir solo a entidades autorizadas."),
    4: ("Respuesta esperada",
        "Porque la intermediación junta montos pequeños y dispersos de muchos ahorradores hasta formar los montos grandes que un negocio necesita. Ninguna familia sola podría prestar S/2,000; juntas, con la entidad de por medio, sí."),
    5: ("Respuesta esperada",
        "Depósito: el ahorrador entrega el dinero a la entidad, el interés corre a favor del ahorrador. Crédito: la entidad entrega el dinero al prestatario, el interés corre a favor de la entidad; el cliente devuelve en plazos."),
    6: ("Respuesta esperada",
        "El sistema financiero protege el ahorro de la familia y lo convierte en crédito para producir: el dinero que hoy sobra trabaja donde hoy falta. Con la supervisión de la SBS y el Fondo de Seguro de Depósitos, la confianza sostiene el circuito. Se admite cualquier conclusión equivalente."),
}

def cuestionario_body():
    rows = sol_cuest_rows(CUE_A, filas_b(), just_b, items_c, just_c, d_resp,
                          just_e, just_f)
    obs = ("Las tres prácticas evalúan los mismos aprendizajes (concepto de sistema financiero e intermediación, depósito y crédito como las dos caras del intermediario, entidades del sistema financiero peruano y papeles del BCRP y de la SBS, servicios de uso diario y reglas de seguridad del ahorro) con estructura y ponderación idénticas: 8 preguntas de opción múltiple (4 puntos), 4 de verdadero o falso con justificación (2), 2 de completar (2), 1 de relacionar (2), 1 de interpretación de tabla (2), 1 ejercicio aplicado (3), 1 caso (3) y 2 de razonamiento (2). En las preguntas de justificación y en los casos se admite cualquier explicación equivalente y correcta. Las situaciones (dependienta, emprendedor, familia, pago con QR) son de estudio para la clase, no estadísticas oficiales. Se sugiere aplicar el cuestionario de estudio antes de la práctica elegida y revisar los errores frecuentes: confundir el BCRP con un banco comercial, creer que toda entidad «financiera» está autorizada y no reconocer el depósito y el crédito como las dos caras del intermediario. El detalle de las tasas de interés se desarrolla en el tema 12.")
    return tpl.cuestionario_body(CUE_A, filas_b(), items_c, pares_d, bloque_e,
                                items_f, rows, obs)
