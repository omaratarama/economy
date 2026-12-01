#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 13 — prácticas calificadas A/B/C, apuntes de pizarra y ensamblaje."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from ed_share import (doc_html, escribir, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_PRA, SUB_PRA, DOC_SEP, DOC_CUE, DOC_APU,
                      SUB_SEP, SUB_CUE, SUB_APU)
from generar_tema13 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)
from generar_tema11b import ID_SECCION, zona_docente_practica, VF

TIPOS_POND = (
    [("Opción múltiple", "0.5")] * 8
    + [("Verdadero o falso con justificación", "0.5")] * 4
    + [("Completar", "1")] * 2
    + [("Relacionar columnas", "2"),
       ("Interpretación de tabla", "2"),
       ("Ejercicio aplicado (sectores y cadenas)", "3"),
       ("Análisis de caso", "3"),
       ("Razonamiento (economía local)", "1"),
       ("Razonamiento (explicación)", "1")]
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


def practica_body(letra, items_html, pond_html):
    n = ID_SECCION[letra]
    b = [f'<section class="parte" id="parte{n}">\n']
    b.append(f'    <h2 class="parte-titulo">PRÁCTICA CALIFICADA {letra}</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Valor: 20 puntos.</strong> La prueba contiene 20 preguntas con formatos combinados. Lee con atención y muestra el procedimiento donde se pida. Los casos y ejercicios usan situaciones hipotéticas de estudio.</p>\n')
    b.append('    </div>\n')
    b.append('    <table class="datos-practica">\n')
    b.append('      <tr><td class="etiqueta">Apellidos y nombres</td><td>______________________________________________</td></tr>\n')
    b.append('      <tr><td class="etiqueta">Grado y sección</td><td>1.º ________ — Fecha: ______________</td></tr>\n')
    b.append('      <tr><td class="etiqueta">Nota</td><td><strong>__________ / 20</strong></td></tr>\n')
    b.append('    </table>\n')
    b.append(items_html)
    b.append(pond_html)
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# PRÁCTICA A — Tema 13
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El sector primario está formado por:", ["las fábricas y la construcción.",
                                                        "las actividades que obtienen recursos de la naturaleza.",
                                                        "la banca y el comercio.",
                                                        "las oficinas del Estado."], "0.5")
    h += OM(2, "La planta que convierte el mango en nectarina pertenece al sector:", ["primario.", "secundario.", "terciario.", "informal."], "0.5")
    h += OM(3, "La vendedora del Mercado Modelo trabaja en el sector:", ["primario.", "secundario.", "exportador.", "terciario."], "0.5")
    h += OM(4, "El mercado interno es:", ["el intercambio dentro del país.", "la venta al extranjero.",
                                          "el mercado de divisas.", "el comercio exterior."], "0.5")
    h += OM(5, "Exportar es:", ["vender productos al exterior.", "comprar al exterior.",
                                "producir para la familia.", "guardar divisas."], "0.5")
    h += OM(6, "Un producto de exportación de Piura es:", ["el teléfono importado.", "el auto ensamblado.",
                                                           "el mango.", "el carbón importado."], "0.5")
    h += OM(7, "El PBI mide:", ["la población del país.", "el valor de lo producido en el país en un año.",
                                "el precio del dólar.", "los impuestos del municipio."], "0.5")
    h += OM(8, "Comprar en la bodega del barrio y pedir boleta:", ["debilita al comercio vecinal.",
                                                                   "es informalidad.",
                                                                   "exige fiar.",
                                                                   "fortalece la economía local y formaliza el comercio."], "0.5")
    h += VF(9, "El sector terciario presta servicios como el comercio, el transporte y la educación.")
    h += VF(10, "La informalidad facilita el acceso al crédito de los bancos.")
    h += VF(11, "El puerto de Paita conecta la producción piurana con los mercados externos.")
    h += VF(12, "El PBI mide la población del país.")
    h += AP(13, "Completa: El sector que obtiene recursos de la naturaleza se llama sector " + LINEA() + ".", "1")
    h += AP(14, "Completa: La venta de productos del país al exterior se llama " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Agricultor del Chira ( )</td><td>A. Sector primario.</td></tr>'
           '<tr><td>2. Cerámica de Chulucanas ( )</td><td>B. Sector secundario.</td></tr>'
           '<tr><td>3. Caja municipal ( )</td><td>C. Sector terciario.</td></tr>'
           '<tr><td>4. Exportador de pulpa de mango ( )</td><td>D. Vende al exterior.</td></tr>'
           '<tr><td>5. Municipalidad distrital ( )</td><td>E. Estado local.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Puesto</th><th>Producto</th><th>Sector</th><th>Venta del día (S/)</th></tr>\n'
              '        <tr><td>1</td><td>Mango de la chacra</td><td>Primario</td><td>120</td></tr>'
              '<tr><td>2</td><td>Nectarina embotellada</td><td>Secundario</td><td>180</td></tr>'
              '<tr><td>3</td><td>Bocaditos y jugos</td><td>Terciario</td><td>240</td></tr>'
              '<tr><td>4</td><td>Artesanía en chape</td><td>Secundario</td><td>60</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la feria económica escolar y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué sector tuvo la mayor venta y cuánto? (1) (b) ¿Cuánto vendió en conjunto el sector secundario? (0.5) (c) ¿Qué porcentaje del total (S/600) corresponde al primario? (0.5)</p>\n')
    h += AP(17, "Doña Rosa vende 50 kg de mango a S/2 el kilo; la procesadora convierte ese mango en nectarina y la vende por S/220. (a) ¿Cuánto recibió doña Rosa? (1) (b) ¿Cuál es el valor añadido por la procesadora? (1.5) (c) ¿A qué sector pertenece cada una? (0.5)", "3")
    h += AP(18, "Un distrito decide entre atraer una planta procesadora de frutas o solo más puestos de venta callejera. Identifica el problema económico, compara los efectos sobre el empleo y los ingresos y concluye con una recomendación razonada.", "3")
    h += AP(19, "¿Por qué comprar local y pedir boleta fortalece a la vez la economía de la localidad y la del país?", "1")
    h += AP(20, "Explica cómo se conectan la chacra, la planta y el puerto en la cadena del mango.", "1")
    return h


