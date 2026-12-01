#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 03 de 2.º de secundaria — prácticas calificadas A/B/C, apuntes de pizarra y ensamblaje."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_share
import generar_tema11b as base
base.GRADO_CORTO = "2.º"
from generar_tema11b import practica_body, zona_docente_practica, VF
from generar_2do03 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body, CUE_A)
from ed_share import (doc_html, OM, AP, LINEA, comprobar_prohibidos, dist_letras,
                      DOC_SEP, DOC_CUE, DOC_PRA, DOC_APU, SUB_SEP, SUB_CUE, SUB_PRA, SUB_APU)

TIPOS_POND = (
    [("Opción múltiple", "0.5")] * 8
    + [("Verdadero o falso con justificación", "0.5")] * 4
    + [("Completar", "1")] * 2
    + [("Relacionar columnas", "2"),
       ("Interpretación de tabla", "2"),
       ("Ejercicio aplicado (tamaño de empresa)", "3"),
       ("Análisis de caso", "3"),
       ("Razonamiento (riesgo y beneficio)", "1"),
       ("Razonamiento (funciones del empresario)", "1")]
)


def pond_table(letra):
    filas = ""
    for i, (tipo, pts) in enumerate(TIPOS_POND, 1):
        filas += f'<tr><td>{i}</td><td>{tipo}</td><td>{pts}</td></tr>\n'
    return (f'    <table class="datos" id="pond-{letra}">\n'
            f'      <caption>Tabla de ponderación — Práctica {letra} (suma exacta: 20 puntos)</caption>\n'
            '      <tr><th style="width:16%;">Pregunta</th><th>Tipo</th><th style="width:20%;">Puntaje</th></tr>\n'
            f'      {filas}'
            '      <tr class="total"><td colspan="2">Total</td><td>20</td></tr>\n'
            '    </table>\n')

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 03 (2.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "Una empresa es:", ["una organización que combina factores productivos para producir bienes o servicios.", "cualquier reunión de personas.", "un impuesto del municipio.", "una cuenta de ahorros."], "0.5")
    h += OM(2, "La función del empresario que consiste en crear productos o métodos nuevos es:", ["dirigir.", "organizar.", "innovar.", "financiar."], "0.5")
    h += OM(3, "Según el DL n.º 1086, la microempresa tiene:", ["entre 1 y 10 trabajadores y ventas de hasta 150 UIT.", "hasta 500 trabajadores.", "ventas de más de 4300 UIT.", "más de 1000 trabajadores."], "0.5")
    h += OM(4, "El RUC se obtiene en:", ["la municipalidad.", "el banco.", "la caja municipal.", "la SUNAT."], "0.5")
    h += OM(5, "Una bodega que compra y vende productos sin transformarlos es una empresa:", ["productora.", "comercial.", "pública.", "financiera."], "0.5")
    h += OM(6, "El beneficio del negocio se calcula:", ["sumando las ventas a los gastos.", "restándole a las ventas todos los gastos.", "multiplicando los precios.", "dividiendo las ventas entre los trabajadores."], "0.5")
    h += OM(7, "Una pollería vende S/9,000 al mes y gasta S/7,600. Su resultado es:", ["pérdida de S/1,400.", "beneficio de S/16,600.", "beneficio de S/1,400.", "pérdida de S/16,600."], "0.5")
    h += OM(8, "El capital de trabajo sirve para:", ["decorar el local.", "pagar solo impuestos.", "regalar a los clientes.", "comprar insumos y pagar los gastos del día a día."], "0.5")
    h += VF(9, "El empresario asume el riesgo de que el negocio dé pérdidas.")
    h += VF(10, "La licencia de funcionamiento se tramita en el municipio.")
    h += VF(11, "Las MYPE son la mayoría de las empresas formales del Perú.")
    h += VF(12, "El riesgo empresarial garantiza ganancias al dueño del negocio.")
    h += AP(13, "Completa: El registro que otorga la SUNAT para identificar a la empresa es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: La ganancia del negocio después de cubrir los costos se llama " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. RUC ( )</td><td>A. Registro de la SUNAT.</td></tr>'
           '<tr><td>2. Microempresa ( )</td><td>B. Hasta 10 trabajadores, 150 UIT.</td></tr>'
           '<tr><td>3. Boleta o factura ( )</td><td>C. Comprobante de la venta.</td></tr>'
           '<tr><td>4. Indecopi ( )</td><td>D. Protege a los consumidores.</td></tr>'
           '<tr><td>5. Caja municipal ( )</td><td>E. Crédito para la MYPE.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mes</th><th>Ventas (S/)</th><th>Gastos (S/)</th><th>Resultado (S/)</th></tr>\n'
              '        <tr><td>1</td><td>9,000</td><td>8,200</td><td>800</td></tr>'
              '<tr><td>2</td><td>9,500</td><td>8,400</td><td>1,100</td></tr>'
              '<tr><td>3</td><td>8,000</td><td>8,400</td><td>−400</td></tr>'
              '<tr><td>4</td><td>9,800</td><td>8,600</td><td>1,200</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el resultado mensual de una pollería formal de Piura y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué muestra el resultado del mes 3 y cómo se llama? (0.5) (b) ¿Cuál fue el mejor mes y por qué? (1) (c) Menciona una decisión razonable del empresario para el mes siguiente al 3. (0.5)</p>\n')
    h += AP(17, "Suponiendo una UIT de S/5,000 (dato de estudio), calcula: (a) cuántas UIT vende al año una panadería con ventas de S/60,000. (1) (b) cuántas UIT vende una ferretería con ventas de S/300,000. (1) (c) clasifica ambas por tamaño según ventas. (1)", "3")
    h += AP(18, "Un taller de filigrana de Catacaos quiere vender a un hotel que exige factura. (a) ¿Qué le falta si hoy es informal? (1) (b) ¿Qué pasos de formalización debe dar? (1) (c) ¿Qué ventaja obtendrá además de vender al hotel? (1)", "3")
    h += AP(19, "¿Por qué se dice que el beneficio del empresario es la recompensa por asumir riesgo?", "1")
    h += AP(20, "¿Cuál de las funciones del empresario crees más difícil en un negocio de tu distrito y por qué?", "1")
    return h


