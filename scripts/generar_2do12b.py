#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 12 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do12 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (cálculo del interés simple)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (el costo real del crédito)", "1"),
    ("Razonamiento (prudencia y puntualidad)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 12 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El crédito consiste en recibir hoy y devolver más adelante:", ["sin compromiso alguno.",
                                                                               "solo el interés.",
                                                                               "en cuotas, con capital e interés.",
                                                                               "sin registro ni contrato."], "0.5")
    h += OM(2, "El capital o principal es:", ["el monto que se recibe prestado y se devuelve.",
                                              "la garantía del crédito.",
                                              "la lista de entidades autorizadas.",
                                              "el pago de la supervisión."], "0.5")
    h += OM(3, "La tasa de interés se expresa como:", ["un dibujo del contrato.",
                                                       "un saludo de la agencia.",
                                                       "una lista de clientes.",
                                                       "un porcentaje del capital."], "0.5")
    h += OM(4, "La TEA permite:", ["medir el volumen de la bodega.",
                                   "comparar ofertas de crédito en base anual.",
                                   "contar los días feriados.",
                                   "repartir las utilidades."], "0.5")
    h += OM(5, "Con interés simple, S/200 al 2% mensual por 3 meses generan un interés de:", ["S/2.",
                                                                                              "S/40.",
                                                                                              "S/12.",
                                                                                              "S/212."], "0.5")
    h += OM(6, "El crédito hipotecario financia sobre todo:", ["la compra o construcción de vivienda.",
                                                               "la golosina del recreo.",
                                                               "el pasaje diario.",
                                                               "la rifa del salón."], "0.5")
    h += OM(7, "La cuota es:", ["la garantía del préstamo.",
                                "el pago periódico que cubre capital e interés.",
                                "el nombre de la entidad.",
                                "la lista pública de la SBS."], "0.5")
    h += OM(8, "Hay sobreendeudamiento cuando:", ["el negocio produce más.",
                                                  "la TEA baja.",
                                                  "se paga puntual.",
                                                  "las cuotas superan lo que el ingreso puede atender."], "0.5")
    h += VF(9, "El interés simple se calcula multiplicando capital por tasa por tiempo.")
    h += VF(10, "La TEA es un impuesto municipal.")
    h += VF(11, "Antes de firmar conviene comparar la TEA y leer el contrato.")
    h += VF(12, "La tarjeta de crédito usa únicamente el dinero guardado en la cuenta de ahorros.")
    h += AP(13, "Completa: el monto que se recibe prestado se llama capital o " + LINEA() + ".", "1")
    h += AP(14, "Completa: la SBS " + LINEA() + " a las entidades que ofrecen créditos al público.", "1")
    rel = rel_tabla([
        ("Capital o principal ( )", "C. Monto que se recibe prestado y se devuelve."),
        ("Tasa de interés ( )", "E. Porcentaje que mide el costo del dinero."),
        ("Cuota ( )", "A. Pago periódico de capital e interés."),
        ("TEA ( )", "B. Costo anual que permite comparar ofertas."),
        ("Garantía ( )", "D. Respaldo que se entrega por el crédito."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Dato de la oferta (datos de estudio)</th><th>Valor</th></tr>\n'
              '        <tr><td>Monto del crédito para la cocina</td><td>S/1,000</td></tr>'
              '<tr><td>Tasa mensual</td><td>2%</td></tr>'
              '<tr><td>Plazo</td><td>5 meses</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la oferta del crédito para la cocina y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué interés simple genera en todo el plazo? (0.5) (b) ¿Cuánto se pagará en total? (0.5) (c) ¿Qué dos datos conviene revisar antes de aceptar? (1)</p>\n')
    h += AP(17, "Calcula el interés simple de S/300 al 2% mensual durante 4 meses. Escriba la fórmula, el reemplazo y el total a pagar.", "3")
    h += AP(18, "Un amigo ofrece prestar S/500 «sin papeles y al 10% semanal». (a) ¿Qué riesgos tiene aceptar? (1) (b) ¿Qué convendría comparar en una entidad autorizada? (1) (c) ¿Qué se recomienda? (1)", "3")
    h += AP(19, "¿Por qué el crédito no es «dinero extra», aunque el dinero llegue hoy?", "1")
    h += AP(20, "Menciona una situación de tu entorno donde un crédito bien elegido ayudaría a una familia, y explica por qué.", "1")
    return h


SOL_A = [
    ("C", "El crédito se devuelve en cuotas que reúnen capital e interés."),
    ("A", "Capital o principal: el monto prestado."),
    ("D", "La tasa se expresa como porcentaje del capital."),
    ("B", "La TEA es la base anual para comparar ofertas."),
    ("C", "I = 200 × 0.02 × 3 = S/12."),
    ("A", "El hipotecario financia vivienda."),
    ("B", "La cuota es el pago periódico de capital e interés."),
    ("D", "Sobreendeudamiento: las cuotas superan la capacidad de pago."),
    ("V", "Es la fórmula I = C × i × t."),
    ("F", "No es un impuesto. Corrección: es la tasa efectiva anual, base para comparar ofertas."),
    ("V", "Comparar tasa anual y leer el contrato son reglas de prudencia."),
    ("F", "No usa el ahorro propio. Corrección: usa la línea de crédito de la entidad; se cancela en la fecha indicada."),
    ("principal", "El otro nombre del capital."),
    ("supervisa", "La SBS autoriza y supervisa a las entidades."),
    ("1-C; 2-E; 3-A; 4-B; 5-D", "Capital (C), tasa (E), cuota (A), TEA (B), garantía (D)."),
    ("(a) S/100; (b) S/1,100; (c) la tasa anual y que la cuota quepa en el presupuesto",
     "(a) I = 1,000 × 0.02 × 5 = S/100. (b) 1,000 + 100 = S/1,100. (c) El costo anual comparado (TEA) y la relación cuota–ingreso."),
    ("Respuesta esperada",
     "I = C × i × t = 300 × 0.02 × 4 = S/24; total a pagar = 300 + 24 = S/324."),
    ("Respuesta esperada",
     "(a) Sin contrato ni supervisión, el costo se dispara y no hay protección; puede terminar pagando mucho más. (b) La tasa anual (TEA), la cuota frente al ingreso y que la entidad esté en la lista pública de la SBS. (c) No aceptar préstamos sin papeles; acudir a una entidad autorizada."),
    ("Respuesta esperada",
     "Porque es dinero futuro comprometido: se devuelve con interés, y cada cuota viene del ingreso de los meses siguientes."),
    ("Respuesta esperada",
     "Por ejemplo el crédito para herramientas o para ampliar la bodega: financia producción que después paga las cuotas. Se admite cualquier situación correcta."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 12 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El pago por el uso del dinero ajeno, expresado en porcentaje, es la:", ["garantía.",
                                                                                        "tasa de interés.",
                                                                                        "cuota.",
                                                                                        "lista pública."], "0.5")
    h += OM(2, "El plazo de un crédito indica:", ["el color del contrato.",
                                                  "el nombre de la agencia.",
                                                  "la marca del producto.",
                                                  "el tiempo acordado para devolver en cuotas."], "0.5")
    h += OM(3, "Con interés simple, S/500 al 2% mensual por 2 meses generan un interés de:", ["S/1,000.",
                                                                                              "S/5.",
                                                                                              "S/20.",
                                                                                              "S/520."], "0.5")
    h += OM(4, "El crédito que financia la producción de un negocio es:", ["el empresarial.",
                                                                          "el de la feria.",
                                                                          "el municipal.",
                                                                          "el hipotecario."], "0.5")
    h += OM(5, "En un crédito hipotecario, la garantía suele ser:", ["una bicicleta.",
                                                                     "la firma de un vecino.",
                                                                     "una golosina.",
                                                                     "la propia vivienda."], "0.5")
    h += OM(6, "Antes de aprobar un crédito, la entidad evalúa:", ["la capacidad de pago del cliente.",
                                                                   "la altura del local.",
                                                                   "el club de fútbol del barrio.",
                                                                   "el horario de la feria."], "0.5")
    h += OM(7, "La regla de prudencia escolar sugiere que las cuotas no superen, cerca de:", ["la mitad del ingreso.",
                                                                                              "todo el ingreso.",
                                                                                              "un tercio del ingreso.",
                                                                                              "el doble del ingreso."], "0.5")
    h += OM(8, "El historial de pagos del cliente se registra en:", ["el cuaderno de la feria.",
                                                                     "las centrales de riesgo.",
                                                                     "la pizarra del aula.",
                                                                     "el almanaque."], "0.5")
    h += VF(9, "El crédito es dinero gratis, porque se recibe hoy y se paga cuando se pueda.")
    h += VF(10, "La TEA expresa el costo anual y sirve para comparar ofertas.")
    h += VF(11, "A mayor TEA, más barato es el crédito.")
    h += VF(12, "El crédito empresarial ayuda a financiar la producción y el empleo.")
    h += AP(13, "Completa: el " + LINEA() + " es el tiempo acordado para devolver el crédito en cuotas.", "1")
    h += AP(14, "Completa: cuando las cuotas superan la capacidad de pago del ingreso, hay " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Crédito de consumo ( )", "B. Financia bienes durables del hogar."),
        ("Crédito hipotecario ( )", "D. Financia la vivienda, con garantía."),
        ("Crédito empresarial ( )", "A. Financia la producción del negocio."),
        ("Tarjeta de crédito ( )", "C. Permite pagar compras y cancelar en la fecha indicada."),
        ("Microcrédito ( )", "E. Montos pequeños para pequeños emprendedores."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Oferta para una cocina de S/800 (datos de estudio)</th><th>TEA</th><th>Total a pagar</th></tr>\n'
              '        <tr><td>Oferta A</td><td>20%</td><td>S/880</td></tr>'
              '<tr><td>Oferta B</td><td>35%</td><td>S/940</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa las dos ofertas para comprar la cocina y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué oferta conviene? (0.5) (b) ¿Cuánto se ahorra con ella? (0.5) (c) ¿Qué otro dato conviene revisar además del total? (1)</p>\n')
    h += AP(17, "Calcula el interés simple de S/1,000 al 1.5% mensual durante 4 meses y el total a pagar.", "3")
    h += AP(18, "El emprendedor gana S/900 al mes y le ofrecen una cuota de S/400. (a) ¿Qué porcentaje del ingreso representa la cuota? (1) (b) ¿Qué aconseja la regla del tercio? (1) (c) ¿Qué alternativas tiene? (1)", "3")
    h += AP(19, "¿Por qué conviene pagar las cuotas puntualmente aunque sean pequeñas?", "1")
    h += AP(20, "Menciona un anuncio de crédito que hayas visto cerca de tu casa y explica qué dato falta que muestre.", "1")
    return h


SOL_B = [
    ("B", "La tasa de interés mide el costo del dinero en porcentaje."),
    ("D", "Plazo: el tiempo acordado para devolver."),
    ("C", "I = 500 × 0.02 × 2 = S/20."),
    ("A", "El empresarial financia la producción."),
    ("D", "En el hipotecario, la garantía es la vivienda."),
    ("A", "La entidad evalúa la capacidad de pago antes de aprobar."),
    ("C", "Regla de estudio: no superar cerca de un tercio del ingreso."),
    ("B", "El historial se registra en las centrales de riesgo."),
    ("F", "No es gratis. Corrección: se devuelve con interés, en los plazos acordados."),
    ("V", "La TEA es la base anual de comparación."),
    ("F", "Es al revés. Corrección: a mayor TEA, mayor costo del crédito."),
    ("V", "El crédito empresarial financia producción y empleo."),
    ("plazo", "El tiempo acordado para devolver en cuotas."),
    ("sobreendeudamiento", "Las cuotas superan la capacidad de pago."),
    ("1-B; 2-D; 3-A; 4-C; 5-E", "Consumo (B), hipotecario (D), empresarial (A), tarjeta (C), microcrédito (E)."),
    ("(a) la oferta A; (b) S/60; (c) la cuota frente al ingreso y las condiciones del contrato",
     "(a) Con la misma deuda, la TEA menor cuesta menos. (b) 940 − 880 = S/60. (c) La cuota mensual frente al ingreso y las comisiones o gastos del contrato."),
    ("Respuesta esperada",
     "I = C × i × t = 1,000 × 0.015 × 4 = S/60; total a pagar = 1,000 + 60 = S/1,060."),
    ("Respuesta esperada",
     "(a) 400 ÷ 900 ≈ 44.4%. (b) La cuota supera la regla de estudio del tercio: el crédito puede asfixiar el presupuesto. (c) Renegociar plazo o monto, o no tomar el crédito; se admite cualquier análisis equivalente."),
    ("Respuesta esperada",
     "Porque el pago puntual cuida el historial en las centrales de riesgo: el próximo crédito llega más fácil y en mejores condiciones."),
    ("Respuesta esperada",
     "Por ejemplo «crédito fácil sin papeles»: suele faltar la TEA, la cuota y la autorización de la SBS. Se admite cualquier ejemplo razonado."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 12 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "El pago total de un crédito reúne:", ["solo el interés.",
                                                      "solo la garantía.",
                                                      "el capital más el interés.",
                                                      "la lista de la SBS."], "0.5")
    h += OM(2, "El crédito de consumo sirve para:", ["comprar bienes durables del hogar.",
                                                     "construir una ciudadela.",
                                                     "emitir la moneda.",
                                                     "supervisar entidades."], "0.5")
    h += OM(3, "La garantía es:", ["un descuento de la tienda.",
                                   "una publicidad engañosa.",
                                   "la fecha de fundación.",
                                   "el respaldo que se entrega por el crédito."], "0.5")
    h += OM(4, "El microcrédito atiende sobre todo a:", ["los ministerios.",
                                                         "los pequeños emprendedores.",
                                                         "las aduanas.",
                                                         "las embajadas."], "0.5")
    h += OM(5, "Si el plazo se alarga con la misma tasa mensual, el interés simple total:", ["desaparece.",
                                                                                             "baja siempre.",
                                                                                             "aumenta, porque multiplica por más tiempo.",
                                                                                             "no cambia nunca."], "0.5")
    h += OM(6, "Antes de firmar un crédito, la persona prudente:", ["compara la TEA, lee el contrato y verifica la autorización de la SBS.",
                                                                    "firma sin leer, por rapidez.",
                                                                    "paga un adelanto a un desconocido.",
                                                                    "cuenta solo la cuota del primer mes."], "0.5")
    h += OM(7, "La ganancia del intermediario financiero proviene de:", ["los regalos de los clientes.",
                                                                         "la venta de monedas.",
                                                                         "las multas del tránsito.",
                                                                         "la diferencia entre lo que paga por los depósitos y lo que cobra por los créditos."], "0.5")
    h += OM(8, "El sobreendeudamiento se evita sobre todo:", ["pidiendo varios créditos a la vez.",
                                                              "comparando la cuota con el ingreso antes de firmar.",
                                                              "ocultando las deudas.",
                                                              "pagando solo el interés."], "0.5")
    h += VF(9, "En el interés simple, el interés crece con el plazo cuando la tasa no cambia.")
    h += VF(10, "La garantía es un regalo que la entidad entrega al cliente.")
    h += VF(11, "La SBS supervisa a las entidades que ofrecen créditos al público.")
    h += VF(12, "El historial de pagos no influye en los créditos futuros.")
    h += AP(13, "Completa: la " + LINEA() + " es el respaldo que se entrega por un crédito, como la vivienda en el hipotecario.", "1")
    h += AP(14, "Completa: el crédito de montos pequeños para los emprendedores se llama " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Interés ( )", "E. Precio del dinero ajeno."),
        ("Principal ( )", "B. Monto prestado que se devuelve."),
        ("Cuota ( )", "A. Pago periódico de capital e interés."),
        ("Central de riesgo ( )", "C. Donde se registra el historial de pagos."),
        ("Sobreendeudamiento ( )", "D. Cuotas que superan la capacidad de pago."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Dato del microcrédito del taller (datos de estudio)</th><th>Valor</th></tr>\n'
              '        <tr><td>Monto</td><td>S/1,500</td></tr>'
              '<tr><td>Tasa mensual</td><td>2%</td></tr>'
              '<tr><td>Plazo</td><td>6 meses</td></tr>'
              '<tr><td>Cuota mensual</td><td>S/280</td></tr>'
              '<tr><td>Ingreso mensual del taller</td><td>S/600</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los datos del microcrédito del taller y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué interés simple genera en todo el plazo? (0.5) (b) ¿Cuánto se pagará en total? (0.5) (c) ¿La cuota cabe en la regla del tercio del ingreso? (1)</p>\n')
    h += AP(17, "Calcula el interés simple de S/450 al 2% mensual durante 3 meses y el total a pagar.", "3")
    h += AP(18, "La señora de la huerta ya paga un crédito y quiere otro para electrodomésticos. (a) ¿Qué debe revisar antes de pedirlo? (1) (b) ¿Qué alternativas tiene si no cabe la cuota? (1) (c) ¿Qué conclusión redactaría? (1)", "3")
    h += AP(19, "¿Por qué la TEA es mejor guía para comparar que el monto de la primera cuota?", "1")
    h += AP(20, "¿Qué pasaría con la producción del barrio si nadie devolviera sus créditos?", "1")
    return h


SOL_C = [
    ("C", "El total a pagar reúne capital e interés."),
    ("A", "El consumo financia bienes durables del hogar."),
    ("D", "La garantía es el respaldo del crédito."),
    ("B", "El microcrédito atiende a los pequeños emprendedores."),
    ("C", "Más tiempo con la misma tasa multiplica más el interés."),
    ("A", "Comparar tasa, leer el contrato y verificar autorización son reglas de prudencia."),
    ("D", "El intermediario gana la diferencia entre depósitos y créditos."),
    ("B", "Comparar la cuota con el ingreso antes de firmar."),
    ("V", "I = C × i × t: con t mayor, I crece."),
    ("F", "No es un regalo. Corrección: la garantía es el respaldo que entrega el cliente, como la vivienda."),
    ("V", "Autoriza y supervisa a las entidades."),
    ("F", "Sí influye. Corrección: el historial se registra en las centrales de riesgo y abre o cierra condiciones."),
    ("garantía", "El respaldo del crédito."),
    ("microcrédito", "Montos pequeños para pequeños emprendedores."),
    ("1-E; 2-B; 3-A; 4-C; 5-D", "Interés (E), principal (B), cuota (A), central de riesgo (C), sobreendeudamiento (D)."),
    ("(a) S/180; (b) S/1,680; (c) no: S/280 de S/600 son cerca del 47%",
     "(a) I = 1,500 × 0.02 × 6 = S/180. (b) 1,500 + 180 = S/1,680. (c) 280 ÷ 600 ≈ 46.7%, muy por encima de un tercio: convendría un plazo mayor con cuota menor o un monto menor."),
    ("Respuesta esperada",
     "I = C × i × t = 450 × 0.02 × 3 = S/27; total a pagar = 450 + 27 = S/477."),
    ("Respuesta esperada",
     "(a) La suma de cuotas frente al ingreso y la tasa anual de la nueva deuda. (b) Esperar, elegir un monto menor o un plazo mayor comparando el costo total. (c) La deuda prudente respeta la capacidad de pago; se admite cualquier análisis equivalente."),
    ("Respuesta esperada",
     "Porque la TEA expresa el costo anual completo en una base comparable, mientras la primera cuota puede esconder tasas, plazos y comisiones distintas."),
    ("Respuesta esperada",
     "Las entidades dejarían de prestar, el ahorro no circularía y los negocios se quedarían sin financiamiento: la devolución puntual sostiene el circuito del tema 11."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 12 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: crédito y tasas de interés.</strong> Del concepto y sus elementos a los tipos de crédito del Perú, la medición del costo (TEA e interés simple) y las reglas de prudencia, con los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="410" viewBox="0 0 780 410" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m12c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="280" y="14" width="220" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">CRÉDITO</text>
        <line x1="390" y1="56" x2="390" y2="74" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m12c)"/>
        <rect x="170" y="76" width="440" height="50" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="390" y="96" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">ELEMENTOS</text>
        <text x="390" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">capital o principal · plazo · tasa de interés · cuota · garantía</text>
        <line x1="390" y1="126" x2="120" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m12c)"/>
        <line x1="390" y1="126" x2="390" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m12c)"/>
        <line x1="390" y1="126" x2="660" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m12c)"/>
        <rect x="40" y="154" width="250" height="104" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="165" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#5b3d86">TIPOS DE CRÉDITO</text>
        <text x="165" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">consumo · hipotecario</text>
        <text x="165" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">empresarial · tarjeta · microcrédito</text>
        <text x="165" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">cada destino tiene su tipo</text>
        <rect x="265" y="154" width="250" height="104" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="390" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">MEDIR EL COSTO</text>
        <text x="390" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">TEA: costo anual comparado</text>
        <text x="390" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">interés simple: I = C × i × t</text>
        <text x="390" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">leer el contrato antes de firmar</text>
        <rect x="490" y="154" width="250" height="104" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="615" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">PRUDENCIA</text>
        <text x="615" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">la cuota cabe en el presupuesto</text>
        <text x="615" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">regla de estudio: cerca de un tercio</text>
        <text x="615" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">evitar el sobreendeudamiento</text>
        <line x1="390" y1="258" x2="390" y2="288" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m12c)"/>
        <rect x="210" y="290" width="360" height="62" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="310" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#1f3a5f">HISTORIAL Y SUPERVISIÓN</text>
        <text x="390" y="328" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">central de riesgos: pagar puntual abre condiciones · SBS supervisa a las entidades</text>
        <text x="390" y="346" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">comparar la TEA y firmar solo con entidades autorizadas</text>
        <rect x="150" y="360" width="480" height="40" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="390" y="378" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">PERÚ Y PIURA HOY</text>
        <text x="390" y="394" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">agencias alrededor del mercado · microcrédito del mototaxi · comparar tasas en la misma calle</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El flujo del crédito, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) recuadro de la entidad; (2) flecha «principal hoy»; (3) recuadro del prestatario; (4) flecha de regreso «cuotas: capital + interés»; (5) marco del plazo y la TEA; (6) pregunta a la sección. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Pasos para dibujar el flujo del crédito">
        <defs>
          <marker id="m12d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="70" y="150" width="130" height="64" rx="7" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="135" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">paso 1</text>
        <text x="135" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">entidad autorizada</text>
        <line x1="200" y1="170" x2="280" y2="170" stroke="#20242c" stroke-width="2" marker-end="url(#m12d)"/>
        <text x="240" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">paso 2: principal hoy</text>
        <rect x="285" y="140" width="130" height="84" rx="7" fill="#fff7ec" stroke="#8a5a13" stroke-width="2"/>
        <text x="350" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">paso 3</text>
        <text x="350" y="184" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">prestatario</text>
        <text x="350" y="204" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">produce o resuelve</text>
        <line x1="420" y1="192" x2="500" y2="192" stroke="#20242c" stroke-width="2" marker-end="url(#m12d)"/>
        <text x="460" y="180" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">paso 4: cuotas</text>
        <line x1="500" y1="214" x2="420" y2="214" stroke="#3c6e3c" stroke-width="2" marker-end="url(#m12d)"/>
        <text x="460" y="234" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#3c6e3c">capital + interés</text>
        <rect x="505" y="150" width="130" height="64" rx="7" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="570" y="178" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">regreso</text>
        <text x="570" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">devolución en cuotas</text>
        <rect x="60" y="110" width="590" height="130" rx="9" fill="none" stroke="#7a1e1e" stroke-width="1.8" stroke-dasharray="6 4"/>
        <text x="355" y="102" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">paso 5: marco del plazo y la TEA (las reglas del préstamo)</text>
        <rect x="120" y="256" width="460" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="350" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Pregunta a la sección: ¿por qué la flecha del principal sale y la de las cuotas regresa más pesada?</text>
        <text x="350" y="292" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">porque el dinero ajeno se paga: capital más interés</text>
        <text x="350" y="322" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Esquema ilustrativo para la clase; montos y tasas de estudio, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Cuánto cuesta de verdad «comprar ahora y pagar después»?"<br>'
         '☐ Conectar: el tema 11 definió el interés como precio del dinero ajeno; hoy lo medimos.<br>'
         '☐ Anunciar el tema: el crédito, sus elementos y sus tasas.'),
        ("Bloque 1<br>(12 min)",
         '☐ Elementos del crédito: capital, plazo, tasa, cuota y garantía.<br>'
         '☐ Crédito productivo frente a crédito impulsivo.<br>'
         '☐ Primer check: rotular los cinco elementos en el ejemplo de la bodega.'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar el cálculo paso a paso (Figura 2 de este documento).<br>'
         '☐ Fórmula I = C × i × t con S/400 al 1.5% por 5 meses.<br>'
         '☐ Segundo check: resolver S/200 al 2% por 3 meses en el cuaderno.'),
        ("Bloque 3<br>(12 min)",
         '☐ Tipos de crédito del Perú: consumo, hipotecario, empresarial, tarjeta, microcrédito.<br>'
         '☐ TEA y comparación de ofertas; la TCEA suma comisiones y gastos.<br>'
         '☐ Leer la tabla de tipos (Tabla 3 de este documento) con ejemplos del barrio.'),
        ("Bloque 4<br>(9 min)",
         '☐ Regla del tercio y señales del sobreendeudamiento.<br>'
         '☐ Central de riesgos: el valor de pagar puntual.<br>'
         '☐ Errores frecuentes: confundir capital con cuota.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Los elementos del crédito (versión corta)",
         ["Elemento", "Qué es", "Ejemplo"],
         [24, 40, 36],
         [
             ("Capital o principal", "El monto prestado", "S/2,000 de la bodega"),
             ("Plazo", "El tiempo de devolución", "Doce meses"),
             ("Tasa de interés", "El costo en porcentaje", "24% de TEA"),
             ("Cuota", "El pago periódico", "S/210 cada mes"),
             ("Garantía", "El respaldo entregado", "La vivienda en el hipotecario"),
         ]),
        ("Tabla 3. Tipos de crédito (versión corta)",
         ["Tipo", "Para qué", "Ejemplo"],
         [28, 38, 34],
         [
             ("Consumo", "Bienes durables del hogar", "La cocina en cuotas"),
             ("Hipotecario", "Vivienda, con garantía", "El cuarto propio"),
             ("Empresarial", "La producción del negocio", "El capital de la bodega"),
             ("Tarjeta de crédito", "Pagar hoy, cancelar en la fecha", "La compra del mercado"),
             ("Microcrédito", "Montos pequeños", "El mototaxi o el taller"),
         ]),
        ("Tabla 4. El interés simple (versión corta, datos de estudio)",
         ["Dato", "Valor"],
         [50, 50],
         [
             ("Capital (C)", "S/400"),
             ("Tasa mensual (i)", "1.5% = 0.015"),
             ("Plazo (t)", "5 meses"),
             ("Interés (I = C × i × t)", "400 × 0.015 × 5 = S/30"),
             ("Total a pagar", "S/430"),
         ]),
        ("Tabla 5. Señales de alerta y reglas de prudencia (versión corta)",
         ["Señal de alerta", "Regla prudente"],
         [50, 50],
         [
             ("Cuotas que consumen más de la mitad del ingreso", "La regla del tercio: cuota cerca de un tercio o menos"),
             ("«Crédito fácil» sin tasas ni papeles", "Comparar la TEA y leer el contrato completo"),
             ("Un crédito nuevo para pagar el anterior", "Consultar y ordenar antes de endeudarse más"),
             ("Entidad fuera de la lista pública", "Comprobar la autorización en la lista de la SBS"),
         ]),
    ]
    errores = [
        "Confundir capital con cuota. Corrección: el capital es el monto total prestado; la cuota es el pago periódico que lo devuelve con interés.",
        "Sumar la tasa sin el tiempo. Corrección: el interés simple multiplica capital por tasa por tiempo (I = C × i × t).",
        "Comparar créditos por la primera cuota. Corrección: comparar la TEA y las condiciones completas del contrato.",
        "Creer que la tarjeta usa el ahorro propio. Corrección: usa la línea de crédito de la entidad y se cancela en la fecha indicada.",
        "Ignorar la regla del tercio. Corrección: si las cuotas superan cerca de un tercio del ingreso, hay alerta de sobreendeudamiento.",
    ]
    preguntas = [
        "¿Qué conviene revisar primero: la cuota del primer mes o la TEA del contrato?",
        "¿Por qué un crédito para herramientas del taller puede ser una buena deuda?",
        "¿Qué tres señales anuncian un sobreendeudamiento?",
        "¿Quién supervisa a la entidad que presta en el barrio y cómo se comprueba?",
    ]
    cotejo = [
        "Explicar el crédito y sus cinco elementos con un ejemplo del barrio.",
        "Calcular el interés simple con la fórmula I = C × i × t.",
        "Comparar dos ofertas usando la TEA.",
        "Clasificar los tipos de crédito según su destino.",
        "Aplicar la regla del tercio y las reglas de prudencia antes de firmar.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar la cadena del crédito primero y fijar el marco del plazo y la TEA con doble trazo; cerrar con doble marco la regla del tercio: es la que más protege el presupuesto familiar.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que rotule las flechas (principal hoy, cuotas de regreso) antes de mostrar los rótulos, y cerrar preguntando qué pasa si la cuota no cabe en el ingreso. Recordar el enlace con el tema 13: el consumidor y la informalidad económica.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
