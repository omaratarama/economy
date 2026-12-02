#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 11 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do11 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (flujo de la intermediación)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (función de los intermediarios)", "1"),
    ("Razonamiento (supervisión y ahorro seguro)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 11 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El sistema financiero cumple la función de:", ["regular los precios de la feria.",
                                                                "conectar a los ahorradores con los prestatarios.",
                                                                "fabricar los billetes de la nación.",
                                                                "cobrar los impuestos municipales."], "0.5")
    h += OM(2, "La intermediación financiera consiste en:", ["recibir depósitos y otorgar créditos con ellos.",
                                                             "guardar el dinero sin usarlo jamás.",
                                                             "vender productos en el mercado.",
                                                             "imprimir las tarjetas de transporte."], "0.5")
    h += OM(3, "El depósito es el dinero:", ["que la entidad presta al negocio.",
                                             "que el Estado entrega por subsidiar.",
                                             "que el ahorrador entrega a la entidad para que lo guarde.",
                                             "que se pierde cada mes."], "0.5")
    h += OM(4, "El interés, en términos sencillos, es:", ["el precio del dinero ajeno.",
                                                          "una multa por llegar tarde.",
                                                          "el impuesto de la municipalidad.",
                                                          "la propina de la tienda."], "0.5")
    h += OM(5, "El BCRP:", ["ofrece cuentas de ahorro en cada distrito.",
                            "cobra las tarifas del agua.",
                            "presta dinero a las bodegas del barrio.",
                            "maneja la moneda y no atiende al público."], "0.5")
    h += OM(6, "La SBS:", ["vende seguros en el mercado central.",
                           "fija el precio de los alimentos.",
                           "autoriza el funcionamiento de las entidades y las supervisa.",
                           "organiza las ferias de la ciudad."], "0.5")
    h += OM(7, "Una caja municipal como Caja Piura se caracteriza por:", ["operar sin autorización.",
                                                                          "concentrar su fuerza en su región, cerca del barrio.",
                                                                          "solo atender a grandes empresas.",
                                                                          "emitir la moneda nacional."], "0.5")
    h += OM(8, "El Fondo de Seguro de Depósitos:", ["duplica el dinero de todos los clientes.",
                                                    "financia las cosechas del valle.",
                                                    "cubre una parte de los depósitos de cada cliente hasta un límite establecido.",
                                                    "es una cuenta para estudiantes."], "0.5")
    h += VF(9, "El crédito es el dinero que la entidad presta y el cliente devuelve en plazos.")
    h += VF(10, "El BCRP ofrece cuentas de ahorro al público como cualquier banco.")
    h += VF(11, "Guardar el ahorro en una entidad autorizada es más seguro que bajo el colchón.")
    h += VF(12, "Toda entidad que ofrece servicios financieros está autorizada por la SBS.")
    h += AP(13, "Completa: la actividad de recibir depósitos y otorgar créditos se llama " + LINEA() + " financiera.", "1")
    h += AP(14, "Completa: en Piura, la caja municipal de la región es Caja " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Depósito ( )", "C. Dinero que el ahorrador guarda en la entidad."),
        ("Crédito ( )", "A. Dinero que la entidad presta."),
        ("BCRP ( )", "B. Banco central: maneja la moneda."),
        ("SBS ( )", "E. Autoriza y supervisa a las entidades."),
        ("Fondo de Seguro de Depósitos ( )", "D. Protege una parte del ahorro hasta un límite."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Dato de la agencia del barrio (mes de estudio)</th><th>Monto o cantidad</th></tr>\n'
              '        <tr><td>Familias que depositaron en el mes</td><td>60</td></tr>'
              '<tr><td>Emprendedores que recibieron crédito en el mes</td><td>12</td></tr>'
              '<tr><td>Depósitos recibidos</td><td>S/18,000</td></tr>'
              '<tr><td>Créditos otorgados</td><td>S/16,500</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los datos del mes de la agencia y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿De dónde sale el dinero que la agencia prestó? (0.5) (b) ¿Por qué presta un monto menor al que recibe? (0.5) (c) ¿Quién supervisa a esta agencia? (1)</p>\n')
    h += AP(17, "Dibuja en tu cuaderno el flujo de la intermediación con tres recuadros (ahorradores, entidad, prestatarios) y dos flechas rotuladas; explica en dos líneas qué pasa con el dinero en cada flecha.", "3")
    h += AP(18, "Un vecino ofrece «ganancias increíbles» guardando dinero en su casa, sin autorización de la SBS. (a) ¿Qué riesgos corre quien le entregue dinero? (1) (b) ¿Cómo se comprueba si una entidad está autorizada? (1) (c) ¿Qué se recomienda a la familia? (1)", "3")
    h += AP(19, "¿Por qué decimos que el ahorrador «presta sin saberlo» cuando deposita en una entidad?", "1")
    h += AP(20, "El detalle de las tasas de interés se estudia en el tema 12. ¿Por qué el interés aparece ya en este tema?", "1")
    return h


SOL_A = [
    ("A", "Conectar el ahorro con el crédito: función central."),
    ("B", "Intermediación: depósitos que se convierten en créditos."),
    ("C", "Depósito: el dinero del ahorrador entra a la entidad."),
    ("A", "Interés: el precio del dinero ajeno."),
    ("D", "El BCRP maneja la moneda; no ofrece cuentas al público."),
    ("C", "La SBS autoriza y supervisa a las entidades."),
    ("B", "Caja municipal: fuerza regional, cerca del barrio."),
    ("D", "Fondo de Seguro de Depósitos: cobertura hasta un límite."),
    ("V", "Es la definición del crédito."),
    ("F", "No atiende al público. Corrección: el BCRP maneja la moneda; las cuentas las ofrecen bancos y cajas."),
    ("V", "Protección, interés y posibilidad de pagar con tarjeta o QR."),
    ("F", "Es falso. Corrección: solo las autorizadas por la SBS pueden operar; la lista pública lo comprueba."),
    ("intermediación", "Recibir depósitos y otorgar créditos."),
    ("Piura", "La caja municipal de nuestra región."),
    ("1-C; 2-A; 3-B; 4-E; 5-D", "Depósito (C), crédito (A), BCRP (B), SBS (E), Fondo de Seguro de Depósitos (D)."),
    ("(a) de los depósitos de las 60 familias; (b) porque guarda un margen de prudencia y atiende gastos y retiros; (c) la SBS",
     "(a) El crédito sale del ahorro depositado. (b) La entidad no presta el total: conserva margen de seguridad. (c) Toda agencia autorizada está bajo supervisión de la SBS."),
    ("Respuesta esperada",
     "Recuadro de ahorradores → flecha «depósitos» → entidad → flecha «créditos» → prestatarios. En la primera flecha el dinero del ahorro entra a la entidad; en la segunda, la entidad lo coloca como préstamo con compromiso de devolución."),
    ("Respuesta esperada",
     "(a) Sin supervisión ni protección, alta probabilidad de perder todo; es el patrón de las pirámides. (b) En la lista pública de entidades autorizadas de la SBS. (c) No entregar dinero y acudir solo a entidades autorizadas."),
    ("Respuesta esperada",
     "Porque su depósito, junto con los de muchas familias, forma el fondo que la entidad presta como crédito: no negocia con nadie, pero su dinero termina financiando a un emprendedor del barrio."),
    ("Respuesta esperada",
     "Porque el interés ya aparece en la vida diaria: el ahorro que genera recompensa y el crédito que se paga por usar. Este tema lo presenta como precio del dinero ajeno; el tema 12 lo mide con tasas."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 11 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El puente entre los que ahorran y los que necesitan dinero lo forman:", ["los mercados de abastos.",
                                                                                          "los intermediarios financieros.",
                                                                                          "las ferias escolares.",
                                                                                          "los transportistas."], "0.5")
    h += OM(2, "Un depósito a plazo fijo sirve para:", ["gastar cada día sin control.",
                                                        "dejar el dinero guardado un tiempo acordado a cambio de más interés.",
                                                        "pedir dinero prestado al banco.",
                                                        "pagar el pasaje con QR."], "0.5")
    h += OM(3, "Si la entidad presta S/2,000 para ampliar la bodega, la operación es:", ["un depósito.",
                                                                                         "una transferencia al extranjero.",
                                                                                         "un crédito.",
                                                                                         "un impuesto."], "0.5")
    h += OM(4, "El ahorrador recibe interés porque:", ["la entidad usa su depósito para prestar.",
                                                       "regala su dinero a la entidad.",
                                                       "la municipalidad subsidia la cuenta.",
                                                       "el comercio del barrio lo recompensa."], "0.5")
    h += OM(5, "Las financieras y microfinancieras se especializan en:", ["emitir la moneda nacional.",
                                                                          "cobrar tarifas del agua.",
                                                                          "organizar mercados de abastos.",
                                                                          "créditos pequeños para emprendedores."], "0.5")
    h += OM(6, "La lista pública de entidades autorizadas la mantiene:", ["la SBS.",
                                                                          "el mercado central.",
                                                                          "la bodega del barrio.",
                                                                          "la feria escolar."], "0.5")
    h += OM(7, "Guardar el dinero bajo el colchón:", ["genera el mayor interés posible.",
                                                      "no genera interés y expone el dinero al robo o la pérdida.",
                                                      "es un servicio financiero autorizado.",
                                                      "protege del todo contra la inflación."], "0.5")
    h += OM(8, "El pago con QR en la bodega del barrio es un ejemplo de:", ["trueque moderno.",
                                                                            "un impuesto municipal.",
                                                                            "pagos y transferencias digitales.",
                                                                            "un depósito a plazo fijo."], "0.5")
    h += VF(9, "La entidad financiera guarda los depósitos sin utilizarlos nunca.")
    h += VF(10, "El crédito permite recibir hoy dinero que se devuelve en plazos.")
    h += VF(11, "El BCRP presta dinero a las bodegas del barrio.")
    h += VF(12, "Las cajas rurales atienden sobre todo zonas agrícolas.")
    h += AP(13, "Completa: el " + LINEA() + " se deja guardado un tiempo acordado a cambio de un interés mayor.", "1")
    h += AP(14, "Completa: la SBS " + LINEA() + " el funcionamiento de las entidades y las supervisa.", "1")
    rel = rel_tabla([
        ("Cuenta de ahorros ( )", "B. Guardar y retirar con seguridad e interés."),
        ("Plazo fijo ( )", "D. Se deja guardado el tiempo acordado."),
        ("Crédito para negocio ( )", "A. Devolución en plazos con interés."),
        ("Pago con QR ( )", "C. Transferencia sin efectivo."),
        ("Supervisión de la SBS ( )", "E. Revisa a las entidades autorizadas."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mes (datos de estudio)</th><th>Monto guardado para la matrícula</th><th>Interés simple recibido</th></tr>\n'
              '        <tr><td>Enero</td><td>S/200</td><td>S/2</td></tr>'
              '<tr><td>Marzo</td><td>S/400</td><td>S/4</td></tr>'
              '<tr><td>Junio</td><td>S/600</td><td>S/6</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el ahorro escolar de la familia y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué servicio está usando la familia? (0.5) (b) ¿Qué gana además del dinero guardado? (0.5) (c) ¿Por qué conviene más que el colchón? (1)</p>\n')
    h += AP(17, "Veinte familias depositan S/100 cada una en la agencia del barrio; cinco emprendedores piden S/400 cada uno. (a) ¿Cuánto reúne la agencia y cuánto necesita prestar? (1) (b) ¿Alcanza el fondo de depósitos? (1) (c) ¿Qué papel cumple la agencia? (1)", "3")
    h += AP(18, "La familia duda entre guardar S/300 en casa o en una caja municipal autorizada. (a) ¿Qué riesgos tiene la casa? (1) (b) ¿Qué ventajas tiene la caja autorizada? (1) (c) ¿Qué comprobarían antes de depositar? (1)", "3")
    h += AP(19, "¿Por qué la confianza es el insumo más valioso del sistema financiero?", "1")
    h += AP(20, "Menciona un servicio financiero que hayas visto usar en tu barrio y explica para qué sirve.", "1")
    return h


SOL_B = [
    ("B", "Los intermediarios financieros son el puente del ahorro al crédito."),
    ("D", "Plazo fijo: tiempo acordado y más interés."),
    ("C", "La entidad presta: es un crédito."),
    ("A", "La entidad usa el depósito para prestar y recompensa al ahorrador."),
    ("D", "Financieras y microfinancieras: crédito pequeño al emprendedor."),
    ("A", "La lista de entidades autorizadas es pública y la mantiene la SBS."),
    ("B", "En el colchón el dinero no produce y corre riesgo."),
    ("C", "El QR es un pago digital sin efectivo."),
    ("F", "Los usa. Corrección: la entidad coloca los depósitos como créditos; así funciona la intermediación."),
    ("V", "Es la definición del crédito."),
    ("F", "No atiende al público. Corrección: el BCRP maneja la moneda; las cuentas las ofrecen las entidades supervisadas."),
    ("V", "Las cajas rurales atienden zonas agrícolas, también bajo supervisión."),
    ("plazo fijo", "Depósito con tiempo acordado e interés mayor."),
    ("autoriza", "Función de la SBS junto con la supervisión."),
    ("1-B; 2-D; 3-A; 4-C; 5-E", "Cuenta de ahorros (B), plazo fijo (D), crédito (A), pago con QR (C), supervisión (E)."),
    ("(a) un depósito en una entidad autorizada (ahorro con meta anual); (b) gana interés y protección; (c) en el colchón no genera interés y corre riesgo de robo o pérdida",
     "(a) La familia deja el dinero guardado. (b) El interés simple aparece en la tabla. (c) En la entidad autorizada hay protección, interés y acceso a pagos."),
    ("Respuesta esperada",
     "(a) 20 × S/100 = S/2,000 reunidos; 5 × S/400 = S/2,000 por prestar. (b) Sí, con margen mínimo: en los datos coincide el monto; la agencia suele conservar un margen de prudencia. (c) Intermediaria: convierte depósitos en créditos."),
    ("Respuesta esperada",
     "(a) Robo, pérdida, sin interés ni protección. (b) Protección, interés, acceso a pagos y tarjeta; el depósito ayuda a financiar el barrio. (c) Que la entidad figure en la lista pública de autorizadas de la SBS."),
    ("Respuesta esperada",
     "Porque sin confianza nadie deposita y sin depósitos no hay créditos. La supervisión de la SBS y el Fondo de Seguro de Depósitos sostienen esa confianza y con ella todo el circuito."),
    ("Respuesta esperada",
     "Por ejemplo el pago con QR de la bodega (transferencia sin efectivo), la cuenta de ahorros de la familia o el crédito del emprendedor. Se admite cualquier servicio correcto con su función."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 11 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "Los dos grupos que el sistema financiero conecta son:", ["compradores y vendedores de la feria.",
                                                                          "docentes y estudiantes.",
                                                                          "ahorradores y prestatarios.",
                                                                          "importadores y exportadores."], "0.5")
    h += OM(2, "El intermediario financiero obtiene su ganancia de:", ["la diferencia entre lo que paga por los depósitos y lo que cobra por los créditos.",
                                                                       "la venta de frutas en el mercado.",
                                                                       "los impuestos municipales.",
                                                                       "la fabricación de monedas."], "0.5")
    h += OM(3, "El BCRP y la SBS se diferencian porque:", ["ambos ofrecen cuentas de ahorro.",
                                                           "el BCRP supervisa y la SBS emite la moneda.",
                                                           "el BCRP maneja la moneda y la SBS autoriza y supervisa a las entidades.",
                                                           "ambos atienden el mercado central."], "0.5")
    h += OM(4, "Una cuenta de ahorros permite:", ["perder el dinero con interés negativo.",
                                                   "guardar y retirar con seguridad y recibir interés.",
                                                   "prestar dinero al Estado.",
                                                   "sustituir el trabajo de la familia."], "0.5")
    h += OM(5, "El prestatario paga interés porque:", ["el municipio lo exige.",
                                                       "usa hoy un dinero que la entidad y sus ahorradores le ponen a disposición.",
                                                       "la bodega lo ordena.",
                                                       "la moneda se fabrica cada mes."], "0.5")
    h += OM(6, "Antes de depositar, la familia debe comprobar que la entidad:", ["está en la lista pública de autorizadas de la SBS.",
                                                                                 "tenga el edificio más moderno del barrio.",
                                                                                 "ofrezca duplicar el dinero en un mes.",
                                                                                 "sea la más cercana a la casa."], "0.5")
    h += OM(7, "El Fondo de Seguro de Depósitos protege:", ["a las entidades no autorizadas.",
                                                            "el crédito de los emprendedores.",
                                                            "una parte de los depósitos de cada cliente hasta un límite.",
                                                            "solo a las cuentas de las empresas."], "0.5")
    h += OM(8, "La intermediación convierte:", ["el crédito en impuestos.",
                                                 "las ferias en mercados.",
                                                 "los billetes en monedas.",
                                                 "el ahorro pequeño de muchas familias en créditos para producir."], "0.5")
    h += VF(9, "El depósito y el crédito son las dos caras del trabajo del intermediario financiero.")
    h += VF(10, "Las entidades no autorizadas cuentan con el Fondo de Seguro de Depósitos.")
    h += VF(11, "Caja Piura es un ejemplo de caja municipal con fuerza en su región.")
    h += VF(12, "La educación económica recomienda verificar la autorización de la entidad antes de entregar dinero.")
    h += AP(13, "Completa: el " + LINEA() + " es el precio del dinero ajeno: se paga por usar el crédito.", "1")
    h += AP(14, "Completa: solo se entrega dinero a entidades " + LINEA() + " por la SBS.", "1")
    rel = rel_tabla([
        ("Banca múltiple ( )", "C. Entidad grande con todos los servicios."),
        ("Caja municipal ( )", "E. Fuerza en su región: Caja Piura."),
        ("BCRP ( )", "A. Maneja la moneda, no atiende al público."),
        ("Depósito ( )", "B. Dinero que entra a la entidad."),
        ("Interés ( )", "D. Pago por el uso del dinero ajeno."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Uso observado en una semana del barrio (datos de estudio)</th><th>Situación</th><th>Canal usado</th></tr>\n'
              '        <tr><td>La dependienta guarda sus ventas</td><td>Depósito en cuenta</td><td>Agencia de la caja</td></tr>'
              '<tr><td>El emprendedor amplía su bodega</td><td>Crédito otorgado</td><td>Agencia autorizada</td></tr>'
              '<tr><td>El joven paga el pasaje</td><td>Pago digital</td><td>QR en la bodega</td></tr>'
              '<tr><td>La familia junta la matrícula</td><td>Plazo fijo</td><td>Entidad autorizada</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la semana del barrio y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué dos situaciones son depósitos y qué dos usan crédito o pagos? (1) (b) ¿Qué institución supervisa a los canales mencionados? (1)</p>\n')
    h += AP(17, "La dependienta deposita S/50 cada semana; en el mes son S/200. El emprendedor necesita S/2,000. (a) ¿Cuántas dependientas como ella hacen falta para reunir ese monto? (1) (b) ¿Qué hace la entidad con esos depósitos? (1) (c) ¿Qué gana cada parte? (1)", "3")
    h += AP(18, "Un cartel del barrio anuncia «tu dinero duplicado en un mes, sin papeles y sin supervisión». (a) ¿Qué señales de alerta muestra el cartel? (1) (b) ¿Qué riesgos corre quien acepta? (1) (c) ¿Qué alternativa segura existe? (1)", "3")
    h += AP(19, "¿Por qué el ahorro guardado en una entidad autorizada ayuda también a otros vecinos?", "1")
    h += AP(20, "Explica en dos líneas por qué la supervisión de la SBS importa hasta para el depositante más pequeño.", "1")
    return h


SOL_C = [
    ("C", "Ahorradores y prestatarios: los dos lados del puente."),
    ("A", "La ganancia nace de la diferencia entre depósitos y créditos."),
    ("D", "BCRP: moneda; SBS: autoriza y supervisa."),
    ("B", "Cuenta de ahorros: seguridad, retiro e interés."),
    ("B", "Usa hoy el dinero ajeno: por eso paga interés."),
    ("A", "Lista pública de la SBS antes de depositar."),
    ("C", "Fondo de Seguro de Depósitos: cobertura hasta un límite."),
    ("D", "Intermediación: el ahorro se convierte en crédito."),
    ("V", "Reciben depósitos y otorgan créditos: el circuito completo."),
    ("F", "No. Corrección: fuera de la autorización de la SBS no hay protección alguna."),
    ("V", "Caja municipal de nuestra región."),
    ("V", "Verificar la autorización es la regla de seguridad básica."),
    ("interés", "El precio del dinero ajeno."),
    ("autorizadas", "Regla de seguridad del ahorro."),
    ("1-C; 2-E; 3-A; 4-B; 5-D", "Banca múltiple (C), caja municipal (E), BCRP (A), depósito (B), interés (D)."),
    ("(a) depósitos: la dependienta y la familia; crédito: el emprendedor; pago digital: el joven; (b) la SBS",
     "(a) Dos situaciones guardan dinero y dos mueven o prestan. (b) Todos los canales autorizados están bajo supervisión de la SBS."),
    ("Respuesta esperada",
     "(a) S/2,000 ÷ S/200 = 10 dependientas. (b) Los junta y los coloca como crédito al emprendedor. (c) La dependienta gana seguridad e interés; el emprendedor, el dinero hoy; la entidad, la diferencia entre lo que paga y lo que cobra."),
    ("Respuesta esperada",
     "(a) Ganancias increíbles, sin papeles y sin supervisión: las tres señales de alerta. (b) Pérdida total: sin autorización no hay SBS ni Fondo de Seguro de Depósitos. (c) Depositar en una entidad autorizada, comprobada en la lista pública de la SBS."),
    ("Respuesta esperada",
     "Porque su depósito, junto con el de muchas familias, forma el fondo que la entidad presta como crédito al emprendedor del barrio: el ahorro de uno financia la producción de otro."),
    ("Respuesta esperada",
     "Porque la supervisión protege a cada cliente, sin importar el monto: la cuenta de S/50 de la dependienta cuenta con las mismas reglas que la de una empresa; sin supervisión no habría confianza ni sistema."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 11 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: sistema financiero e intermediarios.</strong> De la intermediación (depósitos y créditos) a las entidades que atienden al público, los controles del BCRP y la SBS y el Fondo de Seguro de Depósitos, con los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="410" viewBox="0 0 780 410" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m11c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="280" y="14" width="220" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">SISTEMA FINANCIERO</text>
        <line x1="390" y1="56" x2="390" y2="74" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m11c)"/>
        <rect x="170" y="76" width="440" height="50" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="390" y="96" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">INTERMEDIACIÓN FINANCIERA</text>
        <text x="390" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">depósitos de los ahorradores → créditos a los prestatarios · el interés como precio del dinero ajeno</text>
        <line x1="390" y1="126" x2="120" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m11c)"/>
        <line x1="390" y1="126" x2="390" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m11c)"/>
        <line x1="390" y1="126" x2="660" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m11c)"/>
        <rect x="40" y="154" width="250" height="104" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="165" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">BANCA MÚLTIPLE</text>
        <text x="165" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">las más grandes</text>
        <text x="165" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">todos los servicios</text>
        <text x="165" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">agencias en toda la ciudad</text>
        <rect x="265" y="154" width="250" height="104" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="390" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">CAJAS MUNICIPALES</text>
        <text x="390" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">fuerza en su región</text>
        <text x="390" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">ahorro y crédito del barrio</text>
        <text x="390" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">Caja Piura, en Piura</text>
        <rect x="490" y="154" width="250" height="104" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="615" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#5b3d86">FINANCIERAS Y MICROFINANCIERAS</text>
        <text x="615" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">créditos pequeños</text>
        <text x="615" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">para emprendedores</text>
        <text x="615" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">también supervisadas</text>
        <line x1="390" y1="258" x2="390" y2="288" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m11c)"/>
        <rect x="210" y="290" width="360" height="62" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="390" y="310" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#7a1e1e">CONFIANZA Y CONTROL</text>
        <text x="390" y="328" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">BCRP: maneja la moneda · SBS: autoriza y supervisa · Fondo de Seguro de Depósitos</text>
        <text x="390" y="346" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">solo entidades autorizadas; fuera de la lista, alerta</text>
        <rect x="150" y="360" width="480" height="40" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="378" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="394" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">agencias del centro · caja municipal en el mercado · pagos con QR en las bodegas</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El flujo de la intermediación, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) recuadro de ahorradores; (2) flecha de depósitos; (3) recuadro de la entidad; (4) flecha de créditos; (5) recuadro de prestatarios; (6) marco de la SBS alrededor de todo. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Pasos para dibujar el flujo de la intermediación">
        <defs>
          <marker id="m11d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="70" y="150" width="130" height="64" rx="7" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="135" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">paso 1</text>
        <text x="135" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">ahorradores</text>
        <line x1="200" y1="182" x2="280" y2="182" stroke="#20242c" stroke-width="2" marker-end="url(#m11d)"/>
        <text x="240" y="170" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">paso 2: depósitos</text>
        <rect x="285" y="140" width="130" height="84" rx="7" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="350" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">paso 3</text>
        <text x="350" y="184" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">entidad financiera</text>
        <text x="350" y="204" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">el puente</text>
        <line x1="420" y1="182" x2="500" y2="182" stroke="#20242c" stroke-width="2" marker-end="url(#m11d)"/>
        <text x="460" y="170" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">paso 4: créditos</text>
        <rect x="505" y="150" width="130" height="64" rx="7" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.8"/>
        <text x="570" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">paso 5</text>
        <text x="570" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">prestatarios</text>
        <rect x="60" y="110" width="590" height="130" rx="9" fill="none" stroke="#7a1e1e" stroke-width="1.8" stroke-dasharray="6 4"/>
        <text x="355" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">paso 6: marco de la SBS (autoriza y supervisa)</text>
        <rect x="120" y="256" width="460" height="44" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="350" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Pregunta a la sección: ¿por qué la flecha de los depósitos entra y la de los créditos sale?</text>
        <text x="350" y="292" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">el dinero del barrio circula: nadie guarda sin usar</text>
        <text x="350" y="322" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema ilustrativo para la clase; montos de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Dónde guarda su dinero la familia y por qué no debajo del colchón?"<br>'
         '☐ Conectar: el tema 01 contó del trueque al dinero; hoy se ve quién lo guarda y quién lo presta.<br>'
         '☐ Anunciar el tema: el sistema financiero y sus intermediarios.'),
        ("Bloque 1<br>(12 min)",
         '☐ Ahorradores y prestatarios: los dos lados que necesitan encontrarse.<br>'
         '☐ Intermediación: depósitos que se convierten en créditos.<br>'
         '☐ El interés como precio del dinero ajeno (el detalle de las tasas, en el tema 12).'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar el flujo paso a paso (Figura 2 de este documento).<br>'
         '☐ Depósito y crédito: las dos caras del intermediario.<br>'
         '☐ Primer check: rotular las flechas del flujo dictadas por la sección.'),
        ("Bloque 3<br>(12 min)",
         '☐ Entidades del Perú: banca múltiple, cajas municipales, financieras y microfinancieras.<br>'
         '☐ BCRP y SBS: quién maneja la moneda y quién autoriza y supervisa.<br>'
         '☐ Leer la tabla de servicios (Tabla 3 de este documento) con ejemplos del barrio.'),
        ("Bloque 4<br>(9 min)",
         '☐ Supervisión y Fondo de Seguro de Depósitos: la confianza con respaldo.<br>'
         '☐ Señales de alerta de las entidades no autorizadas y la lista pública de la SBS.<br>'
         '☐ Errores frecuentes: confundir el BCRP con un banco comercial.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Depósito frente a crédito (versión corta)",
         ["Aspecto", "Depósito", "Crédito"],
         [24, 38, 38],
         [
             ("Quién entrega", "El ahorrador", "La entidad"),
             ("Quién recibe", "La entidad", "El prestatario"),
             ("El interés", "A favor del ahorrador", "A favor de la entidad"),
         ]),
        ("Tabla 3. Servicios del intermediario (versión corta)",
         ["Servicio", "Para qué", "Ejemplo"],
         [28, 38, 34],
         [
             ("Cuenta de ahorros", "Guardar y retirar con interés", "Ventas de la dependienta"),
             ("Plazo fijo", "Guardar un tiempo acordado", "Meta anual de la matrícula"),
             ("Crédito", "Recibir hoy y devolver en plazos", "Ampliación de la bodega"),
             ("Pagos y QR", "Mover dinero sin efectivo", "Pasaje y bodega del barrio"),
         ]),
        ("Tabla 4. Quién es quién en el Perú (versión corta)",
         ["Entidad", "Papel", "Atiende al público"],
         [30, 44, 26],
         [
             ("Banca múltiple", "Todos los servicios, todo el país", "Sí"),
             ("Caja municipal", "Fuerza regional: Caja Piura", "Sí"),
             ("Financiera y microfinanciera", "Créditos pequeños supervisados", "Sí"),
             ("BCRP", "Maneja la moneda", "No"),
             ("SBS", "Autoriza y supervisa", "No"),
         ]),
        ("Tabla 5. Señales de alerta y reglas de seguridad (versión corta)",
         ["Señal de alerta", "Regla de seguridad"],
         [50, 50],
         [
             ("Ganancias increíbles garantizadas", "Desconfiar: nadie duplica el dinero en un mes"),
             ("Cobro adelantado para «activar» el crédito", "No pagar antes de recibir el servicio"),
             ("Entidad fuera de la lista pública", "Consultar la lista de autorizadas de la SBS"),
             ("Ofrecimiento en la puerta, sin papeles", "Exigir comprobante y contrato antes de entregar dinero"),
         ]),
    ]
    errores = [
        "Confundir el BCRP con un banco comercial. Corrección: el BCRP maneja la moneda y no ofrece cuentas al público.",
        "Creer que toda entidad «financiera» está autorizada. Corrección: solo las de la lista pública de la SBS operan con autorización y supervisión.",
        "Confundir depósito con crédito. Corrección: en el depósito el dinero entra a la entidad; en el crédito, la entidad lo presta.",
        "Olvidar el Fondo de Seguro de Depósitos. Corrección: cubre una parte de los depósitos hasta un límite en entidades autorizadas.",
        "Pensar que la entidad «regala» el interés. Corrección: el interés es el precio del dinero ajeno y la fuente del margen del intermediario.",
    ]
    preguntas = [
        "¿Dónde guardarías el ahorro de la matrícula: en casa, en el colchón o en una entidad autorizada?",
        "¿Por qué la caja del barrio puede prestar a la bodega si solo recibió depósitos pequeños?",
        "¿Qué tres señales te harían desconfiar de una oferta de inversión?",
        "¿Quién cuida que la entidad del barrio maneje bien el dinero de todos?",
    ]
    cotejo = [
        "Explicar la intermediación financiera con el flujo depósito–crédito.",
        "Diferenciar depósito y crédito por quién entrega el dinero y a favor de quién corre el interés.",
        "Identificar las entidades peruanas que atienden al público y el papel del BCRP y de la SBS.",
        "Elegir el servicio financiero que encaja en una situación cotidiana.",
        "Aplicar las reglas de seguridad del ahorro y reconocer las señales de alerta.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar el flujo primero y fijar el marco de la SBS con doble trazo; cerrar con doble marco la regla «solo entidades autorizadas»: es la idea que más protege a la familia.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que rotule las flechas antes de mostrar los rótulos, y cerrar preguntando qué pasaría si la flecha de los depósitos se detiene. Recordar el enlace con el tema 12: las tasas de interés.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