SOL_A = [
    ("A", "La empresa combina factores para producir bienes o servicios con un fin determinado."),
    ("C", "Innovar es crear nuevos productos, métodos o mercados."),
    ("A", "Microempresa: 1 a 10 trabajadores y ventas de hasta 150 UIT."),
    ("D", "El RUC lo otorga la SUNAT; las licencias las da el municipio."),
    ("B", "La bodega compra y vende sin transformar: empresa comercial."),
    ("B", "Beneficio = ventas − todos los gastos."),
    ("C", "9,000 − 7,600 = S/1,400 de beneficio."),
    ("D", "El capital de trabajo financia insumos y gastos diarios."),
    ("V", "Asumir el riesgo es la función que define al empresario."),
    ("V", "La licencia de funcionamiento es municipal."),
    ("V", "Más de 90 de cada 100 empresas formales son MYPE."),
    ("F", "No hay garantía. Corrección: el riesgo implica que puede haber beneficio o pérdida."),
    ("RUC", "Registro Único de Contribuyentes."),
    ("beneficio", "Recompensa del empresario; puede ser también pérdida."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "RUC (A), microempresa (B), comprobante (C), Indecopi (D), caja municipal (E). Cada letra se usa una sola vez."),
    ("(a) pérdida de S/400: las ventas no cubrieron los gastos; (b) el mes 4, con S/1,200 de beneficio, el mejor resultado; (c) revisar gastos, negociar insumos o promocionar ventas para volver al beneficio",
     "(a) El resultado negativo es una pérdida. (b) El mes 4 tiene el mayor resultado positivo. (c) Cualquier decisión coherente."),
    ("Respuesta esperada",
     "(a) 60,000 ÷ 5,000 = 12 UIT. (b) 300,000 ÷ 5,000 = 60 UIT. (c) Ambas están bajo 150 UIT: según ventas son microempresas; la clasificación real usa también los trabajadores, y las cifras oficiales usan la UIT vigente."),
    ("Respuesta esperada",
     "(a) RUC, licencia municipal y comprobantes: es informal. (b) Obtener RUC en la SUNAT, tramitar la licencia en el municipio y emitir boletas y facturas. (c) Acceso a crédito de bancos o cajas, nuevos clientes institucionales y respaldo documentado; también declara sus impuestos."),
    ("Respuesta esperada",
     "El empresario invierte su dinero y tiempo sin garantía de resultado; si el negocio cubre costos y genera ganancia, esa ganancia remunera la decisión y el riesgo asumido. Si el resultado es negativo, la pérdida también la asume el empresario."),
    ("Respuesta esperada",
     "Se admite cualquier función con justificación: por ejemplo, planificar resulta difícil porque los precios de los insumos cambian, o innovar porque exige invertir sin saber si los clientes aceptarán el cambio."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 03 (2.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "La empresa productora se caracteriza por:", ["vender sin transformar nada.", "transformar materia prima en bienes.", "solo dar servicios.", "ser siempre del Estado."], "0.5")
    h += OM(2, "La mediana empresa, según la norma peruana, vende anualmente:", ["hasta 150 UIT.", "más de 150 y hasta 1700 UIT.", "más de 4300 UIT.", "más de 1700 y hasta 4300 UIT."], "0.5")
    h += OM(3, "La licencia de funcionamiento se tramita en:", ["la SUNAT.", "el Indecopi.", "la municipalidad.", "la caja municipal."], "0.5")
    h += OM(4, "La empresa pública pertenece:", ["al Estado.", "a una familia.", "a los bancos.", "a sus clientes."], "0.5")
    h += OM(5, "El riesgo empresarial implica:", ["que nunca hay pérdidas.", "que el Estado paga todo.", "que el resultado puede ser beneficio o pérdida.", "que el cliente asume el riesgo."], "0.5")
    h += OM(6, "Planificar en un negocio consiste en:", ["esperar a ver qué pasa.", "gastar sin registro.", "copiar a la competencia sin análisis.", "decidir con anticipación qué producir, cuánto y a qué precio."], "0.5")
    h += OM(7, "La entidad que protege a los consumidores cuando el producto falla es:", ["el Indecopi.", "la SUNAT.", "la caja municipal.", "el municipio."], "0.5")
    h += OM(8, "Una agencia de viajes es una empresa:", ["productora.", "de servicios.", "comercial.", "pública."], "0.5")
    h += VF(9, "La boleta protege al consumidor porque respalda su compra.")
    h += VF(10, "La gran empresa supera las 4300 UIT de ventas anuales.")
    h += VF(11, "El empresario planifica, organiza, dirige, innova y asume riesgo.")
    h += VF(12, "Un negocio informal puede recibir crédito formal con facilidad.")
    h += AP(13, "Completa: La autorización municipal para operar un negocio es la " + LINEA() + " de funcionamiento.", "1")
    h += AP(14, "Completa: La función del empresario que busca nuevos productos o mercados es " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Empresa productora ( )</td><td>A. Transforma materia prima.</td></tr>'
           '<tr><td>2. Empresa comercial ( )</td><td>B. Compra y vende sin transformar.</td></tr>'
           '<tr><td>3. Empresa de servicios ( )</td><td>C. Atiende necesidades sin producir bienes.</td></tr>'
           '<tr><td>4. RUC ( )</td><td>D. Registro de la SUNAT.</td></tr>'
           '<tr><td>5. Beneficio ( )</td><td>E. Recompensa del empresario.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Trimestre</th><th>Ventas (S/)</th><th>Gastos (S/)</th><th>Resultado (S/)</th></tr>\n'
              '        <tr><td>1</td><td>18,000</td><td>17,000</td><td>1,000</td></tr>'
              '<tr><td>2</td><td>20,000</td><td>18,500</td><td>1,500</td></tr>'
              '<tr><td>3</td><td>21,000</td><td>20,600</td><td>400</td></tr>'
              '<tr><td>4</td><td>24,000</td><td>21,800</td><td>2,200</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los resultados trimestrales de una ferretería formal y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Comprueba el resultado del trimestre 2. (0.5) (b) ¿Qué trimestre muestra el mejor margen entre ventas y gastos? (1) (c) ¿Qué decisión tomó el empresario en el trimestre 4 si las ventas crecieron manteniendo el control de gastos? (0.5)</p>\n')
    h += AP(17, "Suponiendo una UIT de S/5,000 (dato de estudio), un taller de mobiliario vende S/920,000 al año y una distribuidora de arroz vende S/1,100,000 al año. (a) Convierte ambas ventas a UIT. (1.5) (b) Clasifica cada una por tamaño según ventas. (1) (c) ¿Qué cambia para cada negocio al pasar de un rango a otro? (0.5)", "3")
    h += AP(18, "Una vendedora de desayunos informal quiere crecer: sueña con dos puestos y con una ayudante estable. (a) ¿Qué ventajas le daría formalizarse? (1) (b) ¿Qué obligaciones adquirirá? (1) (c) ¿Por qué la caja municipal es una opción natural de crédito para ella? (1)", "3")
    h += AP(19, "¿Por qué innovar puede ser arriesgado pero necesario para que un negocio crezca?", "1")
    h += AP(20, "¿En qué se diferencia decidir como empresario de decidir como consumidor?", "1")
    return h


SOL_B = [
    ("B", "La empresa productora transforma materia prima en bienes."),
    ("D", "Mediana empresa: más de 1700 y hasta 4300 UIT."),
    ("C", "La licencia de funcionamiento es municipal."),
    ("A", "La empresa pública pertenece al Estado."),
    ("C", "El riesgo implica beneficio o pérdida; nada está garantizado."),
    ("D", "Planificar es decidir con anticipación qué, cuánto y a qué precio."),
    ("A", "El Indecopi protege a los consumidores."),
    ("B", "La agencia de viajes atiende una necesidad sin producir bienes: servicios."),
    ("V", "La boleta respalda la compra y permite reclamos."),
    ("V", "Más de 4300 UIT: gran empresa."),
    ("V", "Son las cinco funciones del empresario."),
    ("F", "El informal no accede al crédito formal. Corrección: solo la empresa registrada puede recibir crédito formal de bancos y cajas."),
    ("licencia", "Autorización municipal de funcionamiento."),
    ("innovar", "Crear nuevos productos, métodos o mercados."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Productora (A), comercial (B), servicios (C), RUC (D), beneficio (E). Cada letra se usa una sola vez."),
    ("(a) 20,000 − 18,500 = S/1,500 de beneficio; (b) el trimestre 4: margen de 24,000 − 21,800 = S/2,200, el mayor; (c) creció con control de gastos: mejor organización o más ventas sin perder el control de costos",
     "(a) Ventas menos gastos. (b) El trimestre 4 tiene el mayor resultado. (c) Cualquier lectura coherente del crecimiento con gasto controlado."),
    ("Respuesta esperada",
     "(a) 920,000 ÷ 5,000 = 184 UIT; 1,100,000 ÷ 5,000 = 220 UIT. (b) Ambas superan las 150 UIT y no llegan a 1700 UIT: ambas son pequeñas empresas. (c) Cambia el rango de ventas, las obligaciones y el acceso a crédito; los límites los fija el DL n.º 1086."),
    ("Respuesta esperada",
     "(a) Acceso a crédito, nuevos clientes (instituciones que exigen factura), respaldo ante reclamos y posibilidad de crecer. (b) Obtener RUC y licencia, emitir comprobantes y declarar sus ingresos. (c) Las cajas municipales, como la Caja Piura, están orientadas a la micro y pequeña empresa con montos y plazos ajustados a su tamaño."),
    ("Respuesta esperada",
     "Innovar exige invertir sin garantía de aceptación; si acierta, el negocio crece y se diferencia de la competencia. Sin innovación, la competencia copia los productos y las ventas caen."),
    ("Respuesta esperada",
     "El consumidor decide sobre su propio bienestar con dinero ya recibido; el empresario decide sobre un negocio que combina trabajo ajeno, capital y riesgo, y responde con sus recursos ante pérdidas. Sus decisiones también afectan a trabajadores y clientes."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 03 (2.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "El empresario que abre un negocio asume:", ["el riesgo de pérdida.", "la garantía de ganancia.", "la obligación del Estado de pagarle.", "la certeza del éxito."], "0.5")
    h += OM(2, "La clasificación por tamaño del DL n.º 1086 usa principalmente:", ["el color del local.", "las ventas anuales en UIT.", "la edad del dueño.", "el nombre del negocio."], "0.5")
    h += OM(3, "Una fábrica de champú es una empresa:", ["de servicios.", "comercial.", "productora.", "pública."], "0.5")
    h += OM(4, "De cada 100 empresas formales del Perú, la gran mayoría son:", ["grandes.", "estatales.", "multinacionales.", "micro y pequeñas (MYPE)."], "0.5")
    h += OM(5, "El comprobante que permite reclamar ante el Indecopi es:", ["el recuerdo de la compra.", "la boleta o factura.", "la palabra del vendedor.", "el fiado."], "0.5")
    h += OM(6, "Una caja municipal como la Caja Piura apoya a la MYPE con:", ["trabajadores gratuitos.", "la cancelación de impuestos.", "créditos y servicios financieros.", "ventas garantizadas."], "0.5")
    h += OM(7, "Si las ventas de un negocio son menores que sus gastos, el resultado se llama:", ["beneficio.", "renta.", "interés.", "pérdida."], "0.5")
    h += OM(8, "La función de organizar consiste en:", ["combinar trabajo, capital e insumos en el proceso.", "esperar la temporada alta.", "firmar la boleta.", "pagar la licencia."], "0.5")
    h += VF(9, "La empresa formal declara sus ingresos y paga sus impuestos.")
    h += VF(10, "El RUC y la licencia de funcionamiento son lo mismo.")
    h += VF(11, "El capital de trabajo financia insumos y gastos diarios.")
    h += VF(12, "Las MYPE no aportan al empleo del Perú.")
    h += AP(13, "Completa: La empresa cuyas ventas anuales superan las 4300 UIT se llama " + LINEA() + ".", "1")
    h += AP(14, "Completa: La empresa propiedad del Estado se llama empresa " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Microempresa ( )</td><td>A. Hasta 150 UIT y 10 trabajadores.</td></tr>'
           '<tr><td>2. Pequeña empresa ( )</td><td>B. De 150 a 1700 UIT.</td></tr>'
           '<tr><td>3. Mediana empresa ( )</td><td>C. De 1700 a 4300 UIT.</td></tr>'
           '<tr><td>4. Gran empresa ( )</td><td>D. Más de 4300 UIT.</td></tr>'
           '<tr><td>5. SUNAT ( )</td><td>E. Otorga el RUC.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Canal de venta</th><th>Ventas del mes (S/)</th><th>¿Emiten comprobante?</th></tr>\n'
              '        <tr><td>Puesto informal</td><td>4,000</td><td>No</td></tr>'
              '<tr><td>Bodega formal</td><td>6,000</td><td>Sí</td></tr>'
              '<tr><td>Taller formal con pedidos</td><td>9,500</td><td>Sí</td></tr>'
              '<tr><td>Venta online formal</td><td>3,500</td><td>Sí</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa los canales de venta de un distrito de Piura y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué canal tiene mayores ventas y qué condición formal cumple? (1) (b) ¿Qué canal no emite comprobante y qué consecuencia tiene para sus clientes? (0.5) (c) ¿Qué señal indica que la formalización acompaña a mayores ventas? (0.5)</p>\n')
    h += AP(17, "Suponiendo una UIT de S/5,000 (dato de estudio): (a) ¿Cuántas UIT vende al año una pollería con S/520,000? (1) (b) ¿Y una distribuidora con S/8,000,000? (1) (c) Clasifica ambas por tamaño y menciona una diferencia de gestión entre ellas. (1)", "3")
    h += AP(18, "La familia Vega produce chicha en su casa y vende en el mercado; su vecino abrió una empresa de bebidas con RUC, licencia y personal. (a) ¿Qué factores productivos comparten? (1) (b) ¿Qué obligaciones solo tiene el vecino? (1) (c) ¿Qué ventaja obtiene el vecino al estar formalizado? (1)", "3")
    h += AP(19, "¿Por qué decir que «las empresas grandes son las que mantienen el empleo del país» ignora el papel de las MYPE?", "1")
    h += AP(20, "¿Qué función del empresario se practica al elaborar el presupuesto mensual del negocio y por qué?", "1")
    return h


SOL_C = [
    ("A", "Abrir un negocio implica aceptar la posibilidad de pérdida; nada está garantizado."),
    ("B", "La norma clasifica principalmente por ventas anuales en UIT."),
    ("C", "La fábrica transforma materia prima: empresa productora."),
    ("D", "Más de 90 de cada 100 empresas formales son MYPE."),
    ("B", "La boleta o factura respalda la compra ante el Indecopi."),
    ("C", "Las cajas municipales dan crédito y servicios financieros a la MYPE."),
    ("D", "Cuando las ventas no cubren los gastos hay pérdida."),
    ("A", "Organizar es combinar los factores en el proceso productivo."),
    ("V", "La empresa formal declara ingresos y paga impuestos."),
    ("F", "Son distintos. Corrección: el RUC identifica a la empresa ante la SUNAT; la licencia municipal autoriza a operar."),
    ("V", "El capital de trabajo financia insumos y gastos del día a día."),
    ("F", "Aportan mucho. Corrección: las MYPE son la mayoría de las empresas formales y una fuente principal de empleo."),
    ("gran empresa", "Ventas superiores a 4300 UIT."),
    ("pública", "Empresa propiedad del Estado."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Micro (A), pequeña (B), mediana (C), grande (D), SUNAT (E). Cada letra se usa una sola vez."),
    ("(a) el taller formal con pedidos: S/9,500, emite comprobantes; (b) el puesto informal, y sus clientes no tienen documento para reclamar; (c) los canales formales muestran ventas mayores o estables junto con comprobantes",
     "(a) El canal mayor emite comprobante. (b) El informal no emite; sin boleta no hay respaldo. (c) Cualquier lectura equivalente."),
    ("Respuesta esperada",
     "(a) 520,000 ÷ 5,000 = 104 UIT. (b) 8,000,000 ÷ 5,000 = 1,600 UIT. (c) La pollería (104 UIT, 1 a 10 trabajadores) es microempresa; la distribuidora (1,600 UIT) es pequeña empresa (más de 150 y hasta 1700 UIT). Diferencia de gestión: la distribuidora requiere gerencias, inventarios mayores y personal especializado; se admite cualquier diferencia razonable."),
    ("Respuesta esperada",
     "(a) Ambas combinan tierra o local, trabajo (la familia o el personal), capital (implementos) y organización. (b) El vecino: RUC, licencia municipal, comprobantes y declaración de impuestos. (c) Acceso a crédito formal, venta a instituciones y respaldo documentado; además su empresa puede crecer sin limitaciones."),
    ("Respuesta esperada",
     "Las MYPE son la mayoría de las empresas formales del país y una fuente principal de empleo de los barrios; las grandes aportan empleo y ventas, pero la base del empleo cotidiano está en las micro y pequeñas empresas."),
    ("Respuesta esperada",
     "Es la función de planificar: el presupuesto decide con anticipación qué comprar, cuánto gastar y qué esperar de ventas; sin él, el negocio reacciona tarde ante los imprevistos."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 03 (2.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: empresa y empresario.</strong> La definición de empresa, las funciones del empresario, las tres clasificaciones (actividad, propiedad, tamaño) y la formalización; todo termina en la realidad piurana con la Caja Piura y las MYPE. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual de empresa y empresario">
        <defs>
          <marker id="m23c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="270" y="14" width="240" height="42" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#3c6e3c">EMPRESA Y EMPRESARIO</text>
        <line x1="330" y1="56" x2="220" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m23c)"/>
        <line x1="390" y1="56" x2="390" y2="92" stroke="#7a1e1e" stroke-width="1.8" marker-end="url(#m23c)"/>
        <line x1="450" y1="56" x2="560" y2="92" stroke="#5b3d86" stroke-width="1.8" marker-end="url(#m23c)"/>
        <rect x="40" y="94" width="220" height="120" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="150" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">¿QUÉ ES?</text>
        <text x="150" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">organización que combina factores</text>
        <text x="150" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">para producir bienes o servicios</text>
        <text x="150" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">entradas → proceso → salidas</text>
        <text x="150" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">con fin: beneficio o servicio</text>
        <rect x="280" y="94" width="220" height="120" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="390" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">FUNCIONES DEL EMPRESARIO</text>
        <text x="390" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">planificar · organizar · dirigir</text>
        <text x="390" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">innovar · asumir riesgo</text>
        <text x="390" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">recompensa: beneficio</text>
        <text x="390" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">posible resultado: pérdida</text>
        <rect x="520" y="94" width="220" height="120" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="630" y="114" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#5b3d86">CLASIFICACIONES</text>
        <text x="630" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">actividad: productora, comercial,</text>
        <text x="630" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">servicios · propiedad: privada/pública</text>
        <text x="630" y="174" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">tamaño (DL 1086): micro, pequeña,</text>
        <text x="630" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">mediana, grande (por ventas en UIT)</text>
        <line x1="150" y1="214" x2="330" y2="252" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m23c)"/>
        <line x1="630" y1="214" x2="450" y2="252" stroke="#5b3d86" stroke-width="1.6" marker-end="url(#m23c)"/>
        <rect x="230" y="254" width="320" height="56" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="274" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">FORMALIZACIÓN</text>
        <text x="390" y="292" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">RUC (SUNAT) · licencia municipal · boleta o factura · declaración de impuestos</text>
        <line x1="390" y1="310" x2="390" y2="338" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m23c)"/>
        <rect x="220" y="340" width="340" height="44" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="390" y="358" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#3c6e3c">PIURA: MYPE y Caja Piura</text>
        <text x="390" y="374" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">bodegas · pollerías · filigrana de Catacaos · cerámica de Chulucanas</text>
        <text x="390" y="394" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">Indecopi protege al consumidor; PRODUCE promueve la MYPE</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El resultado mensual del negocio, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) ejes: soles (vertical) y meses (horizontal); (2) barras de ventas y línea de gastos; (3) marcar la diferencia como beneficio o pérdida; (4) leer: cuando la línea de gastos queda sobre la barra, hay pérdida. Datos de estudio.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Resultado mensual para la pizarra">
        <defs>
          <marker id="m23d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="270" x2="640" y2="270" stroke="#20242c" stroke-width="1.6" marker-end="url(#m23d)"/>
        <line x1="70" y1="270" x2="70" y2="40" stroke="#20242c" stroke-width="1.6" marker-end="url(#m23d)"/>
        <text x="62" y="46" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 1: ejes</text>
        <text x="350" y="304" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" fill="#20242c">Ventas (barras) y gastos (línea) de una pollería en cuatro meses (datos de estudio)</text>
        <rect x="110" y="196" width="46" height="74" fill="#3c6e3c"/>
        <rect x="220" y="182" width="46" height="88" fill="#3c6e3c"/>
        <rect x="330" y="210" width="46" height="60" fill="#3c6e3c"/>
        <rect x="440" y="168" width="46" height="102" fill="#3c6e3c"/>
        <polyline points="133,210 243,196 353,224 463,182" fill="none" stroke="#7a1e1e" stroke-width="2.2" stroke-dasharray="6,3"/>
        <text x="133" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">mes 1</text>
        <text x="243" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">mes 2</text>
        <text x="353" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">mes 3</text>
        <text x="463" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">mes 4</text>
        <text x="560" y="196" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">línea de gastos</text>
        <text x="560" y="242" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#3c6e3c">barras de ventas</text>
        <text x="380" y="120" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#4a5361">paso 2 y 3: barrar ventas, trazar gastos, marcar la diferencia (beneficio o pérdida)</text>
        <text x="90" y="322" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#3c6e3c">paso 4: leer — en el mes 3 la línea de gastos quedó sobre la barra: ese mes hubo pérdida</text>
      </svg>
    </figure>'''


def apuntes_body():
    b = ['  <section class="parte parte-primera" id="apuntes">\n']
    b.append('    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente lleva a la pizarra durante la clase del Tema 03: la secuencia sugerida con apuntes por checks, el mapa conceptual del tema, los gráficos esenciales para dibujar en la pizarra y las tablas cortas comparativas. No sustituye a la separata: el estudiante estudia con separata.html, practica con cuestionario.html y se evalúa con practica_A.html, practica_B.html o practica_C.html.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>1. Secuencia de la clase y apuntes por checks</h3>\n')
    b.append('    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al cerrar el bloque. Los tiempos son orientativos y se ajustan al ritmo de la sección.</p>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 1. Guion de la clase por bloques (apuntes por checks)</caption>\n')
    b.append('      <tr><th style="width:16%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:11%;">Marca al cerrar</th></tr>\n')
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Quién decide qué produce la pollería de la esquina?" Concluir: detrás de cada negocio hay decisiones.<br>'
         '☐ Conectar con el tema anterior: la producción combina factores; hoy se estudia quién los combina.<br>'
         '☐ Anunciar el tema: empresa, empresario, tipos de empresa y formalización.'),
        ("Bloque 1<br>(12 min)",
         '☐ Definir empresa con el esquema entradas → proceso → salidas (separata, Figura 1).<br>'
         '☐ Funciones del empresario: planificar, organizar, dirigir, innovar, asumir riesgo.<br>'
         '☐ Subrayar: la recompensa es el beneficio, y la pérdida es posible.'),
        ("Bloque 2<br>(13 min)",
         '☐ Clasificar por actividad: productora, comercial y de servicios con ejemplos del distrito.<br>'
         '☐ Clasificar por propiedad: privada y pública.<br>'
         '☐ Tamaño según el DL n.º 1086: micro (hasta 150 UIT), pequeña, mediana y grande.'),
        ("Bloque 3<br>(12 min)",
         '☐ Formalización en la pizarra: RUC (SUNAT), licencia municipal, boleta o factura.<br>'
         '☐ Ventajas: crédito de bancos y cajas, clientes institucionales, respaldo al consumidor (Indecopi).<br>'
         '☐ Calcular juntos: ventas en UIT con una UIT de S/5,000 (dato de estudio).'),
        ("Bloque 4<br>(9 min)",
         '☐ Dibujar el resultado mensual (Figura 2 de este documento) y leer beneficio y pérdida.<br>'
         '☐ Aplicar a Piura: Caja Piura, filigrana de Catacaos, cerámica de Chulucanas, pollerías y bodegas.<br>'
         '☐ Recordar: las MYPE son la mayoría de las empresas formales del Perú.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    for bloque, pts in guion:
        b.append(f'      <tr>\n        <td>{bloque}</td>\n        <td>{pts}</td>\n        <td>☐</td>\n      </tr>')
    b.append('\n    </table>\n')
    b.append('\n    <h3>2. Mapa conceptual del tema</h3>\n')
    b.append(figura1_apu())
    b.append('\n')
    b.append('    <p>Uso en pizarra: dibujar la caja central y pedir a la sección ejemplos de empresas del distrito antes de mostrar las tres clasificaciones; completar la rama de formalización paso a paso. Encerrar «beneficio o pérdida» en un recuadro doble: el riesgo es la idea que más cuesta aceptar.</p>\n')
    b.append('    <h3>3. Gráficos esenciales para la pizarra</h3>\n')
    b.append(figura2_apu())
    b.append('\n')
    b.append('    <p>Indicación de dibujo: pedir a la sección que calcule la diferencia ventas − gastos de cada mes antes de marcar el resultado; preguntar qué decisiones tomaría en el mes de pérdida. Cerrar conectando con el presupuesto familiar de 1.º: mismo cálculo, distinta escala.</p>\n')
    b.append('    <h3>4. Tablas cortas para copiar en la pizarra</h3>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 2. Funciones del empresario (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Función</th><th style="width:72%;">En qué consiste</th></tr>\n')
    b.append('<tr><td>Planificar</td><td>Decidir qué producir, cuánto y a qué precio</td></tr>\n')
    b.append('<tr><td>Organizar</td><td>Combinar trabajo, capital e insumos</td></tr>\n')
    b.append('<tr><td>Dirigir</td><td>Coordinar al equipo y corregir el rumbo</td></tr>\n')
    b.append('<tr><td>Innovar</td><td>Crear productos, métodos o mercados nuevos</td></tr>\n')
    b.append('<tr><td>Asumir riesgo</td><td>Aceptar que puede haber pérdida</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 3. Tamaños de empresa según el DL n.º 1086 (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Tamaño</th><th style="width:36%;">Trabajadores</th><th style="width:36%;">Ventas (UIT)</th></tr>\n')
    b.append('<tr><td>Microempresa</td><td>1 a 10</td><td>Hasta 150</td></tr>\n')
    b.append('<tr><td>Pequeña</td><td>Hasta 100</td><td>150 a 1700</td></tr>\n')
    b.append('<tr><td>Mediana</td><td>Hasta 500</td><td>1700 a 4300</td></tr>\n')
    b.append('<tr><td>Grande</td><td>Según escala</td><td>Más de 4300</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 4. Tipos por actividad (versión corta)</caption>\n')
    b.append('<tr><th style="width:24%;">Tipo</th><th style="width:40%;">Qué hace</th><th style="width:36%;">Ejemplo de Piura</th></tr>\n')
    b.append('<tr><td>Productora</td><td>Transforma materia prima</td><td>Planta de pulpa de mango</td></tr>\n')
    b.append('<tr><td>Comercial</td><td>Compra y vende</td><td>Bodega, distribuidora</td></tr>\n')
    b.append('<tr><td>Servicios</td><td>Atiende necesidades</td><td>Hotel, banco, agencia</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 5. Formalización paso a paso (versión corta)</caption>\n')
    b.append('<tr><th style="width:30%;">Paso</th><th style="width:36%;">Dónde</th><th style="width:34%;">Para qué</th></tr>\n')
    b.append('<tr><td>Obtener el RUC</td><td>SUNAT</td><td>Identificar la empresa ante el Estado</td></tr>\n')
    b.append('<tr><td>Licencia de funcionamiento</td><td>Municipalidad</td><td>Autorizar la operación del local</td></tr>\n')
    b.append('<tr><td>Comprobantes</td><td>SUNAT</td><td>Boleta o factura en cada venta</td></tr>\n')
    b.append('<tr><td>Declaración de ingresos</td><td>SUNAT</td><td>Pagar impuestos y acceder a crédito</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>5. Errores frecuentes y preguntas para la clase</h3>\n')
    b.append('    <p>Checks de puntos que el docente debe corregir o enfatizar durante la explicación:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Confundir el RUC con la licencia municipal. Corrección: el RUC lo da la SUNAT; la licencia, el municipio.</li>\n')
    b.append('      <li>☐ Creer que el beneficio está garantizado. Corrección: el empresario asume riesgo; puede haber pérdida.</li>\n')
    b.append('      <li>☐ Clasificar empresas solo por número de trabajadores. Corrección: la norma peruana usa principalmente las ventas en UIT.</li>\n')
    b.append('      <li>☐ Pensar que solo las grandes empresas importan. Corrección: las MYPE son la mayoría y sostienen el empleo de barrio.</li>\n')
    b.append('      <li>☐ Olvidar la boleta al comprar. Corrección: el comprobante protege al cliente y ordena al negocio.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <p>Preguntas para promover el razonamiento (usar una o dos por clase):</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ ¿Qué tipo de empresa es el negocio de tu familia y por qué?</li>\n')
    b.append('      <li>☐ ¿Qué le ganaría una pollería formal a una informal con el mismo menú?</li>\n')
    b.append('      <li>☐ ¿Por qué una caja municipal presta a negocios que un banco no atiende?</li>\n')
    b.append('      <li>☐ ¿Qué innovación harías en un negocio de tu distrito y qué riesgo implicaría?</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>\n')
    b.append('    <p>Al terminar la clase, el estudiante debe poder:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Definir la empresa y esquematizar entradas, proceso y salidas.</li>\n')
    b.append('      <li>☐ Nombrar las funciones del empresario y explicar el riesgo y el beneficio.</li>\n')
    b.append('      <li>☐ Clasificar empresas por actividad, propiedad y tamaño (DL n.º 1086).</li>\n')
    b.append('      <li>☐ Explicar los pasos de la formalización y sus ventajas para empresa y consumidor.</li>\n')
    b.append('      <li>☐ Reconocer el papel de las MYPE y de las cajas municipales en Piura y el Perú.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# Ensamblaje y verificación rápida
# ------------------------------------------------------------------
def main():
    errores = []
    dist_cue = dist_letras([x[5] for x in CUE_A])
    if dist_cue != {"A": 3, "B": 4, "C": 4, "D": 3}:
        errores.append(f"cuestionario: distribución de claves {dist_cue}")

    cuerpos = {}
    cue_body, dist = cuestionario_body()
    cuerpos["cuestionario.html"] = doc_html(NUM, NOMBRE, DOC_CUE, SUB_CUE, cue_body)
    cuerpos["separata.html"] = doc_html(NUM, NOMBRE, DOC_SEP, SUB_SEP, separata_body())

    for letra, items, sol in (("A", practica_A_items(), SOL_A),
                              ("B", practica_B_items(), SOL_B),
                              ("C", practica_C_items(), SOL_C)):
        cuerpo = practica_body(letra, items, pond_table(letra))
        zona = zona_docente_practica(letra, sol)
        cuerpos[f"practica_{letra}.html"] = doc_html(NUM, NOMBRE, DOC_PRA[letra], SUB_PRA[letra], cuerpo + "\n" + zona)
        keys = [s[0] for s in sol[:8]]
        d = dist_letras(keys)
        if d != {"A": 2, "B": 2, "C": 2, "D": 2}:
            errores.append(f"practica_{letra}: claves OM {d}")
        if len(sol) != 20:
            errores.append(f"practica_{letra}: solucionario {len(sol)} filas")

    cuerpos["apuntes_pizarra.html"] = doc_html(NUM, NOMBRE, DOC_APU, SUB_APU, apuntes_body(), dirigido=True)

    # comprobaciones internas
    import re
    cue = cuerpos["cuestionario.html"]
    if len(re.findall(r'<ul class="alternativas">', cue)) != 14:
        errores.append("cuestionario: listas OM != 14")
    msc = re.search(r'id="sol-cuest".*?</table>', cue, re.S)
    nfilas = len(re.findall(r"<tr><td>([^<]*)</td>", msc.group(0))) if msc else 0
    if nfilas != 39:
        errores.append(f"cuestionario: sol-cuest {nfilas} filas (esperadas 39)")
    apu = cuerpos["apuntes_pizarra.html"]
    if apu.count("☐") < 15:
        errores.append("apuntes: pocas casillas")
    if apu.count("<svg") < 2:
        errores.append("apuntes: SVG insuficientes")
    sep = cuerpos["separata.html"]
    h3s = re.findall(r"<h3>(\d+)\. ", sep)
    if h3s != [str(i) for i in range(1, 12)]:
        errores.append(f"separata: apartados {h3s}")
    if len(re.findall(r'<div class="ejercicio">', sep)) != 4:
        errores.append("separata: ejercicios != 4")
    if len(re.findall(r"<caption>Cuadro comparativo", sep)) < 4:
        errores.append("separata: cuadros comparativos < 4")
    for nombre, html in cuerpos.items():
        comprobar_prohibidos(html, nombre)

    if errores:
        for e in errores:
            print(" - " + e)
        raise SystemExit("COMPROBACIONES INTERNAS FALLIDAS")

    from ed_share import escribir
    resumen = escribir(CARPETA, cuerpos)
    for k, v in resumen.items():
        print(f"{k}: {v} bytes")
    print("Tema 03 de 2.º generado.")


if __name__ == "__main__":
    main()