SOL_A = [
    ("B", "El primario obtiene recursos de la naturaleza; las fábricas, la banca y las oficinas pertenecen a otros sectores."),
    ("C", "La transformación de la fruta es sector secundario; el mango en la chacra es primario."),
    ("D", "El comercio es un servicio: sector terciario."),
    ("A", "Mercado interno: intercambio dentro del país; el comercio exterior une al país con el mundo."),
    ("A", "Exportación es la venta de productos del país al exterior."),
    ("C", "El mango piurano es producto de exportación; los otros ítems son importados."),
    ("B", "El PBI mide el valor de la producción del país en un año; lo mide el INEI."),
    ("D", "Comprar local sostiene el empleo vecinal; la boleta formaliza el comercio y alimenta el presupuesto público."),
    ("V", "Comercio, transporte, banca, educación y salud son servicios: sector terciario."),
    ("F", "Es al revés. Corrección: la informalidad no accede a crédito ni protección; la formalidad sí."),
    ("V", "Paita es el punto de salida de la producción piurana al exterior."),
    ("F", "El PBI no mide población. Corrección: mide el valor de lo producido en el país en un año."),
    ("primario", "Obtiene recursos de la naturaleza: campo y mar."),
    ("exportación", "Venta de productos del país al exterior."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Agricultor (A), cerámica (B), caja municipal (C), exportador (D), municipalidad (E). Cada letra se usa una sola vez."),
    ("(a) terciario, con S/240; (b) S/240 (180 + 60); (c) 120 ÷ 600 × 100 = 20%",
     "(a) La venta más alta es la de bocaditos y jugos. (b) Ambos puestos transforman materia prima. (c) El primario aporta la quinta parte del total."),
    ("Respuesta esperada",
     "(a) 50 × 2 = S/100. (b) 220 − 100 = S/120 de valor añadido. (c) Doña Rosa: primario; la procesadora: secundario."),
    ("Respuesta esperada",
     "Problema: elegir entre añadir transformación o solo comercio. La planta crea empleos del secundario, valor añadido y posible exportación; los puestos dan empleo terciario inmediato pero menos valor añadido. Recomendación razonada: atraer la planta y complementar con la venta local sostiene más empleo e ingresos."),
    ("Respuesta esperada",
     "Comprar local mantiene el dinero circulando en el barrio y sostiene el empleo vecinal; la boleta formaliza la venta y alimenta el presupuesto público, que regresa a todas las regiones como servicios."),
    ("Respuesta esperada",
     "La chacra (primario) entrega el mango; la planta (secundario) lo convierte en pulpa y nectarina con valor añadido; el puerto (con el comercio exterior) lo embarca a los mercados externos. Se admite cualquier explicación equivalente."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 13
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El sector que transforma materias primas en productos es el:", ["primario.", "secundario.", "terciario.", "financiero."], "0.5")
    h += OM(2, "El pescador de Paita y el agricultor del Chira trabajan en el sector:", ["terciario.", "secundario.", "primario.", "exportador."], "0.5")
    h += OM(3, "El mercado interno:", ["une a los compradores y vendedores del país.",
                                       "solo existe en la capital.",
                                       "es el mercado del dólar.",
                                       "reemplaza a las exportaciones."], "0.5")
    h += OM(4, "Las divisas son:", ["los impuestos del municipio.",
                                    "las boletas de venta.",
                                    "los productos importados.",
                                    "moneda extranjera que ingresa por las exportaciones."], "0.5")
    h += OM(5, "La cadena productiva del mango:", ["termina en la chacra.",
                                                   "une al productor, la procesadora, el exportador y el consumidor.",
                                                   "solo incluye al Estado.",
                                                   "empieza en el puerto."], "0.5")
    h += OM(6, "Un negocio formal:", ["no emite comprobantes.",
                                      "opera sin registro.",
                                      "paga menos sin garantías.",
                                      "está registrado y emite boletas."], "0.5")
    h += OM(7, "El fosfato de Sechura se usa como:", ["materia prima para fertilizantes.",
                                                      "combustible del transporte.",
                                                      "material de construcción.",
                                                      "alimento del ganado."], "0.5")
    h += OM(8, "La feria de Catacaos muestra:", ["solo la informalidad.",
                                                 "el cierre del mercado local.",
                                                 "la economía local: artesanos y compradores juntos.",
                                                 "solo productos importados."], "0.5")
    h += VF(9, "El comercio es una actividad del sector secundario.")
    h += VF(10, "Comprar local mantiene el dinero circulando en la comunidad.")
    h += VF(11, "El INEI mide y publica las estadísticas económicas del país.")
    h += VF(12, "Importar es vender productos del país al exterior.")
    h += AP(13, "Completa: El indicador que mide el valor de lo producido en el país en un año es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: La compra de productos del exterior se llama " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Ganadería ( )</td><td>A. Sector primario.</td></tr>'
           '<tr><td>2. Fábrica de sombreros ( )</td><td>B. Sector secundario.</td></tr>'
           '<tr><td>3. Bodega del barrio ( )</td><td>C. Sector terciario.</td></tr>'
           '<tr><td>4. Exportador ( )</td><td>D. Vende al exterior.</td></tr>'
           '<tr><td>5. Divisa ( )</td><td>E. Moneda extranjera.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Sector</th><th>Empleados del distrito (estructura ilustrativa)</th><th>Ejemplo local</th></tr>\n'
              '        <tr><td>Primario</td><td>350</td><td>Chacras del valle</td></tr>'
              '<tr><td>Secundario</td><td>150</td><td>Talleres y plantas pequeñas</td></tr>'
              '<tr><td>Terciario</td><td>500</td><td>Comercio y transporte</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la estructura de empleo de un distrito piurano y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) ¿Cuántas personas trabajan en el distrito? (1) (b) ¿Qué porcentaje trabaja en el terciario? (0.5) (c) ¿Qué pasaría con el empleo si abriera una planta procesadora? (0.5)</p>\n')
    h += AP(17, "La feria del colegio: el puesto de fruta vendió S/120, el de preparaciones S/180 y el de artesanía S/60. (a) Calcula el total vendido. (1) (b) ¿Qué porcentaje corresponde a la artesanía (sector secundario)? (1.5) (c) ¿Qué sector falta en esta feria y qué puesto lo representaría? (0.5)", "3")
    h += AP(18, "Un grupo de estudiantes quiere vender nectarina casera en el distrito y sueña con exportarla. Describe los pasos de la cadena productiva que deberían completar y qué sector ocupa cada uno.", "3")
    h += AP(19, "¿Por qué la feria de Catacaos es un ejemplo de economía local con valor cultural?", "1")
    h += AP(20, "Explica la diferencia entre mercado interno y exportación con un ejemplo de cada uno.", "1")
    return h


SOL_B = [
    ("B", "El secundario transforma materias primas: industria, construcción y artesanía."),
    ("C", "Pescador y agricultor obtienen recursos del mar y del campo: sector primario."),
    ("A", "El mercado interno es el intercambio dentro del país; vive en bodegas, mercados y ferias."),
    ("D", "Divisas: moneda extranjera que entra al país por las exportaciones."),
    ("B", "La cadena productiva une todos los eslabones, de la chacra al consumidor final."),
    ("D", "Formalidad: registro y comprobantes; eso abre crédito y contratos."),
    ("A", "El fosfato es materia prima para fertilizantes agrícolas."),
    ("C", "La feria muestra productores y artesanos vendiendo directo: economía local en acción."),
    ("F", "El comercio es servicio. Corrección: el comercio es actividad del sector terciario."),
    ("V", "Cada compra local sostiene el empleo y los ingresos del barrio."),
    ("V", "El INEI es la oficina de estadísticas del Perú."),
    ("F", "Es al revés. Corrección: importar es comprar del exterior; exportar es vender al exterior."),
    ("PBI", "Valor de la producción del país en un año."),
    ("importación", "Compra de productos del exterior."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Ganadería (A), fábrica (B), bodega (C), exportador (D), divisa (E). Cada letra se usa una sola vez."),
    ("(a) 1,000 personas; (b) 500 ÷ 1,000 × 100 = 50%; (c) crecería el empleo del secundario y, con él, el comercio y el transporte",
     "(a) 350 + 150 + 500 = 1,000. (b) El terciario concentra la mitad del empleo. (c) Cualquier respuesta que conecte la planta con empleo secundario y efectos en los otros sectores."),
    ("Respuesta esperada",
     "(a) 120 + 180 + 60 = S/360. (b) 60 ÷ 360 × 100 = 16.7% aproximadamente (uno de cada seis soles). (c) Falta el primario: un puesto de venta directa de fruta fresca de la chacra."),
    ("Respuesta esperada",
     "Producción de la fruta (primario), preparación y envasado seguro (secundario), venta en el distrito y gestión para vender afuera con el puerto (terciario/comercio exterior), con registro y comprobantes en cada paso. Se admite cualquier cadena equivalente."),
    ("Respuesta esperada",
     "Porque reúne a artesanos que transforman la tradición (filigrana, chape) en producto vendido directo al comprador: sostiene el empleo local, el precio justo y la identidad cultural."),
    ("Respuesta esperada",
     "Mercado interno: el mango vendido en el Mercado Modelo a las familias de Piura; exportación: la pulpa de mango que sale por Paita a compradores de otros países."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 13
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "Las actividades económicas de una región se agrupan en:", ["dos sectores.", "tres sectores.", "cinco sectores.", "un solo sector."], "0.5")
    h += OM(2, "Obtener recursos de la naturaleza corresponde al sector:", ["primario.", "secundario.", "terciario.", "informal."], "0.5")
    h += OM(3, "La banca, el transporte y la educación son actividades del sector:", ["primario.", "terciario.", "secundario.", "exportador."], "0.5")
    h += OM(4, "El PBI de un país:", ["es la foto del valor de lo producido en un año.",
                                      "cuenta solo la venta del extranjero.",
                                      "mide el precio del dólar.",
                                      "solo mide la agricultura."], "0.5")
    h += OM(5, "La informalidad:", ["da acceso al crédito bancario.",
                                    "emite boletas en cada venta.",
                                    "opera sin registro ni comprobantes.",
                                    "paga más impuestos que la formalidad."], "0.5")
    h += OM(6, "El mango del Bajo Piura que sale por Paita a Europa es:", ["una importación.",
                                                                          "un consumo interno.",
                                                                          "una exportación.",
                                                                          "una transferencia."], "0.5")
    h += OM(7, "El turismo de Máncora pertenece al sector:", ["primario.", "secundario.", "informal.", "terciario."], "0.5")
    h += OM(8, "Pedir la boleta en cada compra:", ["es opcional y perjudicial.",
                                                   "alimenta la informalidad.",
                                                   "reduce el presupuesto público.",
                                                   "formaliza la venta y financia servicios públicos."], "0.5")
    h += VF(9, "La artesanía de Catacaos transforma materiales: es actividad del sector secundario.")
    h += VF(10, "El mercado interno y la exportación son la misma cosa.")
    h += VF(11, "Cuando la producción local crece, el empleo y los ingresos de las familias suelen crecer también.")
    h += VF(12, "El fosfato de Sechura se usa para fabricar muebles.")
    h += AP(13, "Completa: La suma del valor de los bienes y servicios producidos en el país en un año se llama " + LINEA() + ".", "1")
    h += AP(14, "Completa: Comprar en el mercado y las ferias de la comunidad es consumo " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Pesca ( )</td><td>A. Sector primario.</td></tr>'
           '<tr><td>2. Construcción ( )</td><td>B. Sector secundario.</td></tr>'
           '<tr><td>3. Comercio ( )</td><td>C. Sector terciario.</td></tr>'
           '<tr><td>4. Exportación ( )</td><td>D. Venta al exterior.</td></tr>'
           '<tr><td>5. PBI ( )</td><td>E. Valor de lo producido en un año.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Sector</th><th>Venta anual del mercado (S/, estructura ilustrativa)</th></tr>\n'
              '        <tr><td>Primario (frutas y hortalizas)</td><td>120,000</td></tr>'
              '<tr><td>Secundario (preparaciones locales)</td><td>80,000</td></tr>'
              '<tr><td>Terciario (servicios y comercio)</td><td>200,000</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la venta anual estimada de un mercado de distrito y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Calcula la venta total del mercado. (1) (b) ¿Qué porcentaje corresponde al primario? (0.5) (c) ¿Qué sector domina y por qué es común en los mercados? (0.5)</p>\n')
    h += AP(17, "En el barrio se comparan dos cuadernos: uno de S/3 en la bodega del barrio (con boleta) y otro de S/2.50 en un establecimiento lejano sin boleta. (a) Calcula la diferencia de precio. (1) (b) ¿Qué ventajas tiene comprar con boleta y local? (1.5) (c) ¿Cuál decisión es más responsable y por qué? (0.5)", "3")
    h += AP(18, "El distrito recibió un presupuesto para elegir entre mejorar la carretera hacia el valle o solo pintar la plaza. Identifica el problema económico y razona cuál opción conecta mejor la producción local con el mercado interno y la exportación.", "3")
    h += AP(19, "¿Por qué se dice que la economía de mi barrio es una pieza de la economía del Perú?", "1")
    h += AP(20, "Concluye con tus palabras: 'sin localidades productivas no hay PBI'.", "1")
    return h


SOL_C = [
    ("B", "Los tres sectores: primario, secundario y terciario."),
    ("A", "El primario obtiene recursos de la naturaleza: campo y mar."),
    ("B", "Banca, transporte y educación son servicios: sector terciario."),
    ("A", "El PBI mide el valor de lo producido en el país en un año."),
    ("C", "La informalidad opera sin registro ni comprobantes; por eso no accede a crédito ni protección."),
    ("C", "Vender al exterior es exportar; el mango piurano viaja por Paita."),
    ("D", "El turismo presta servicios: alojamiento, gastronomía, transporte."),
    ("D", "La boleta formaliza la venta y alimenta el presupuesto público que regresa como servicios."),
    ("V", "La artesanía transforma plata, cuero o barro: sector secundario."),
    ("F", "Son distintos. Corrección: el mercado interno es la venta dentro del país; la exportación, al exterior."),
    ("V", "Más producción y ventas generan empleo e ingresos en la localidad."),
    ("F", "El fosfato es materia prima. Corrección: se usa para fertilizantes de la agricultura."),
    ("PBI", "Producto Bruto Interno: valor de la producción del año."),
    ("local", "Consumo que sostiene la economía de la comunidad."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Pesca (A), construcción (B), comercio (C), exportación (D), PBI (E). Cada letra se usa una sola vez."),
    ("(a) 120,000 + 80,000 + 200,000 = S/400,000; (b) 120,000 ÷ 400,000 × 100 = 30%; (c) el terciario: el comercio y los servicios concentran la venta diaria de los mercados",
     "(a) Se suman los tres sectores. (b) El primario aporta cerca de un tercio. (c) Cualquier justificación equivalente sobre el peso del comercio y los servicios."),
    ("Respuesta esperada",
     "(a) 3 − 2.50 = S/0.50 de diferencia. (b) La boleta respalda reclamos y alimenta el presupuesto público; comprar local sostiene el empleo del barrio. (c) La decisión responsable pondera precio, boleta y efecto local; se admite cualquier análisis equivalente."),
    ("Respuesta esperada",
     "Problema: asignar un presupuesto escaso. La carretera baja el costo de llevar la producción al mercado interno y al puerto: conecta el valle con el país y el mundo; la pintura mejora la imagen pero no reduce costos ni abre mercados. Recomendación razonada: la carretera."),
    ("Respuesta esperada",
     "El PBI del país es la suma del valor producido en todas las localidades; cada feria, chacra y taller del barrio aporta una parte de ese valor."),
    ("Respuesta esperada",
     "El PBI no se produce en un lugar abstracto: se produce en chacras, plantas y comercios de cada localidad; por eso, apoyar la producción local con consumo y formalidad es apoyar la economía del país. Se admite cualquier conclusión equivalente."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 13
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: de mi barrio al Perú (para la pizarra).</strong> Cada nivel de la cadena aporta ejemplos piuranos concretos; el mapa se dibuja con la sección nombrando comercios y productos de su propia localidad. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="420" viewBox="0 0 780 420" role="img" aria-label="Mapa conceptual de mi barrio al Perú">
        <defs>
          <marker id="m13c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="20" y="20" width="170" height="70" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="105" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">MI BARRIO</text>
        <text x="105" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">bodega · mercado · taller</text>
        <line x1="190" y1="55" x2="238" y2="55" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m13c)"/>
        <rect x="240" y="20" width="170" height="70" rx="9" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="325" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">MI CIUDAD</text>
        <text x="325" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">Mercado Modelo · bancos</text>
        <line x1="410" y1="55" x2="458" y2="55" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m13c)"/>
        <rect x="460" y="20" width="170" height="70" rx="9" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="545" y="46" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">MI REGIÓN</text>
        <text x="545" y="66" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">valle del Chira · Catacaos</text>
        <line x1="630" y1="55" x2="678" y2="55" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m13c)"/>
        <rect x="600" y="104" width="168" height="76" rx="9" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.8"/>
        <text x="684" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">EL PERÚ Y EL MUNDO</text>
        <text x="684" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">mercado interno</text>
        <text x="684" y="166" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">exportación por Paita</text>
        <line x1="545" y1="90" x2="600" y2="110" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m13c)"/>
        <rect x="20" y="110" width="540" height="86" rx="9" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="290" y="134" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#1f3a5f">LOS TRES SECTORES ATRAVIESAN LA CADENA</text>
        <text x="290" y="156" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">primario: chacra del Bajo Piura, limón del Chira, pesca de Paita</text>
        <text x="290" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">secundario: nectarina, filigrana y chape de Catacaos, cerámica de Chulucanas</text>
        <text x="290" y="188" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">terciario: bodega, transporte, caja municipal, turismo de Máncora</text>
        <line x1="290" y1="196" x2="290" y2="222" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m13c)"/>
        <rect x="150" y="224" width="480" height="60" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="390" y="248" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#3c6e3c">PBI = el valor de lo que el país produce en un año</text>
        <text x="390" y="268" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">mi barrio aporta una parte: cada feria, chacra y taller suma</text>
        <line x1="390" y1="284" x2="390" y2="312" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m13c)"/>
        <rect x="150" y="314" width="480" height="60" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="390" y="338" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">COMPRAR LOCAL + BOLETA + FORMALIDAD</text>
        <text x="390" y="358" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">mantienen la cadena activa: empleo, ingresos y servicios públicos</text>
        <text x="390" y="398" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">Preguntar a la sección: ¿qué puesto del barrio falta en este mapa y a qué sector pertenece?</text>
      </svg>
    </figure>'''

def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. Los tres sectores como pisos de un edificio, dibujado paso a paso.</strong> Cómo dibujarlo: (1) base: el sector primario (campo y mar); (2) piso medio: el secundario (transformación); (3) techo: el terciario (servicios); (4) flecha lateral: el producto sube del campo a la mesa ganando valor. Interpretación: sin base no hay edificio; sin servicios, el producto no llega. Esquema de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Sectores como pisos de un edificio">
        <defs>
          <marker id="m13d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="150" y="40" width="400" height="70" rx="8" fill="#5b3d86"/>
        <text x="350" y="70" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#ffffff">TECHO — terciario: comercio y servicios</text>
        <text x="350" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">Mercado Modelo · transporte · caja municipal · turismo</text>
        <rect x="150" y="120" width="400" height="70" rx="8" fill="#7a1e1e"/>
        <text x="350" y="150" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#ffffff">PISO MEDIO — secundario: transformación</text>
        <text x="350" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">nectarina · filigrana y chape · cerámica · construcción</text>
        <rect x="150" y="200" width="400" height="70" rx="8" fill="#3c6e3c"/>
        <text x="350" y="230" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#ffffff">BASE — primario: campo y mar</text>
        <text x="350" y="252" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#ffffff">mango del Bajo Piura · limón del Chira · pesca de Paita</text>
        <line x1="600" y1="265" x2="600" y2="55" stroke="#20242c" stroke-width="1.8" marker-end="url(#m13d)"/>
        <text x="612" y="165" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" fill="#4a5361">paso 4: el producto</text>
        <text x="612" y="181" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" fill="#4a5361">sube ganando valor</text>
        <text x="350" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#4a5361">pasos 1 a 3: base, piso medio y techo — la cadena del mango los recorre</text>
        <text x="350" y="322" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#3c6e3c">sin base no hay edificio; sin techo, el producto no llega a la mesa</text>
      </svg>
    </figure>'''

def apuntes_body():
    b = ['  <section class="parte parte-primera" id="apuntes">\n']
    b.append('    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente lleva a la pizarra durante la clase del Tema 13: la secuencia sugerida con apuntes por checks, el mapa conceptual del tema, los gráficos esenciales para dibujar en la pizarra y las tablas cortas comparativas. No sustituye a la separata: el estudiante estudia con separata.html, practica con cuestionario.html y se evalúa con practica_A.html, practica_B.html o practica_C.html.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>1. Secuencia de la clase y apuntes por checks</h3>\n')
    b.append('    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al cerrar el bloque. Los tiempos son orientativos y se ajustan al ritmo de la sección.</p>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 1. Guion de la clase por bloques (apuntes por checks)</caption>\n')
    b.append('      <tr><th style="width:16%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:11%;">Marca al cerrar</th></tr>\n')
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Cuántas actividades económicas puedes nombrar en tres cuadras?" Anotar en la pizarra y contarlas.<br>'
         '☐ Conectar con el año: los agentes y el proceso económico del primer bimestre viven en esa lista.<br>'
         '☐ Anunciar el tema: de mi barrio al Perú, por los tres sectores.'),
        ("Bloque 1<br>(12 min)",
         '☐ Definir los tres sectores en la pizarra con el dibujo del edificio (Figura 2 de este documento).<br>'
         '☐ Clasificar con la sección la lista de la apertura por sector.<br>'
         '☐ Ejemplos regionales: chacra del Bajo Piura, planta de nectarina, Mercado Modelo.'),
        ("Bloque 2<br>(13 min)",
         '☐ Seguir la cadena del mango en la pizarra: chacra → planta → puerto de Paita → consumidor extranjero.<br>'
         '☐ Marcar el valor añadido en cada eslabón y el regreso de las divisas.<br>'
         '☐ Diferenciar mercado interno (Mercado Modelo) y exportación (pulpa por Paita).'),
        ("Bloque 3<br>(12 min)",
         '☐ El PBI en una línea: la foto del valor producido por el país en un año; lo mide el INEI.<br>'
         '☐ Formalidad frente a informalidad (Tabla 4): registro, boleta, crédito.<br>'
         '☐ Leer juntos la estructura de sectores de la región (separata, Figura 2).'),
        ("Bloque 4<br>(9 min)",
         '☐ Comprar local y boleta: cómo la decisión del consumidor sostiene la cadena.<br>'
         '☐ Aplicar a Piura: feria de Catacaos, fosfatos de Sechura, turismo de Máncora, Caja Piura.<br>'
         '☐ Cálculo rápido: porcentaje del sector primario en la feria escolar (3 de 12 = 25%).'),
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
    b.append('    <p>Uso en pizarra: construir el mapa con la sección, nivel por nivel, nombrando comercios reales del barrio; el mapa queda incompleto hasta que algún estudiante nombre el puesto que falta y su sector. Encerrar "comprar local + boleta" en un recuadro doble: es la acción que depende del estudiante.</p>\n')
    b.append('    <h3>3. Gráficos esenciales para la pizarra</h3>\n')
    b.append(figura2_apu())
    b.append('\n')
    b.append('    <p>Indicación de dibujo: dibujar la base primero y preguntar qué pasaría sin ella (no hay materia prima); luego el techo y preguntar qué pasaría sin él (el producto no llega). Cerrar con la flecha lateral: cada piso añade valor, como el mango que se convierte en nectarina y viaja embalado.</p>\n')
    b.append('    <h3>4. Tablas cortas para copiar en la pizarra</h3>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 2. Los tres sectores (versión corta)</caption>\n')
    b.append('<tr><th style="width:22%;">Sector</th><th style="width:38%;">Actividad</th><th style="width:40%;">Ejemplo piurano</th></tr>\n')
    b.append('<tr><td>Primario</td><td>Obtener recursos de la naturaleza</td><td>Mango, limón, pesca de Paita</td></tr>\n')
    b.append('<tr><td>Secundario</td><td>Transformar materias primas</td><td>Nectarina, chape, cerámica</td></tr>\n')
    b.append('<tr><td>Terciario</td><td>Prestar servicios</td><td>Mercado Modelo, transporte, turismo</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 3. Mercado interno y exportación (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Aspecto</th><th style="width:36%;">Mercado interno</th><th style="width:36%;">Exportación</th></tr>\n')
    b.append('<tr><td>¿A quién?</td><td>A los peruanos</td><td>A otros países</td></tr>\n')
    b.append('<tr><td>Ejemplo</td><td>Mango en el Mercado Modelo</td><td>Pulpa de mango por Paita</td></tr>\n')
    b.append('<tr><td>Moneda</td><td>Soles</td><td>Divisas</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 4. Formal frente a informal (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Aspecto</th><th style="width:36%;">Formal</th><th style="width:36%;">Informal</th></tr>\n')
    b.append('<tr><td>Registro</td><td>Sí</td><td>No</td></tr>\n')
    b.append('<tr><td>Boleta</td><td>Emite siempre</td><td>Rara vez</td></tr>\n')
    b.append('<tr><td>Crédito</td><td>Accede</td><td>No accede</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 5. La localidad y el país (versión corta)</caption>\n')
    b.append('<tr><th style="width:26%;">Sentido</th><th style="width:74%;">Ejemplos</th></tr>\n')
    b.append('<tr><td>La localidad da</td><td>Alimentos, fosfatos, artesanía, turismo, energía</td></tr>\n')
    b.append('<tr><td>El país da</td><td>Carreteras y puertos, moneda única, presupuesto para colegios y salud</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>5. Errores frecuentes y preguntas para la clase</h3>\n')
    b.append('    <p>Checks de puntos que el docente debe corregir o enfatizar durante la explicación:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Confundir el comercio con el sector secundario. Corrección: el comercio es servicio (terciario); la transformación es secundaria.</li>\n')
    b.append('      <li>☐ Creer que el PBI mide la población. Corrección: mide el valor de lo producido en un año.</li>\n')
    b.append('      <li>☐ Pensar que la informalidad da acceso al crédito. Corrección: sin registro no hay crédito ni protección.</li>\n')
    b.append('      <li>☐ Olvidar el papel del puerto. Corrección: por Paita viaja la exportación piurana.</li>\n')
    b.append('      <li>☐ Creer que comprar local es pagar de más. Corrección: comparar precio y calidad es parte del consumo responsable.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <p>Preguntas para promover el razonamiento (usar una o dos por clase):</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ ¿Qué puesto de tu barrio falta en el mapa y a qué sector pertenece?</li>\n')
    b.append('      <li>☐ ¿Qué pasaría en el Mercado Modelo si la cosecha del valle falla?</li>\n')
    b.append('      <li>☐ ¿Por qué una planta procesadora genera más valor que la venta de la fruta fresca?</li>\n')
    b.append('      <li>☐ ¿Cómo llegaría la nectarina de tu distrito a un supermercado de otro país?</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>\n')
    b.append('    <p>Al terminar la clase, el estudiante debe poder:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Clasificar actividades de su localidad en los tres sectores, con ejemplos propios.</li>\n')
    b.append('      <li>☐ Seguir la cadena productiva de un producto piurano y ubicar cada eslabón.</li>\n')
    b.append('      <li>☐ Diferenciar mercado interno y exportación, y explicar para qué entran las divisas.</li>\n')
    b.append('      <li>☐ Explicar el PBI como el valor de lo producido por el país en un año.</li>\n')
    b.append('      <li>☐ Justificar el consumo local, la formalidad y la boleta como prácticas que fortalecen la economía.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# Ensamblaje y verificación rápida
# ------------------------------------------------------------------
def main():
    errores = []
    from generar_tema13 import CUE_A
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

    if len(re.findall(r'<ul class="alternativas">', cuerpos["cuestionario.html"])) != 14:
        errores.append("cuestionario: listas OM != 14")
    msc = re.search(r'id="sol-cuest".*?</table>', cuerpos["cuestionario.html"], re.S)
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

    resumen = escribir(CARPETA, cuerpos)
    for k, v in resumen.items():
        print(f"{k}: {v} bytes")
    print("Tema 13 generado.")


if __name__ == "__main__":
    main()
