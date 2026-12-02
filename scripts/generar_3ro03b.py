#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 03 de 3.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_3ro03 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (impuestos y moneda colonial)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (monopolio y contrabando)", "1"),
    ("Razonamiento (trabajo obligatorio)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 03 (3.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El Virreinato del Perú se estableció en:", ["1492.",
                                                            "1542.",
                                                            "1821.",
                                                            "1784."], "0.5")
    h += OM(2, "La base económica del Virreinato fue:", ["la pesca industrial.",
                                                         "la venta de hierro.",
                                                         "la minería de la plata.",
                                                         "el turismo."], "0.5")
    h += OM(3, "El quinto real consistía en:", ["la quinta parte de la plata extraída, para el rey.",
                                                "el salario del encomendero.",
                                                "una feria comercial.",
                                                "la décima parte de las cosechas."], "0.5")
    h += OM(4, "La mita minera fue organizada en la década de 1570 por:", ["Francisco Pizarro.", "el virrey Francisco de Toledo.", "Francis Drake.", "Túpac Amaru II."], "0.5")
    h += OM(5, "Huancavelica era esencial para la economía minera porque:", ["producía mercurio para refinar la plata.", "fue el primer puerto del Pacífico.", "acuñaba monedas de cobre.", "vendía tejidos a Europa."], "0.5")
    h += OM(6, "La encomienda consistía en:", ["un préstamo del Estado al minero.",
                                               "una feria anual de productos.",
                                               "un impuesto al consumo de tabaco.",
                                               "el derecho de cobrar tributo y trabajo de poblaciones asignadas."], "0.5")
    h += OM(7, "El peso de a ocho circuló por el mundo y es considerado:", ["una moneda local del Cusco.",
                                                                            "un impuesto minero.",
                                                                            "la primera moneda global.",
                                                                            "una medida de grano."], "0.5")
    h += OM(8, "El contrabando creció durante el Virreinato porque:", ["los puertos autorizados eran demasiados.",
                                                                       "no existían impuestos.",
                                                                       "la plata no valía nada.",
                                                                       "el monopolio fijaba precios altos y limitaba la oferta."], "0.5")
    h += VF(9, "La Casa de Contratación de Sevilla controlaba el comercio y la navegación con América.")
    h += VF(10, "El tributo indígena se cobraba solo en monedas de oro.")
    h += VF(11, "Los obrajes eran talleres textiles coloniales, muchos con trabajo forzado.")
    h += VF(12, "San Miguel de Piura fue la primera ciudad española fundada en el Perú.")
    h += AP(13, "Completa: El impuesto colonial sobre las ventas de bienes se llamaba ____________________.", "1")
    h += AP(14, "Completa: El flujo autorizado del comercio colonial iba de Sevilla a Portobelo y de allí a ____________________.", "1")
    rel = rel_tabla([
        ("Quinto real", "A. Impuesto del 20 % sobre la plata."),
        ("Mita minera", "B. Turno anual obligatorio en las minas."),
        ("Hacienda", "C. Explotación agrícola-ganadera privada."),
        ("Peso de a ocho", "D. Moneda de plata de circulación mundial."),
        ("Galeón de Manila", "E. Ruta que llevaba plata americana a Asia."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Impuesto</th><th>Sobre qué</th><th>Quién lo pagaba</th><th>Destino</th></tr>\n'
              '        <tr><td>Quinto real</td><td>Plata extraída</td><td>Dueños de minas</td><td>La corona de España</td></tr>'
              '<tr><td>Tributo indígena</td><td>Pago anual</td><td>Hombres indígenas adultos</td><td>Cajas reales</td></tr>'
              '<tr><td>Alcabala</td><td>Ventas de bienes</td><td>Comerciantes</td><td>Administración colonial</td></tr>'
              '<tr><td>Diezmo</td><td>Cosechas</td><td>Agricultores</td><td>La Iglesia</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de impuestos coloniales y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué impuesto gravaba directamente la minería? (0.5) (b) ¿Qué impuesto pagaban los comerciantes por vender? (0.5) (c) Explica por qué el sistema fiscal se concentraba en la minería. (1)</p>\n')
    h += AP(17, "Una fundición produce 1 000 pesos en plata y vende telas por 600 pesos con alcabala del 2 %. (a) Calcula el quinto real de la plata. (1) (b) Calcula la alcabala de la venta. (1) (c) ¿Qué porcentaje del total (plata más venta) paga la operación completa? (1)", "3")
    h += AP(18, "Caso: un mercader de Lima debe decidir entre pagar la ruta autorizada por Portobelo (más lenta y con impuestos) o vender por contrabando en un puerto menor (más barata e ilegal). Identifica el problema económico, evalúa las dos alternativas y entrega una conclusión razonada.", "3")
    h += AP(19, "Explica en dos pasos por qué Potosí y Huancavelica funcionaban como una sola máquina económica.", "1")
    h += AP(20, "¿Qué función económica cumplía la mita minera dentro del sistema de extracción de plata?", "1")
    return h

SOL_A = [
    ("B", "El Virreinato del Perú se estableció en 1542 como división administrativa del Imperio español."),
    ("C", "La minería de la plata de Potosí y Huancavelica era la base económica del Virreinato."),
    ("A", "El quinto real era la quinta parte (20 %) de la plata extraída, que correspondía al rey."),
    ("B", "El virrey Francisco de Toledo organizó la mita minera en la década de 1570."),
    ("A", "El mercurio (azogue) de Huancavelica era indispensable para refinar la plata por amalgamación."),
    ("D", "La encomienda daba al encomendero el derecho de cobrar tributo y trabajo de las poblaciones asignadas."),
    ("C", "El peso de a ocho circuló en Europa, América y Asia: la primera moneda global."),
    ("D", "El monopolio fijaba precios altos y oferta limitada; el contrabando ocupó ese margen."),
    ("V", "La Casa de Contratación organizaba el comercio, las flotas y la navegación con América."),
    ("F", "Se cobraba en dinero o especies. Corrección: el tributo indígena era un pago anual en dinero o especies."),
    ("V", "El obraje producía paños y ropa; el trabajo forzado o semilibre era común en el sistema."),
    ("V", "Fue fundada por Francisco Pizarro en 1532, antes de la fundación de Lima."),
    ("alcabala", "La alcabala gravaba las ventas: antecedente de los impuestos al consumo."),
    ("Lima", "Desde Portobelo el comercio seguía hacia el Callao y Lima, centro comercial virreinal."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Quinto real (A), mita minera (B), hacienda (C), peso de a ocho (D), galeón de Manila (E)."),
    ("(a) el quinto real; (b) la alcabala; (c) porque la plata era la riqueza principal y el motor fiscal", "(a) El quinto real gravaba la plata extraída. (b) La alcabala se cobraba en cada venta. (c) La corona se financiaba con la plata: el sistema minero alimentaba moneda, comercio y administración."),
    ("Respuesta esperada", "(a) Quinto real = 20 % de 1 000 = 200 pesos. (b) Alcabala = 2 % de 600 = 12 pesos. (c) Total pagado = 212 de 1 600 = 13.25 %."),
    ("Respuesta esperada", "Problema: costos y riesgos compiten. Ruta autorizada: legal, estable, pero lenta y con impuestos; contrabando: más barato pero ilegal, con riesgo de sanción y decomiso. Conclusión razonada: mientras el monopolio mantenga precios altos, el incentivo al contrabando existe; reducir el margen entre el precio oficial y el de mercado es la única solución sistemática. Se admite cualquier elección bien justificada."),
    ("Respuesta esperada", "Primero: sin mercurio de Huancavelica no se refinaba la plata de Potosí por amalgamación. Segundo: ambos dependían de la mita minera y de la misma corona; su producción se unificaba en moneda y quinto real."),
    ("Respuesta esperada", "Proveía el trabajo obligatorio que sostenía la producción: los turnos de la mita alimentaban la extracción de plata, la única actividad capaz de financiar al imperio."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 03 (3.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "Potosí y Huancavelica se conectaban porque:", ["ambas producían textiles.", "compartían un solo puerto.", "el mercurio de Huancavelica refinaba la plata de Potosí.", "eran la misma ciudad."], "0.5")
    h += OM(2, "La feria de Portobelo era:", ["el gran mercado de intercambio en la ruta del Atlántico.", "una celebración religiosa de Lima.", "un astillero del Callao.", "una mina de mercurio."], "0.5")
    h += OM(3, "El tributo indígena consistía en:", ["un impuesto a la plata.", "una fiesta comunal.", "el salario de los obrajes.", "un pago anual de los hombres indígenas adultos al Estado colonial."], "0.5")
    h += OM(4, "La hacienda era:", ["un taller textil.",
                                    "una explotación agrícola-ganadera privada.",
                                    "una caja real.",
                                    "un impuesto al consumo."], "0.5")
    h += OM(5, "El galeón de Manila llevaba la plata americana hasta Asia para:", ["fundar intendencias.", "pagar el quinto real.", "comprar bienes orientales.", "construir tambos."], "0.5")
    h += OM(6, "El alzamiento de Túpac Amaru II (1780) se dirigió contra:", ["el monopolio asiático.", "el tributo de Portobelo.", "la creación de Potosí.", "los repartos forzados y los abusos del sistema colonial."], "0.5")
    h += OM(7, "En Piura colonial, el puerto de Paita:", ["fue escala del comercio del Pacífico y sufrió el ataque de Drake en 1578.",
                                                          "competía con Sevilla en acuñación de monedas.",
                                                          "produjo mercurio para Potosí.",
                                                          "no participó del comercio colonial."], "0.5")
    h += OM(8, "El estanco del tabaco a fines del siglo XVIII significaba:", ["que el tabaco se prohibió.", "que el Estado tenía la venta exclusiva del producto.", "que los obrajes lo fabricaban gratis.", "que Piura dejó de cultivarlo."], "0.5")
    h += VF(9, "La mita minera colonial tomó su nombre de la mita incaica, pero su lógica era distinta.")
    h += VF(10, "El quinto real era el 5 % de la plata extraída.")
    h += VF(11, "Las reformas borbónicas crearon las intendencias para administrar con más control fiscal.")
    h += VF(12, "La creación del Virreinato del Río de la Plata (1776) separó el Alto Perú y Potosí del Virreinato del Perú.")
    h += AP(13, "Completa: La décima parte de las cosechas destinada a la Iglesia se llamaba ____________________.", "1")
    h += AP(14, "Completa: El método de refinar la plata con mercurio se llama ____________________.", "1")
    rel = rel_tabla([
        ("Diezmo", "A. Décima parte de las cosechas para la Iglesia."),
        ("Tributo indígena", "B. Pago anual de los hombres indígenas adultos."),
        ("Alcabala", "C. Impuesto sobre las ventas."),
        ("Quinto real", "D. 20 % de la plata para el rey."),
        ("Estanco", "E. Venta exclusiva estatal de un producto."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Institución</th><th>Actividad</th><th>Trabajo</th><th>Beneficiario</th></tr>\n'
              '        <tr><td>Encomienda</td><td>Cobro de tributo</td><td>Población asignada</td><td>Encomendero</td></tr>'
              '<tr><td>Mita minera</td><td>Extracción de plata</td><td>Turnos anuales</td><td>Corona y mineros</td></tr>'
              '<tr><td>Hacienda</td><td>Agricultura y ganadería</td><td>Trabajadores dependientes</td><td>Hacendado</td></tr>'
              '<tr><td>Obraje</td><td>Textiles</td><td>Forzado o semilibre</td><td>Dueño del obraje</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de instituciones coloniales y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué institución sostenía directamente la producción de plata? (0.5) (b) ¿Cuáles dos instituciones eran del mundo rural? (0.5) (c) Explica una diferencia entre encomienda y hacienda. (1)</p>\n')
    h += AP(17, "Un mercader vende mercancías por 1 200 pesos y debe pagar alcabala del 2 %, y su mina produce plata por 900 pesos con quinto real del 20 %. (a) Calcula la alcabala. (1) (b) Calcula el quinto real. (1) (c) ¿Qué impuesto recauda más y qué indica eso sobre la economía colonial? (1)", "3")
    h += AP(18, "Caso: en una provincia colonial, los corregidores aumentan los repartos forzados de mercancías y el tributo sube. Identifica el problema económico (la carga sobre las familias indígenas), las consecuencias previsibles y una conclusión razonada sobre el año 1780.", "3")
    h += AP(19, "¿Por qué se afirma que el peso de a ocho fue la primera moneda global?", "1")
    h += AP(20, "Explica la diferencia entre la lógica de la redistribución incaica y la lógica del quinto real colonial.", "1")
    return h

SOL_B = [
    ("C", "El mercurio (azogue) de Huancavelica era indispensable para la amalgamación de la plata potosina."),
    ("A", "Portobelo (Panamá) era el gran mercado de intercambio en la ruta del Atlántico."),
    ("D", "El tributo indígena era un pago anual de los hombres adultos, en dinero o especies."),
    ("B", "La hacienda era la unidad agrícola-ganadera privada que dominó el mundo rural."),
    ("C", "El galeón de Manila llevaba plata americana a Asia a cambio de bienes orientales."),
    ("D", "Túpac Amaru II se alzó contra los repartos forzados y los abusos del sistema (1780)."),
    ("A", "Paita era escala del Pacífico sur; Drake la atacó en 1578."),
    ("B", "El estanco era la venta exclusiva estatal de un producto, como el tabaco."),
    ("V", "Mismo nombre, lógica opuesta: el Estado inca redistribuía; el sistema colonial extraía."),
    ("F", "Era el 20 %. Corrección: el quinto real equivalía a una quinta parte de la plata extraída."),
    ("V", "Las intendencias (1784) reorganizaron la administración con control fiscal."),
    ("V", "En 1776 el Alto Perú (y Potosí) pasó al nuevo virreinato del Río de la Plata."),
    ("diezmo", "El diezmo sostenía a la Iglesia: décima parte de las cosechas."),
    ("amalgamación", "Refinar plata con mercurio: el método central de la minería colonial."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Diezmo (A), tributo indígena (B), alcabala (C), quinto real (D), estanco (E)."),
    ("(a) la mita minera; (b) encomienda y hacienda; (c) la encomienda cobraba tributo de poblaciones asignadas; la hacienda era una unidad productiva privada", "(a) La mita minera alimentaba directamente la extracción. (b) Hacienda y encomienda operaban en el mundo rural. (c) La encomienda era un derecho de cobro sobre personas; la hacienda, una propiedad productiva con trabajadores dependientes."),
    ("Respuesta esperada", "(a) Alcabala = 2 % de 1 200 = 24 pesos. (b) Quinto real = 20 % de 900 = 180 pesos. (c) El quinto recauda más (180 frente a 24): la economía colonial dependía de la minería, no del comercio interno."),
    ("Respuesta esperada", "Problema: la carga total (tributo, mita y reparto forzado) supera la capacidad de pago de las familias. Consecuencias: endeudamiento, abandono de pueblos y descontento generalizado. Conclusión: la presión explica el alzamiento de Túpac Amaru II en 1780, la mayor rebelión del período colonial andino."),
    ("Respuesta esperada", "Porque se acuñó en gran escala con plata andina y circuló simultáneamente en Europa, América y Asia: sirvió de estándar monetario a nivel mundial durante siglos."),
    ("Respuesta esperada", "La redistribución incaica almacenaba para devolver y proteger a la comunidad; el quinto real extraía una parte de la riqueza para enviarla fuera del territorio. Una devuelve al sistema; la otra lo drena."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 03 (3.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La moneda colonial de plata que circuló por el mundo fue:", ["el peso de a ocho.", "el sol peruano.", "el quinto.", "el real de Huancavelica."], "0.5")
    h += OM(2, "Un obraje era:", ["un impuesto al consumo.", "una mina de mercurio.", "una feria comercial.", "un taller textil colonial."], "0.5")
    h += OM(3, "El virrey Toledo organizó la mita minera para:", ["fundar universidades.", "redistribuir alimentos en años malos.", "sostener la extracción de plata de Potosí y Huancavelica.", "construir el galeón de Manila."], "0.5")
    h += OM(4, "La Casa de Contratación controlaba:", ["las minas de Potosí.", "el comercio y la navegación entre España y América.", "los obrajes de Quito.", "los tributos de Piura."], "0.5")
    h += OM(5, "El reglamento de comercio libre (1778) buscaba:", ["prohibir el comercio con América.", "establecer el diezmo.", "crear el Virreinato del Río de la Plata.", "flexibilizar el monopolio ampliando los puertos autorizados."], "0.5")
    h += OM(6, "En San Miguel de Piura, la población local fue asignada a los conquistadores mediante:", ["ayllus.", "quipus.", "encomiendas.", "tambos."], "0.5")
    h += OM(7, "El ataque del corsario Francis Drake al puerto de Paita ocurrió en:", ["1532.",
                                                                                       "1578.",
                                                                                       "1780.",
                                                                                       "1821."], "0.5")
    h += OM(8, "La crisis final del sistema minero colonial se debió a:", ["el agotamiento de las vetas y la destrucción ambiental de las minas.", "la abundancia infinita de plata.", "el comercio libre con Asia.", "la falta de monedas."], "0.5")
    h += VF(9, "El quinto real financiaba a la corona de España.")
    h += VF(10, "La alcabala era un impuesto sobre la producción minera.")
    h += VF(11, "El tributo indígena podía pagarse en dinero o en especies.")
    h += VF(12, "Las intendencias coloniales se crearon en 1784 como parte de las reformas borbónicas.")
    h += AP(13, "Completa: La institución que daba a un conquistador el derecho de cobrar tributo y trabajo se llamaba ____________________.", "1")
    h += AP(14, "Completa: La gran feria de intercambio del Atlántico colonial se celebraba en ____________________.", "1")
    rel = rel_tabla([
        ("Potosí", "A. Cerro Rico de plata (1545)."),
        ("Huancavelica", "B. Mina de mercurio del Perú."),
        ("Portobelo", "C. Feria de intercambio en Panamá."),
        ("Manila", "D. Destino asiático del galeón."),
        ("Paita", "E. Puerto piurano del Pacífico sur."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Ruta</th><th>Puntos</th><th>Producto principal</th><th>Control</th></tr>\n'
              '        <tr><td>Atlántica</td><td>Sevilla → Portobelo → Lima</td><td>Bienes europeos y plata</td><td>Monopolio y flotas</td></tr>'
              '<tr><td>Pacífico sur</td><td>Callao → Paita y puertos menores</td><td>Comercio regional</td><td>Aduanas y contrabando</td></tr>'
              '<tr><td>Transpacífica</td><td>Acapulco → Manila</td><td>Plata a cambio de bienes asiáticos</td><td>Galeón de Manila</td></tr>'
              '<tr><td>Interna</td><td>Lima → Potosí</td><td>Mercurio, textiles y víveres</td><td>Cajas reales</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de rutas coloniales y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué ruta conectaba la plata con los bienes de Asia? (0.5) (b) ¿En qué ruta aparece el contrabando? (0.5) (c) Explica por qué Paita estaba ligada al comercio regional del Pacífico. (1)</p>\n')
    h += AP(17, "Una caja real recibe en un año 2 000 pesos de quinto real, 500 de tributo indígena y 300 de alcabala. (a) Calcula el total recaudado. (1) (b) ¿Qué porcentaje corresponde al quinto real? (1) (c) ¿Qué revela esa proporción sobre la base de la economía colonial? (1)", "3")
    h += AP(18, "Caso: una familia piurana del siglo XVIII cultiva tabaco en el valle y debe venderlo al estanco estatal a precio oficial bajo; un comprador ilegal ofrece más. Identifica el problema económico, evalúa las alternativas y entrega una conclusión razonada.", "3")
    h += AP(19, "¿Por qué los historiadores distinguen la mita del Tahuantinsuyo de la mita minera colonial aunque compartan nombre?", "1")
    h += AP(20, "¿Qué papel cumplió Piura en el nacimiento de la economía colonial del Perú?", "1")
    return h

SOL_C = [
    ("A", "El peso de a ocho, acuñado con plata andina, circuló por Europa, América y Asia."),
    ("D", "El obraje era el taller textil colonial, muchos con trabajo forzado o semilibre."),
    ("C", "La mita minera alimentaba la extracción de plata: su objetivo era sostener el sistema minero."),
    ("B", "La Casa de Contratación de Sevilla organizaba comercio, flotas y navegación con América."),
    ("D", "El comercio libre de 1778 amplió los puertos autorizados y flexibilizó el monopolio."),
    ("C", "Las encomiendas asignaron tributo y trabajo de la población local a los vecinos conquistadores."),
    ("B", "Drake atacó Paita en 1578: el corsario inglés en el Pacífico sur."),
    ("A", "El agotamiento de vetas y el daño ambiental derrumbaron la producción a fines del siglo XVIII."),
    ("V", "El quinto real era el ingreso fiscal central de la corona en América."),
    ("F", "Gravaba las ventas. Corrección: la alcabala era un impuesto al comercio; el quinto real gravaba la minería."),
    ("V", "El tributo se cobraba en dinero o especies según la zona y la época."),
    ("V", "Las intendencias de 1784 reorganizaron la administración fiscal del virreinato."),
    ("encomienda", "Institución temprana de la conquista: tributo y trabajo de poblaciones asignadas."),
    ("Portobelo", "La feria de Portobelo (Panamá) concentraba el intercambio del Atlántico."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Potosí (A), Huancavelica (B), Portobelo (C), Manila (D), Paita (E)."),
    ("(a) la transpacífica (galeón de Manila); (b) la del Pacífico sur; (c) Paita era escala y puerto regional", "(a) El galeón de Manila llevaba plata a Asia. (b) El Pacífico sur muestra aduanas y contrabando. (c) Paita conectaba la costa norte con el sistema del Pacífico: escala de comercio, también objeto de ataques corsarios."),
    ("Respuesta esperada", "(a) 2 000 + 500 + 300 = 2 800 pesos. (b) 2 000 ÷ 2 800 ≈ 71.4 %. (c) La minería dominaba la recaudación: la economía colonial dependía de la plata."),
    ("Respuesta esperada", "Problema: el precio oficial del estanco es menor que el del mercado informal. Alternativas: vender al estanco (legal, precio bajo) o al comprador ilegal (mejor precio, riesgo de sanción). Conclusión razonada: mientras la brecha de precios exista, la venta ilegal será atractiva; los estancos con precios fuera del mercado generan informalidad, la misma lógica del contrabando."),
    ("Respuesta esperada", "Porque compartían el nombre pero no la lógica: la mita incaica era un turno con sostén y reciprocidad al servicio de la comunidad; la mita minera era trabajo forzado para extraer plata para España."),
    ("Respuesta esperada", "Piura inauguró la vida colonial del Perú con la primera ciudad española (1532), aportó encomiendas, agricultura de valle y el puerto de Paita al sistema comercial: fue puerta norte del nuevo orden económico."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 03 (3.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: la economía del Virreinato.</strong> Plata, trabajo obligatorio, monopolio y sistema fiscal forman el circuito de extracción colonial; Piura aparece como puerta norte del nuevo orden. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m33c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="250" y="14" width="280" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="36" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">VIRREINATO DEL PERÚ</text>
        <text x="390" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">1542-1824 · economía de extracción</text>
        <line x1="390" y1="58" x2="390" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m33c)"/>
        <rect x="250" y="94" width="280" height="44" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="390" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#7a1e1e">PLATA: POTOSÍ Y HUANCAVELICA</text>
        <text x="390" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">quinto real 20 % · peso de a ocho</text>
        <line x1="250" y1="138" x2="170" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m33c)"/>
        <line x1="530" y1="138" x2="610" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m33c)"/>
        <rect x="40" y="178" width="300" height="120" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="190" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">TRABAJO Y CAMPO</text>
        <text x="190" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Encomienda: tributo y trabajo</text>
        <text x="190" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Mita minera: turnos obligatorios</text>
        <text x="190" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Hacienda y obrajes</text>
        <text x="190" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">trabajo obligatorio sostiene la extracción</text>
        <rect x="440" y="178" width="300" height="120" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="590" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">COMERCIO Y FISCALIDAD</text>
        <text x="590" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Monopolio: Sevilla-Portobelo-Lima</text>
        <text x="590" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Galeón de Manila hacia Asia</text>
        <text x="590" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Impuestos: tributo, alcabala, diezmo</text>
        <text x="590" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">monopolio alto → contrabando</text>
        <line x1="190" y1="298" x2="330" y2="338" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m33c)"/>
        <line x1="590" y1="298" x2="450" y2="338" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m33c)"/>
        <rect x="220" y="340" width="340" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="360" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">CRISIS Y REFORMAS</text>
        <text x="390" y="376" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">comercio libre 1778 · intendencias 1784 · Túpac Amaru II 1780</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El quinto real, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) barra total de plata producida en el mes; (2) marcar la quinta parte con color (20 %) y rotularla «quinto real → rey de España»; (3) rotular el resto «costos, salarios y comercio interno»; (4) repetir con otra cifra para practicar el porcentaje. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Quinto real para la pizarra">
        <defs>
          <marker id="m33d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="290" x2="655" y2="290" stroke="#20242c" stroke-width="1.6" marker-end="url(#m33d)"/>
        <line x1="70" y1="290" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m33d)"/>
        <text x="86" y="62" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: barra total de plata (ejemplo: 800 pesos)</text>
        <rect x="150" y="110" width="200" height="180" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <rect x="350" y="226" width="120" height="64" fill="#cfe3cf" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="410" y="216" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">paso 2: 20 % = quinto real (160)</text>
        <text x="410" y="262" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">160</text>
        <text x="250" y="270" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">paso 3: resto = 640 (costos y comercio)</text>
        <rect x="520" y="110" width="110" height="180" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.4" stroke-dasharray="4,3"/>
        <text x="575" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#7a1e1e">paso 4: practicar con 1 500</text>
        <text x="575" y="118" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#7a1e1e">quinto = 300</text>
        <rect x="60" y="268" width="580" height="30" rx="6" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.4"/>
        <text x="76" y="288" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">Leer en voz alta: «el quinto real es un impuesto porcentual: el mismo que hoy se aplica sobre la renta o las ventas».</text>
        <text x="80" y="326" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué haría un país si su riqueza principal fuera una montaña de plata?"<br>'
         '☐ Conectar: del Tahuantinsuyo sin moneda al Virreinato con plata, impuestos y puertos.<br>'
         '☐ Anunciar el tema: minería, trabajo obligatorio, monopolio y sistema fiscal.'),
        ("Bloque 1<br>(12 min)",
         '☐ Potosí y Huancavelica: plata y mercurio como una sola máquina económica.<br>'
         '☐ Quinto real en la pizarra con la Figura 2: 20 % sobre la plata.<br>'
         '☐ Peso de a ocho: la primera moneda global.'),
        ("Bloque 2<br>(13 min)",
         '☐ Encomienda, mita minera, hacienda y obraje: tabla comparativa en la pizarra.<br>'
         '☐ Diferencia entre mita incaica y mita minera colonial (advertencia explícita).<br>'
         '☐ Ejercicio rápido: clasificar cuatro situaciones de trabajo colonial.'),
        ("Bloque 3<br>(12 min)",
         '☐ Dibujar las rutas del monopolio: Sevilla-Portobelo-Lima-Potosí y galeón de Manila.<br>'
         '☐ Impuestos coloniales: tributo, alcabala, diezmo y estancos.<br>'
         '☐ Contrabando como respuesta de mercado al monopolio.'),
        ("Bloque 4<br>(9 min)",
         '☐ Reformas borbónicas: comercio libre 1778, intendencias 1784, repartos y Túpac Amaru II 1780.<br>'
         '☐ Piura: San Miguel 1532, encomiendas, Paita y Drake 1578, tabaco y estanco.<br>'
         '☐ Resolver dudas sobre cálculos de porcentajes (quinto, alcabala).'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Trabajo colonial (versión corta)",
         ["Institución", "En qué consistía"],
         [40, 60],
         [
             ("Encomienda", "Tributo y trabajo de poblaciones asignadas"),
             ("Mita minera", "Turno anual obligatorio en Potosí y Huancavelica"),
             ("Hacienda", "Explotación agrícola-ganadera privada"),
             ("Obraje", "Taller textil con trabajo forzado"),
         ]),
        ("Tabla 3. Impuestos coloniales (versión corta)",
         ["Impuesto", "Sobre qué", "Porcentaje"],
         [30, 45, 25],
         [
             ("Quinto real", "Plata extraída", "20 %"),
             ("Diezmo", "Cosechas", "10 %"),
             ("Alcabala", "Ventas", "porcentaje sobre la venta"),
             ("Tributo indígena", "Pago anual", "monto fijado por ley"),
         ]),
        ("Tabla 4. Rutas del comercio (versión corta)",
         ["Ruta", "Ejes"],
         [40, 60],
         [
             ("Atlántica", "Sevilla - Portobelo - Lima"),
             ("Transpacífica", "Acapulco - Manila (galeón)"),
             ("Interna", "Lima - Potosí (plata y víveres)"),
         ]),
        ("Tabla 5. Piura colonial (versión corta)",
         ["Aspecto", "Dato de estudio"],
         [40, 60],
         [
             ("Fundación", "San Miguel de Piura, 1532 (primera del Perú)"),
             ("Puerto", "Paita: escala del Pacífico; Drake 1578"),
             ("Producción", "Algodón y tabaco en los valles"),
             ("Fiscalidad", "Tributo, alcabala y estanco del tabaco"),
         ]),
    ]
    errores = [
        "Confundir la mita incaica con la mita minera colonial: mismo nombre, lógica opuesta.",
        "Creer que el quinto real era el salario del minero: era el impuesto del 20 % para la corona.",
        "Ubicar Potosí fuera del sistema económico del Virreinato del Perú hasta 1776.",
        "Pensar que el monopolio evitaba el contrabando: lo incentivaba por los precios altos.",
        "Olvidar que San Miguel de Piura fue la primera ciudad española del Perú (1532).",
    ]
    preguntas = [
        "¿Qué funciones del impuesto moderno ya cumplía el quinto real colonial?",
        "¿Por qué el contrabando es la respuesta económica esperada frente a un monopolio?",
        "¿Qué cambió en la vida económica andina cuando el tributo pasó de trabajo a dinero?",
    ]
    cotejo = [
        "Explicar la relación entre Potosí, Huancavelica y el quinto real.",
        "Distinguir encomienda, mita minera, hacienda y obraje con ejemplos.",
        "Describir el monopolio comercial y el papel del contrabando.",
        "Calcular porcentajes de quinto real y alcabala con cifras dadas.",
        "Ubicar la huella virreinal de Piura (San Miguel 1532, Paita, tabaco).",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: partir de la caja central (plata) y abrir hacia trabajo y comercio, preguntando en cada nivel quién gana y quién paga. Encerrar «mismo nombre, lógica opuesta: mita incaica frente a mita minera» en un recuadro doble: es la confusión más frecuente del tema.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que calcule el quinto de 800 antes de dibujar la partición, y luego repetir con 1 500 y con 2 400. Cerrar preguntando qué impuesto actual funciona igual (un porcentaje sobre una base declarada).",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
