#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 13 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_2do_tpl as tpl
from ed_2do_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_2do13 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (porcentaje de informalidad)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (causas de la informalidad)", "1"),
    ("Razonamiento (papel del consumidor)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 13 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El agente que usa bienes y servicios para satisfacer necesidades es:", ["el productor.",
                                                                                        "el transportista.",
                                                                                        "el consumidor.",
                                                                                        "el cobrador."], "0.5")
    h += OM(2, "El derecho que exige precios y características claras y ciertas es:", ["la información veraz.",
                                                                                       "el sorteo de la tienda.",
                                                                                       "la fila del banco.",
                                                                                       "el descuento por volumen."], "0.5")
    h += OM(3, "El libro de reclamaciones es:", ["opcional para todos.",
                                                 "un cuaderno del aula.",
                                                 "un registro libre de la feria.",
                                                 "obligatorio para los establecimientos."], "0.5")
    h += OM(4, "El instituto que protege a los consumidores en el Perú es el:", ["BCRP.",
                                                                                "Indecopi.",
                                                                                "SUNAT.",
                                                                                "SBS."], "0.5")
    h += OM(5, "La informalidad económica implica operar:", ["con RUC al día.",
                                                             "con factura electrónica.",
                                                             "sin registro ni normas básicas.",
                                                             "solo en centros comerciales."], "0.5")
    h += OM(6, "El trabajador informal carece de:", ["contrato, seguros y beneficios.",
                                                     "clientes en el barrio.",
                                                     "alimentos y transporte.",
                                                     "herramientas de trabajo."], "0.5")
    h += OM(7, "La evasión tributaria reduce:", ["las filas del mercado.",
                                                 "el precio de los productos.",
                                                 "el número de vendedores.",
                                                 "los recursos para los servicios públicos."], "0.5")
    h += OM(8, "El registro único de contribuyentes (RUC) lo entrega:", ["la feria del distrito.",
                                                                         "la SUNAT.",
                                                                         "el BCRP.",
                                                                         "la SBS."], "0.5")
    h += VF(9, "El consumidor está al final de la cadena producción–distribución–consumo.")
    h += VF(10, "El libro de reclamaciones es opcional para los establecimientos.")
    h += VF(11, "Pedir la boleta o factura apoya la formalidad y documenta el reclamo.")
    h += VF(12, "La informalidad no afecta al país porque el dinero igual circula.")
    h += AP(13, "Completa: las quejas del cliente se registran en el Libro de " + LINEA() + ".", "1")
    h += AP(14, "Completa: la actividad sin registro ni licencias se llama economía " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Consumidor ( )", "E. Persona que usa bienes y servicios."),
        ("Indecopi ( )", "A. Instituto protector del consumidor."),
        ("RUC ( )", "C. Registro tributario que entrega la SUNAT."),
        ("Boleta ( )", "B. Comprobante que documenta la venta."),
        ("Evasión tributaria ( )", "D. No pagar los tributos que corresponden."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Dato de la tienda escolar (datos de estudio)</th><th>Cantidad</th></tr>\n'
              '        <tr><td>Clientes del día</td><td>20</td></tr>'
              '<tr><td>Clientes que pidieron su boleta</td><td>12</td></tr>'
              '<tr><td>Clientes sin comprobante</td><td>8</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los datos del día en la tienda y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué porcentaje de clientes pidió su comprobante? (0.5) (b) ¿Qué apoya pedir la boleta? (0.5) (c) ¿Qué debería hacer la tienda con sus ventas registradas? (1)</p>\n')
    h += AP(17, "En una feria de estudio hay 20 puestos y 13 operan sin RUC. Calcule el porcentaje informal y explique qué muestra el dato.", "3")
    h += AP(18, "Compró un producto vencido en una tienda formal y guardó la boleta. (a) ¿Qué derecho se incumple? (1) (b) ¿Qué pasos sigue el reclamo? (1) (c) ¿Qué institución protege al consumidor? (1)", "3")
    h += AP(19, "¿Por qué pedir la boleta es una decisión económica y ciudadana al mismo tiempo?", "1")
    h += AP(20, "Menciona una situación de tu barrio donde la formalidad ayudaría a un negocio pequeño, y explica por qué.", "1")
    return h


SOL_A = [
    ("C", "El consumidor usa bienes y servicios para satisfacer necesidades."),
    ("A", "Información veraz: datos claros y ciertos."),
    ("D", "El libro de reclamaciones es obligatorio para los establecimientos."),
    ("B", "El Indecopi protege a los consumidores."),
    ("C", "Informalidad: sin registro ni normas básicas."),
    ("A", "Sin contrato, sin seguros, sin beneficios."),
    ("D", "La evasión reduce los tributos que financian servicios."),
    ("B", "El RUC lo entrega la SUNAT."),
    ("V", "Es el punto final de la cadena económica."),
    ("F", "No es opcional. Corrección: es obligatorio; el establecimiento debe ponerlo a disposición del cliente."),
    ("V", "La boleta declara la venta y sustenta el reclamo."),
    ("F", "Sí afecta. Corrección: reduce tributos, deja sin protección al trabajador y compite deslealmente."),
    ("Reclamaciones", "El registro de quejas del establecimiento."),
    ("informal", "Sin registro ni licencias."),
    ("1-E; 2-A; 3-C; 4-B; 5-D", "Consumidor (E), Indecopi (A), RUC (C), boleta (B), evasión (D)."),
    ("(a) 60%; (b) la formalidad y el reclamo documentado; (c) declarar la operación y tributar",
     "(a) 12 ÷ 20 = 0.60 → 60%. (b) Cada boleta declara la venta y protege al cliente. (c) Con ventas registradas, la tienda tributa y puede acceder al crédito formal."),
    ("Respuesta esperada",
     "13 ÷ 20 = 0.65 → 65%. Muestra que en esa feria de estudio la informalidad es mayoría, con menos tributos para el país y menos protección para los trabajadores."),
    ("Respuesta esperada",
     "(a) El derecho a la salud e inocuidad del producto. (b) Registrar el reclamo en el libro de reclamaciones y presentar la boleta guardada. (c) El Indecopi, que orienta y sanciona."),
    ("Respuesta esperada",
     "Porque documenta la venta para el reclamo (derecho del consumidor) y declara la operación al Estado (tributos que financian servicios): protege al cliente y apoya la formalidad."),
    ("Respuesta esperada",
     "Por ejemplo un taller con RUC podría pedir crédito, vender a instituciones y crecer con contratos. Se admite cualquier situación correcta."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 13 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "La cadena producción–distribución–consumo termina en:", ["la fábrica.",
                                                                        "el transporte.",
                                                                        "la aduana.",
                                                                        "el consumidor."], "0.5")
    h += OM(2, "El derecho a la salud e inocuidad significa que el producto:", ["no daña la salud del consumidor.",
                                                                                "cueste menos que la competencia.",
                                                                                "tenga un envase llamativo.",
                                                                                "venga del extranjero."], "0.5")
    h += OM(3, "La publicidad engañosa:", ["es recomendable si el precio es bueno.",
                                           "ayuda al mercado a crecer.",
                                           "está prohibida y se sanciona.",
                                           "es un derecho del vendedor."], "0.5")
    h += OM(4, "El empleo informal se caracteriza por:", ["contratos con beneficios.",
                                                          "trabajo sin contrato ni beneficios.",
                                                          "jubilaciones pagadas por el Estado.",
                                                          "bonos y aguinaldo garantizados."], "0.5")
    h += OM(5, "Una causa frecuente de la informalidad es:", ["el exceso de boletas.",
                                                              "el sobreprecio de la feria.",
                                                              "el ahorro bancario.",
                                                              "el costo y el tiempo de formalizarse."], "0.5")
    h += OM(6, "La competencia desleal perjudica sobre todo a:", ["los comerciantes que sí cumplen las normas.",
                                                                  "los ministerios.",
                                                                  "los turistas.",
                                                                  "las agencias de viaje."], "0.5")
    h += OM(7, "La formalización abre al negocio:", ["la evasión de tributos.",
                                                     "el trabajo sin contrato.",
                                                     "el acceso al crédito formal.",
                                                     "la venta sin registro."], "0.5")
    h += OM(8, "Los tributos que pagan los comercios formales financian:", ["las ofertas del mercado.",
                                                                            "los servicios públicos.",
                                                                            "la publicidad engañosa.",
                                                                            "las deudas privadas."], "0.5")
    h += VF(9, "La informalidad es siempre una libre elección sin causas económicas.")
    h += VF(10, "Las encuestas nacionales miden el empleo informal del país.")
    h += VF(11, "El consumidor no tiene ninguna herramienta ante las malas prácticas.")
    h += VF(12, "Una MYPE formal puede acceder al crédito y contratar con beneficios.")
    h += AP(13, "Completa: el derecho que exige información cierta sobre el producto es la información " + LINEA() + ".", "1")
    h += AP(14, "Completa: el proceso de inscribir el negocio para operar en la legalidad se llama " + LINEA() + ".", "1")
    rel = rel_tabla([
        ("Barrera de entrada ( )", "D. Costo y trámites que frenan el registro."),
        ("Desempleo ( )", "A. Empuja a la venta ambulante."),
        ("Evasión tributaria ( )", "C. Reduce los recursos del Estado."),
        ("Competencia desleal ( )", "B. Perjudica al comerciante que cumple."),
        ("Formalización ( )", "E. Abre crédito y crecimiento."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Dato de la bodega (datos de estudio)</th><th>Bodega A</th><th>Bodega B</th></tr>\n'
              '        <tr><td>Registro y licencia</td><td>Sí</td><td>No</td></tr>'
              '<tr><td>Entrega boleta</td><td>Sí</td><td>No</td></tr>'
              '<tr><td>Acceso al crédito formal</td><td>Sí</td><td>No</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la comparación de las dos bodegas del barrio y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Cuál puede crecer con un crédito formal? (0.5) (b) ¿Por qué el cliente prefiere pedir la boleta en la A? (0.5) (c) ¿Qué pasos seguiría la B para formalizar? (1)</p>\n')
    h += AP(17, "En una huerta de estudio trabajan 60 personas y 39 lo hacen en informalidad. Calcule el porcentaje informal y comente el resultado.", "3")
    h += AP(18, "La familia compró una «oferta» cuyo precio cobrado no coincidía con el anunciado y no le entregaron comprobante. (a) ¿Qué derechos se incumplen? (1) (b) ¿Qué pasos siguen? (1) (c) ¿Qué aprende la familia para la próxima compra? (1)", "3")
    h += AP(19, "¿Por qué decimos que cada compra con comprobante es una decisión de ciudadanía económica?", "1")
    h += AP(20, "Menciona un oficio común en tu ciudad y explica qué ganaría su trabajador al formalizarse.", "1")
    return h


SOL_B = [
    ("D", "El consumidor es el punto final de la cadena."),
    ("A", "Salud e inocuidad: el producto no debe dañar la salud."),
    ("C", "La publicidad engañosa está prohibida; el Indecopi la sanciona."),
    ("B", "Empleo informal: sin contrato ni beneficios."),
    ("D", "El costo y el tiempo de formalizar frenan el registro."),
    ("A", "La deslealtad golpea a quien paga y cumple."),
    ("C", "La formalidad abre el crédito formal."),
    ("B", "Los tributos financian los servicios públicos."),
    ("F", "Hay causas. Corrección: el desempleo, las barreras para formalizar y la poca información empujan a la informalidad."),
    ("V", "El INEI mide el empleo informal en encuestas permanentes."),
    ("F", "Sí tiene herramientas. Corrección: el libro de reclamaciones, la boleta guardada y el Indecopi lo protegen."),
    ("V", "Formal: crédito, contratos y crecimiento."),
    ("veraz", "Información clara y cierta sobre el producto."),
    ("formalización", "Inscribir el negocio en la legalidad."),
    ("1-D; 2-A; 3-C; 4-B; 5-E", "Barrera (D), desempleo (A), evasión (C), deslealtad (B), formalización (E)."),
    ("(a) la bodega A; (b) porque la boleta documenta la compra y declara la venta; (c) RUC, licencia y comprobantes",
     "(a) La formal accede al crédito formal. (b) La boleta protege el reclamo y apoya la formalidad. (c) Primero el RUC en la SUNAT, luego la licencia municipal y después boletas con tributos al día."),
    ("Respuesta esperada",
     "39 ÷ 60 = 0.65 → 65%. La mayoría de la huerta de estudio trabaja sin contrato ni beneficios: el dato ilustra el empleo informal que las encuestas nacionales miden (dato de estudio)."),
    ("Respuesta esperada",
     "(a) Información veraz y el derecho a reclamar con comprobante. (b) Reclamar en el libro de reclamaciones y, de ser necesario, acudir al Indecopi. (c) Comparar el precio anunciado y pedir siempre su comprobante."),
    ("Respuesta esperada",
     "Porque declara la operación: financia servicios con tributos, protege el reclamo y premia a los comercios que cumplen."),
    ("Respuesta esperada",
     "Por ejemplo el mototaxi: con registro y licencia ganaría protección, crédito para su vehículo y confianza de los pasajeros. Se admite cualquier oficio razonado."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 13 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "Con su presupuesto limitado, el consumidor decide:", ["qué produce la fábrica.",
                                                                      "qué comprar, dónde y cuánto.",
                                                                      "las tasas del crédito.",
                                                                      "los tributos del país."], "0.5")
    h += OM(2, "En el Perú, los derechos del consumidor se reúnen en el Código de Protección y:", ["Trabajo Igualitario.",
                                                                                                    "Transparencia Bancaria.",
                                                                                                    "Comercio Exterior.",
                                                                                                    "Defensa del Consumidor."], "0.5")
    h += OM(3, "El reclamo ante el proveedor se registra en:", ["el libro de reclamaciones.",
                                                                "el almanaque del barrio.",
                                                                "la cartelera del cine.",
                                                                "el registro de la SBS."], "0.5")
    h += OM(4, "La informalidad empresarial opera:", ["con facturas y tributos al día.",
                                                      "con licencia municipal.",
                                                      "sin registro ni comprobantes.",
                                                      "con crédito formal aprobado."], "0.5")
    h += OM(5, "Sin boleta ni factura, el Estado pierde:", ["el nombre del cliente.",
                                                            "el horario de la tienda.",
                                                            "la lista de la feria.",
                                                            "tributos para los servicios públicos."], "0.5")
    h += OM(6, "Un ejemplo piurano donde conviven la formalidad y la informalidad son:", ["los talleres artesanales y los ambulantes de la región.",
                                                                                          "las oficinas del banco central.",
                                                                                          "las plantas de tratamiento.",
                                                                                          "las bases militares."], "0.5")
    h += OM(7, "La formalización comienza con:", ["la venta sin papeles.",
                                                  "la publicidad engañosa.",
                                                  "el RUC y la licencia municipal.",
                                                  "la evasión tributaria."], "0.5")
    h += OM(8, "El consumo responsable implica:", ["comprar por impulso en las ofertas.",
                                                   "comparar y elegir informado, con el presupuesto en orden.",
                                                   "gastar sin presupuesto el mismo día.",
                                                   "evitar los comprobantes de venta."], "0.5")
    h += VF(9, "La boleta protege al consumidor en su reclamo.")
    h += VF(10, "Todos los vendedores informales evaden a propósito.")
    h += VF(11, "La informalidad limita el acceso del negocio al crédito formal.")
    h += VF(12, "Formalizar solo sirve para pagar más.")
    h += AP(13, "Completa: el instituto que protege al consumidor en el Perú es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: la " + LINEA() + " tributaria ocurre cuando no se pagan los tributos que corresponden.", "1")
    rel = rel_tabla([
        ("Información veraz ( )", "B. Precios y características claras y ciertas."),
        ("Salud e inocuidad ( )", "E. El producto no daña la salud."),
        ("Indemnización o cambio ( )", "A. Reparación cuando el producto falla."),
        ("Libro de reclamaciones ( )", "C. Registro del reclamo del cliente."),
        ("Publicidad engañosa ( )", "D. Oferta que promete lo que no cumple."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Dato del taller de artesanía (datos de estudio)</th><th>Valor</th></tr>\n'
              '        <tr><td>Ventas mensuales sin boleta</td><td>S/3,000</td></tr>'
              '<tr><td>Tributos estimados al formalizar</td><td>S/150 al mes</td></tr>'
              '<tr><td>Crédito formal al que accedería</td><td>S/5,000</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los datos del taller de artesanía y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué pierde el taller informal? (0.5) (b) ¿Qué gana al formalizarse? (0.5) (c) ¿Qué haría usted como consumidor frente a este taller? (1)</p>\n')
    h += AP(17, "En una galería de estudio hay 50 puestos y 32 operan sin RUC. Calcule el porcentaje informal y comente el resultado.", "3")
    h += AP(18, "Un joven vende postres sin registro y quiere crecer. (a) ¿Qué causas lo mantienen informal? (1) (b) ¿Qué pasos seguiría para formalizar? (1) (c) ¿Qué conclusión redacta? (1)", "3")
    h += AP(19, "¿Por qué el reclamo sin boleta pierde fuerza?", "1")
    h += AP(20, "¿Qué pasaría si todos los comercios del barrio entregaran boleta o factura?", "1")
    return h


SOL_C = [
    ("B", "Con su presupuesto, el consumidor decide qué, dónde y cuánto comprar."),
    ("D", "Código de Protección y Defensa del Consumidor."),
    ("A", "El libro de reclamaciones registra la queja."),
    ("C", "Informalidad empresarial: sin registro ni comprobantes."),
    ("D", "Los tributos no pagados dejan de financiar servicios."),
    ("A", "Mercados, ambulantes y talleres muestran ambas rutas."),
    ("C", "RUC y licencia municipal son el punto de partida."),
    ("B", "Consumo responsable: comparar y elegir informado."),
    ("V", "La boleta es la evidencia del reclamo."),
    ("F", "No siempre. Corrección: hay causas estructurales, como el desempleo y las barreras para formalizar."),
    ("V", "Sin registro, la entidad formal no puede financiar el negocio."),
    ("F", "Da más. Corrección: la formalidad abre crédito, contratos y crecimiento."),
    ("Indecopi", "El instituto protector del consumidor."),
    ("evasión", "No pagar los tributos que corresponden."),
    ("1-B; 2-E; 3-A; 4-C; 5-D", "Información veraz (B), inocuidad (E), indemnización (A), libro (C), publicidad engañosa (D)."),
    ("(a) protección y acceso al crédito; (b) crédito formal, contratos y confianza; (c) pedir la boleta para apoyar su formalidad",
     "(a) Sin registro no accede al crédito ni a los contratos. (b) Con tributos al día, el taller gana financiamiento y confianza. (c) Exigir el comprobante premia la formalidad; se admite cualquier respuesta correcta."),
    ("Respuesta esperada",
     "32 ÷ 50 = 0.64 → 64%. La mayoría de la galería de estudio opera sin registro: menos tributos y menos protección (dato de estudio)."),
    ("Respuesta esperada",
     "(a) El costo y el tiempo que percibe, y la poca información sobre los trámites. (b) RUC en la SUNAT, licencia municipal y comprobantes de venta. (c) La formalización abre crédito y clientes nuevos; se admite cualquier análisis equivalente."),
    ("Respuesta esperada",
     "Porque sin comprobante no hay prueba documentada de la compra: la boleta es la evidencia que sostiene el reclamo ante el proveedor y el Indecopi."),
    ("Respuesta esperada",
     "Las ventas quedarían registradas, los tributos financiarían más servicios y los comercios tendrían historial para acceder al crédito: la ruta formal crecería en todo el barrio."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 13 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: consumidor e informalidad económica.</strong> Del consumidor y sus derechos al Indecopi y los comprobantes, la informalidad con sus causas y efectos y el camino de la formalización, con los ejemplos del Perú y de Piura. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="410" viewBox="0 0 780 410" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m13c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="280" y="14" width="220" height="42" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">CONSUMIDOR</text>
        <line x1="390" y1="56" x2="390" y2="74" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m13c)"/>
        <rect x="170" y="76" width="440" height="50" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="390" y="96" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">DERECHOS DEL CONSUMIDOR</text>
        <text x="390" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">información veraz · salud e inocuidad · indemnización · contra la publicidad engañosa</text>
        <line x1="390" y1="126" x2="120" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m13c)"/>
        <line x1="390" y1="126" x2="390" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m13c)"/>
        <line x1="390" y1="126" x2="660" y2="152" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m13c)"/>
        <rect x="40" y="154" width="250" height="104" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="165" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#5b3d86">INDECOPI Y COMPROBANTES</text>
        <text x="165" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">orienta y sanciona</text>
        <text x="165" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">libro de reclamaciones · boleta</text>
        <text x="165" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">el reclamo exige comprobante</text>
        <rect x="265" y="154" width="250" height="104" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="390" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">INFORMALIDAD ECONÓMICA</text>
        <text x="390" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">sin registro, sin licencia, sin contrato</text>
        <text x="390" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">causas: barreras, desempleo, poca info</text>
        <text x="390" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">efectos: sin tributos, sin protección</text>
        <rect x="490" y="154" width="250" height="104" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="615" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">FORMALIZACIÓN</text>
        <text x="615" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">RUC en la SUNAT · licencia</text>
        <text x="615" y="210" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">boletas y facturas · tributos</text>
        <text x="615" y="236" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">crédito y crecimiento</text>
        <line x1="390" y1="258" x2="390" y2="288" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m13c)"/>
        <rect x="210" y="290" width="360" height="62" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="390" y="310" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#8a5a13">DECISIÓN DEL CONSUMIDOR</text>
        <text x="390" y="328" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">consumo responsable · reclamar cuando se incumple</text>
        <text x="390" y="346" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">pedir siempre la boleta apoya la formalidad</text>
        <rect x="150" y="360" width="480" height="40" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="390" y="378" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">PERÚ Y PIURA HOY</text>
        <text x="390" y="394" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">mercados y ambulantes · mototaxis · talleres de Catacaos · el ejercicio: preguntar por el registro</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La cadena económica con sus dos rutas, dibujada paso a paso.</strong> Cómo dibujarla en la pizarra: (1) la cadena producción–distribución–consumo; (2) la ruta formal con registro y boleta; (3) la ruta informal sin registro; (4) los efectos de cada ruta en los lados; (5) pregunta a la sección. Esquema didáctico elaborado para la clase.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Pasos para dibujar la cadena con sus dos rutas">
        <defs>
          <marker id="m13d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="70" y="40" width="130" height="52" rx="7" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="135" y="62" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">paso 1</text>
        <text x="135" y="80" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">producción</text>
        <line x1="200" y1="66" x2="280" y2="66" stroke="#20242c" stroke-width="2" marker-end="url(#m13d)"/>
        <rect x="285" y="40" width="130" height="52" rx="7" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="350" y="62" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">paso 1</text>
        <text x="350" y="80" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">distribución</text>
        <line x1="415" y1="66" x2="495" y2="66" stroke="#20242c" stroke-width="2" marker-end="url(#m13d)"/>
        <rect x="500" y="40" width="130" height="52" rx="7" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="565" y="62" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#5b3d86">paso 1</text>
        <text x="565" y="80" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">consumo</text>
        <rect x="90" y="130" width="220" height="66" rx="7" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="200" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#3c6e3c">paso 2: ruta formal</text>
        <text x="200" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">RUC y licencia · boleta · tributos</text>
        <rect x="390" y="130" width="220" height="66" rx="7" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="500" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">paso 3: ruta informal</text>
        <text x="500" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">sin registro · sin comprobante</text>
        <rect x="90" y="212" width="220" height="54" rx="7" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="200" y="234" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">paso 4: efectos — crédito, contratos,</text>
        <text x="200" y="252" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">tributos que financian servicios</text>
        <rect x="390" y="212" width="220" height="54" rx="7" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="500" y="234" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">paso 4: efectos — sin protección,</text>
        <text x="500" y="252" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">sin crédito, evasión tributaria</text>
        <rect x="120" y="282" width="460" height="40" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="350" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Pregunta a la sección (paso 5): ¿qué gana el barrio cuando todas las ventas llevan boleta?</text>
        <text x="350" y="316" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">cada compra con comprobante apoya la ruta formal</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué gana y qué pierde un barrio cuando vende sin comprobante?"<br>'
         '☐ Conectar: el tema 12 cerró el crédito; hoy llegamos al punto final de la cadena.<br>'
         '☐ Anunciar el tema: el consumidor y la informalidad económica.'),
        ("Bloque 1<br>(12 min)",
         '☐ El consumidor en la cadena producción–distribución–consumo.<br>'
         '☐ Derechos del consumidor: información veraz, inocuidad, indemnización.<br>'
         '☐ Primer check: inventar un caso de reclamo con libro y boleta.'),
        ("Bloque 2<br>(13 min)",
         '☐ Indecopi y libro de reclamaciones: el reclamo documentado.<br>'
         '☐ Boleta y factura: proteger al cliente y declarar la venta.<br>'
         '☐ Segundo check: resolver el caso del precio cambiado en la caja.'),
        ("Bloque 3<br>(12 min)",
         '☐ La informalidad: qué es y dónde se la observa con respeto.<br>'
         '☐ Causas: barreras de entrada, desempleo, poca información.<br>'
         '☐ Efectos: sin protección, sin tributos, sin crédito.'),
        ("Bloque 4<br>(9 min)",
         '☐ Pasos de la formalización: RUC, licencia, comprobantes.<br>'
         '☐ El papel del consumidor: pedir siempre el comprobante.<br>'
         '☐ Errores frecuentes: creer que la boleta es opcional.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Derechos del consumidor (versión corta)",
         ["Derecho", "Consiste en", "Ejemplo"],
         [26, 40, 34],
         [
             ("Información veraz", "Precios y características ciertas", "El precio anunciado se respeta"),
             ("Salud e inocuidad", "El producto no daña la salud", "Alimentos con fecha vigente"),
             ("Indemnización", "Reparación si el producto falla", "El cambio del producto defectuoso"),
             ("Reclamo documentado", "Libro de reclamaciones y boleta", "La queja registrada y respaldada"),
         ]),
        ("Tabla 3. Formal frente a informal (versión corta)",
         ["Aspecto", "Formal", "Informal"],
         [24, 38, 38],
         [
             ("Registro", "RUC y licencia", "Sin registro ni licencia"),
             ("Comprobantes", "Boleta o factura", "Sin comprobante"),
             ("Trabajo", "Contrato y beneficios", "Sin contrato ni beneficios"),
             ("Tributos", "Paga y financia servicios", "Evasión tributaria"),
         ]),
        ("Tabla 4. Causas y efectos de la informalidad (versión corta)",
         ["Causa", "Efecto"],
         [50, 50],
         [
             ("Costo y tiempo de formalizar", "Negocios fuera del registro"),
             ("Desempleo y bajos ingresos", "Venta ambulante como refugio"),
             ("Poca información", "Miedo frente a los trámites"),
             ("Menor recaudación", "Menos recursos para servicios"),
         ]),
        ("Tabla 5. Pasos de la formalización (versión corta)",
         ["Paso", "Qué se hace", "Qué aporta"],
         [22, 42, 36],
         [
             ("RUC", "Inscribirse en la SUNAT", "Identidad tributaria"),
             ("Licencia", "Autorización municipal", "Operación legal en el distrito"),
             ("Comprobantes", "Boletas y facturas", "Confianza del cliente"),
             ("Tributos", "Declarar y pagar", "Servicios y acceso al crédito"),
         ]),
    ]
    errores = [
        "Creer que la boleta es un papel opcional. Corrección: documenta el reclamo y declara la venta al Estado.",
        "Confundir el Indecopi con la SUNAT. Corrección: el Indecopi protege al consumidor; la SUNAT administra el registro tributario.",
        "Pensar que la informalidad no tiene efectos. Corrección: deja sin protección al trabajador, evade tributos y compite deslealmente.",
        "Juzgar al vendedor informal sin ver las causas. Corrección: hay barreras, desempleo y poca información; la solución es facilitar la formalización.",
        "Olvidar que el reclamo exige comprobante. Corrección: guardar la boleta o factura es la evidencia del reclamo.",
    ]
    preguntas = [
        "¿Qué gana el barrio cuando las ventas llevan comprobante?",
        "¿Por qué el ambulante no formaliza de un día para otro?",
        "¿Qué tres derechos reclamarías en una compra con problemas?",
        "¿Cómo apoya el consumidor la formalidad con sus decisiones?",
    ]
    cotejo = [
        "Explicar el papel del consumidor en la cadena económica.",
        "Reconocer los derechos del consumidor y el papel del Indecopi.",
        "Diferenciar la ruta formal de la informal en registro, comprobantes y beneficios.",
        "Explicar las causas y los efectos de la informalidad económica.",
        "Describir los pasos de la formalización y el papel del comprobante.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar la cadena económica primero y fijar con doble trazo la regla «cada compra con comprobante apoya la formalidad»: es la decisión que el estudiante puede aplicar mañana mismo.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que complete la tabla formal–informal antes de mostrarla, y cerrar preguntando qué gana el barrio con boletas en todas las ventas. Con este tema se completa el temario del grado: enlazar con los temas 11 y 12 para repasar el circuito ahorro–crédito–consumo.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
