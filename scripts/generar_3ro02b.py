#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 02 de 3.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_3ro02 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (organización del trabajo andino)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (reciprocidad y redistribución)", "1"),
    ("Razonamiento (registro en quipus)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 02 (3.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El ayllu era:", ["una moneda de cobre.",
                                 "la comunidad de familias con tierras y antepasado comunes.",
                                 "un almacén estatal.",
                                 "un corredor de mensajes."], "0.5")
    h += OM(2, "El ayni se caracteriza porque:", ["el Estado paga un salario.",
                                                  "se paga con monedas de plata.",
                                                  "la ayuda entre familias se devuelve en la misma forma.",
                                                  "solo trabajan los curacas."], "0.5")
    h += OM(3, "La mita incaica era:", ["un turno rotativo de trabajo al servicio del Estado.",
                                        "un impuesto en moneda.",
                                        "una fiesta religiosa.",
                                        "un mercado de trueque."], "0.5")
    h += OM(4, "Los qullqas eran:", ["terrazas de cultivo.",
                                     "almacenes estatales de alimentos y bienes.",
                                     "cuerdas con nudos.",
                                     "corredores de relevo."], "0.5")
    h += OM(5, "El «archipiélago vertical» significó que un ayllu:", ["compraba productos en mercados lejanos.",
                                                                      "vivía solo en la costa.",
                                                                      "se dividía en cuatro suyos.",
                                                                      "explotaba varios pisos ecológicos a la vez."], "0.5")
    h += OM(6, "El quipu servía para:", ["tejer tocados ceremoniales.",
                                         "pintar las pirámides.",
                                         "registrar censos, rebaños, almacenes y tributos.",
                                         "acumular monedas."], "0.5")
    h += OM(7, "En los años de mala cosecha, la política económica del Estado inca era:", ["cobrar más tributo.",
                                                                                          "dejar sin apoyo a los ayllus.",
                                                                                          "vender reservas a otros imperios.",
                                                                                          "abrir los qullqas y redistribuir alimentos."], "0.5")
    h += OM(8, "El Qhapaq Ñan, declarado Patrimonio Mundial en 2014, es:", ["una red vial andina de más de 30 000 kilómetros.",
                                                                           "un río navegable de la selva.",
                                                                           "un templo del Cusco.",
                                                                           "una moneda antigua."], "0.5")
    h += VF(9, "La minka es el trabajo comunal para un beneficio de todos.")
    h += VF(10, "En el Tahuantinsuyo circulaban monedas de oro como medio de pago.")
    h += VF(11, "Los chasquis transmitían mensajes y quipus por relevos a lo largo del Qhapaq Ñan.")
    h += VF(12, "El mitmac trasladaba familias enteras para poblar y producir en nuevos territorios.")
    h += AP(13, "Completa: El trabajo comunal para limpiar un canal de riego del ayllu se llama ____________________.", "1")
    h += AP(14, "Completa: El registro contable del Estado inca se hacía con ____________________, cuerdas con nudos.", "1")
    rel = rel_tabla([
        ("Ayni", "A. Ayuda recíproca entre familias que se devuelve."),
        ("Minka", "B. Trabajo comunal para beneficio de todos."),
        ("Mita", "C. Turno rotativo al servicio del Estado."),
        ("Qullqa", "D. Almacén estatal de alimentos."),
        ("Tambo", "E. Depósito y alojamiento a un día de marcha."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Piso ecológico</th><th>Producto</th><th>Unidades</th><th>Destino</th></tr>\n'
              '        <tr><td>Costa</td><td>Pescado seco</td><td>300</td><td>Consumo y qullqa</td></tr>'
              '<tr><td>Quechua</td><td>Maíz</td><td>500</td><td>Consumo, qullqa y fiestas</td></tr>'
              '<tr><td>Suni</td><td>Papa</td><td>400</td><td>Consumo y qullqa</td></tr>'
              '<tr><td>Puna</td><td>Lana de alpaca</td><td>120</td><td>Tejidos y trueque</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de producción por piso ecológico de un ayllu y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué piso aporta la lana para los tejidos estatales? (0.5) (b) ¿Cuántas unidades de alimentos produce el ayllu? (0.5) (c) ¿Por qué el ayllu con cuatro pisos resiste mejor una helada? (1)</p>\n')
    h += AP(17, "Un qullqa recibe 500 unidades y entrega 140 al ejército, 90 a los trabajadores de la mita y 70 a familias afectadas por heladas. (a) Calcula las entregas totales. (1) (b) Calcula la reserva que queda. (1) (c) ¿Para qué servirá esa reserva según la lógica de la redistribución? (1)", "3")
    h += AP(18, "Caso: un ayllu de la sierra piurana debe decidir entre enviar su mita a un tambo del Qhapaq Ñan o usarla para ampliar sus andenes. Identifica el problema económico, evalúa las dos alternativas y entrega una conclusión razonada.", "3")
    h += AP(19, "Explica por qué el Tahuantinsuyo podía coordinar su economía sin moneda ni mercados.", "1")
    h += AP(20, "¿Qué función económica cumplen hoy la boleta y la estadística oficial, parecida a la del quipu incaico?", "1")
    return h

SOL_A = [
    ("B", "El ayllu es la comunidad de familias con antepasado y tierras comunes: la célula de la economía andina."),
    ("C", "El ayni es la reciprocidad entre familias: la ayuda se devuelve en la misma forma."),
    ("A", "La mita es el turno rotativo de trabajo para el Estado, alimentado y vestido por este."),
    ("B", "Los qullqas son almacenes estatales desde los que se redistribuye la producción."),
    ("D", "El archipiélago vertical explota varios pisos ecológicos a la vez desde el mismo ayllu (Murra)."),
    ("C", "El quipu es el registro contable andino: censos, rebaños, inventarios y tributos."),
    ("D", "Abrir los qullqas en los años malos era la política económica contra el hambre."),
    ("A", "El Qhapaq Ñan es la red vial andina de más de 30 000 kilómetros, Patrimonio Mundial de la Unesco (2014)."),
    ("V", "La minka reúne al ayllu para obras de beneficio común: canales, caminos, casas."),
    ("F", "No existía moneda. Corrección: el intercambio se regulaba por reciprocidad, redistribución y tributo en trabajo."),
    ("V", "Los chasquis eran corredores de relevo: movían mensajes de memoria y quipus por el camino."),
    ("V", "El mitmac poblaba y reforzaba la producción de nuevos territorios."),
    ("minka", "La minka es el trabajo comunal para un beneficio de todos."),
    ("quipus", "Los quipus registraban la información económica del Estado inca."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Ayni (A), minka (B), mita (C), qullqa (D), tambo (E). Cada letra se usa una sola vez."),
    ("(a) la puna; (b) 1 200 unidades; (c) porque la diversidad de pisos distribuye el riesgo",
     "(a) La lana de alpaca (120) sale de la puna. (b) 300 + 500 + 400 = 1 200 unidades. (c) Si un piso falla, los otros sostienen al ayllu; el archipiélago vertical es una forma de seguro."),
    ("Respuesta esperada",
     "(a) 140 + 90 + 70 = 300 unidades entregadas. (b) Reserva: 500 − 300 = 200 unidades. (c) Proteger en el siguiente año malo, sostener nuevos turnos de la mita y financiar fiestas y reciprocidades."),
    ("Respuesta esperada",
     "Problema: el turno de trabajo es único y sus usos compiten. Enviar la mita al tambo conecta al ayllu con la red imperial y cumple la obligación estatal; ampliar los andenes aumenta la producción futura del propio ayllu. Conclusión razonada: se admite cualquiera de las dos bien justificada, o una combinación si se propone repartir turnos, siempre que se explique el costo de oportunidad elegido."),
    ("Respuesta esperada",
     "Porque las instituciones no monetarias cumplían las funciones del dinero: la reciprocidad fijaba qué se debe devolver, la redistribución acumulaba y repartía desde los qullqas, y los quipus registraban todo; el orden comunitario sustituía al precio."),
    ("Respuesta esperada",
     "Ambos producen la información que permite administrar: la boleta registra ventas y tributos, la estadística mide la economía; el quipu registraba censos, almacenes y tributos del Estado inca. Sin registro no hay administración ni planificación."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 02 (3.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El Tahuantinsuyo estaba organizado en cuatro:", ["reinos rivales.",
                                                                  "suyos con centro en el Cusco.",
                                                                  "puertos de mar.",
                                                                  "monedas regionales."], "0.5")
    h += OM(2, "Las tierras del Tahuantinsuyo se clasificaban en:", ["tierras de venta, de alquiler y de regalo.",
                                                                     "tierras urbanas y rurales.",
                                                                     "tierras del Sol, del Inca y del ayllu.",
                                                                     "tierras mineras y pesqueras."], "0.5")
    h += OM(3, "Los tambos eran:", ["terrazas de cultivo en laderas.",
                                    "monedas de cobre.",
                                    "depósitos y alojamientos del Qhapaq Ñan, a un día de marcha entre sí.",
                                    "vestimentas de los curacas."], "0.5")
    h += OM(4, "El curaca:", ["dirigía el ayllu y actuaba como enlace con el Estado.",
                              "acuñaba monedas en el Cusco.",
                              "comandaba la flota del Titicaca.",
                              "era el único vendedor autorizado."], "0.5")
    h += OM(5, "Los pisos ecológicos explotados por un ayllu incluían:", ["solo la puna.",
                                                                         "solo la selva alta.",
                                                                         "solo los valles desérticos.",
                                                                         "costa, yunga, quechua, suni y puna."], "0.5")
    h += OM(6, "En la sierra de Piura, la huella del Tahuantinsuyo se observa en:", ["una ceca de monedas en Paita.",
                                                                                     "un puerto imperial en Máncora.",
                                                                                     "ningún vestigio.",
                                                                                     "ramales del Qhapaq Ñan en Ayabaca y Huancabamba."], "0.5")
    h += OM(7, "La redistribución inca difería del mercado porque:", ["los precios subían con la escasez.",
                                                                     "el Estado almacenaba y repartía según necesidades y campañas.",
                                                                     "los comerciantes fijaban los precios.",
                                                                     "se pagaba con billetes."], "0.5")
    h += OM(8, "Los andenes y los waru waru son ejemplos de:", ["técnica agrícola andina: terrazas y camellones contra heladas.",
                                                                "monedas de piedra.",
                                                                "registros contables.",
                                                                "correos imperiales."], "0.5")
    h += VF(9, "El ayni y la minka siguen practicándose en comunidades del Perú actual.")
    h += VF(10, "La mita exigía que los ayllus pagaran moneda al Estado.")
    h += VF(11, "El archipiélago vertical permitía obtener variedad de productos sin mercados.")
    h += VF(12, "Los qullqas solo guardaban armas de guerra.")
    h += AP(13, "Completa: La autoridad del ayllu que organizaba el trabajo se llamaba ____________________.", "1")
    h += AP(14, "Completa: El concepto de «control vertical de pisos ecológicos» fue descrito por el historiador ____________________.", "1")
    rel = rel_tabla([
        ("Costa", "A. Pescado, sal y algodón."),
        ("Quechua", "B. Maíz de laderas templadas."),
        ("Puna", "C. Papa, pastos y camélidos."),
        ("Qullqa", "D. Almacén estatal."),
        ("Chasqui", "E. Corredor de relevo."),
    ])
    h += AP(15, "Relaciona cada piso o institución con su aporte. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Institución</th><th>Quién la organiza</th><th>Beneficiario</th><th>Devuelve el trabajo</th></tr>\n'
              '        <tr><td>Ayni</td><td>Dos familias</td><td>Las dos familias</td><td>Sí, en la misma forma</td></tr>'
              '<tr><td>Minka</td><td>El ayllu</td><td>Toda la comunidad</td><td>Por compromiso comunal</td></tr>'
              '<tr><td>Mita</td><td>El Estado</td><td>El Estado (obras y tambos)</td><td>Alimentación y vestido estatales</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de instituciones del trabajo y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué institución exige devolver la ayuda en la misma forma? (0.5) (b) ¿Quién sostiene a los trabajadores de la mita? (0.5) (c) Explica una diferencia entre minka y mita. (1)</p>\n')
    h += AP(17, "Un ayllu tiene colonos en la costa y en la puna. La sequía arruina el maíz de la quechua (400 unidades esperadas). (a) ¿Qué productos de otros pisos pueden sostener al ayllu? (1) (b) ¿Qué papel cumplen los qullqas en esta situación? (1) (c) ¿Por qué el archipiélago vertical actúa como un seguro? (1)", "3")
    h += AP(18, "Caso: el Estado inca decide poblar una zona alta despoblada con familias de la costa. Identifica el problema económico (producir y controlar el territorio), la institución que usaría (mitmac), las alternativas de ubicación y una conclusión razonada sobre los beneficios para la producción.", "3")
    h += AP(19, "Explica por qué el tributo incaico se pagaba en trabajo y no en dinero.", "1")
    h += AP(20, "¿Qué información del qullqa debía registrar el quipucamayo y para qué decisiones servía?", "1")
    return h

SOL_B = [
    ("B", "Los cuatro suyos (Chinchaysuyu, Antisuyu, Contisuyu y Collasuyu) tenían centro en el Cusco."),
    ("C", "Las tierras se dividían en del Sol (culto), del Inca (Estado) y del ayllu (comunidad)."),
    ("C", "Los tambos eran depósitos y alojamiento del camino, cada uno a un día de marcha del siguiente."),
    ("A", "El curaca organizaba el trabajo del ayllu y era el enlace con el Estado."),
    ("D", "Los pisos ecológicos: costa, yunga, quechua, suni y puna, cada uno con productos propios."),
    ("D", "Los ramales altoandinos del Qhapaq Ñan en Ayabaca y Huancabamba son la huella imperial en Piura."),
    ("B", "La redistribución almacenaba y repartía según necesidades, campañas y años malos, no según precios."),
    ("A", "Andenes (terrazas) y waru waru (camellones con agua contra heladas) son técnica agrícola andina."),
    ("V", "El ayni y la minka continúan en muchas comunidades campesinas: historia económica viva."),
    ("F", "No existía moneda. Corrección: la mita se pagaba con alimentación y vestido del Estado; el tributo era trabajo."),
    ("V", "Con varios pisos, el ayllu reúne pescado, maíz y papa sin comprarlos en mercados."),
    ("F", "Los qullqas guardaban alimentos y bienes. Corrección: almacenaban producción, tejidos y reservas para redistribuir."),
    ("curaca", "El curaca dirigía el ayllu y actuaba como enlace con el Estado."),
    ("John Murra", "Murra describió el control vertical de un máximo de pisos ecológicos (archipiélago vertical)."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Costa (A), quechua (B), puna (C), qullqa (D), chasqui (E)."),
    ("(a) el ayni; (b) el Estado; (c) la minka beneficia a todos y no se devuelve en forma exacta, la mita es un turno para el Estado",
     "(a) El ayni se devuelve en la misma forma. (b) El Estado alimentaba y vestía a los mitayos. (c) La minka es comunal y de beneficio común; la mita es servicio rotativo al Estado, con sostén estatal."),
    ("Respuesta esperada",
     "(a) El pescado seco de la costa (300) y la papa y carne de la puna pueden sostener al ayllu. (b) Los qullqas liberan reservas almacenadas para el consumo. (c) Porque la diversidad de pisos distribuye el riesgo: si un piso falla, los otros y la reserva cubren."),
    ("Respuesta esperada",
     "Problema: producir más y controlar un territorio despoblado. Institución: mitmac, el traslado de familias enteras. Alternativas: poblar la zona alta con colonos costeros, con colonos de la sierra vecina o mezclar ambos. Conclusión razonada: la mezcla amplía los pisos explotados y refuerza el control político; se admite cualquier ubicación bien justificada."),
    ("Respuesta esperada",
     "Porque no existía moneda: el trabajo era la riqueza que cada ayllu podía entregar. El Estado alimentaba a los trabajadores, y así el tributo en trabajo financiaba caminos, tambos y tierras estatales sin circular moneda."),
    ("Respuesta esperada",
     "Entradas por temporada, salidas por campaña o año malo, y saldos por almacén. Con eso el Estado decidía cuánto redistribuir, dónde sostener turnos de mita y cuánto reservar para el siguiente año."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 02 (3.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La economía del Tahuantinsuyo se organizaba con:", ["mercados y precios fluctuantes.",
                                                                    "reciprocidad, redistribución y trabajo colectivo.",
                                                                    "bancos y créditos.",
                                                                    "comercio internacional de especulación."], "0.5")
    h += OM(2, "Si un qullqa recibe 400 unidades y entrega 260, la reserva es:", ["660 unidades.",
                                                                                 "260 unidades.",
                                                                                 "400 unidades.",
                                                                                 "140 unidades."], "0.5")
    h += OM(3, "El tributo andino se pagaba principalmente en:", ["monedas de plata.",
                                                                  "oro fundido.",
                                                                  "trabajo organizado por turnos.",
                                                                  "billetes de tejido."], "0.5")
    h += OM(4, "Los chasquis movían:", ["piedras de construcción.",
                                        "monedas entre mercados.",
                                        "semillas de maíz.",
                                        "mensajes de memoria y quipus por relevos."], "0.5")
    h += OM(5, "El waru waru era:", ["un camellón de cultivo rodeado de agua contra las heladas.",
                                     "una danza agrícola.",
                                     "un impuesto colonial.",
                                     "una moneda de piedra."], "0.5")
    h += OM(6, "Los quipucamayos:", ["tejían los tocados del Inca.",
                                     "comandaban los ejércitos.",
                                     "eran los contadores oficiales que llevaban los quipus.",
                                     "cultivaban solo coca."], "0.5")
    h += OM(7, "La anexión de Piura al Tahuantinsuyo ocurrió:", ["en las últimas campañas de expansión, en la época de Huayna Cápac.",
                                                                 "antes de la existencia del Cusco.",
                                                                 "en el siglo XIX.",
                                                                 "con la llegada de los españoles."], "0.5")
    h += OM(8, "Los Tallán de la costa piurana mantenían una economía de:", ["banca y seguros.",
                                                                             "valle, pesca y trueque, integrada luego a la organización imperial.",
                                                                             "minería de hierro.",
                                                                             "comercio con Mesopotamia."], "0.5")
    h += VF(9, "El ayllu asignaba tierras a las familias según sus necesidades y organizaba el trabajo colectivo.")
    h += VF(10, "La reciprocidad era una obligación económica, no un acto de caridad.")
    h += VF(11, "Los tambos se ubicaban cada día de marcha para sostener a viajeros oficiales y ejércitos.")
    h += VF(12, "El Qhapaq Ñan fue construido después de la Independencia del Perú.")
    h += AP(13, "Completa: Las tierras del culto al Sol, del Estado y de las comunidades se dividían según ____________________ categorías.", "1")
    h += AP(14, "Completa: El traslado de familias enteras a nuevos territorios para poblar y producir se llama ____________________.", "1")
    rel = rel_tabla([
        ("Reciprocidad", "A. Obligación de devolver en la misma forma."),
        ("Redistribución", "B. Almacenar y repartir desde el Estado."),
        ("Tributo andino", "C. Pago en trabajo al Estado."),
        ("Quipu", "D. Registro de cuerdas con nudos."),
        ("Ayllu", "E. Comunidad con tierras y antepasado comunes."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Flujo del qullqa</th><th>Unidades</th><th>Servicio del Estado</th></tr>\n'
              '        <tr><td>Entrada de la temporada</td><td>600</td><td>Producción y tributo en trabajo</td></tr>'
              '<tr><td>Salida al ejército</td><td>150</td><td>Campañas militares</td></tr>'
              '<tr><td>Salida a la mita</td><td>90</td><td>Turnos de obras y tambos</td></tr>'
              '<tr><td>Salida por sequía</td><td>110</td><td>Protección de comunidades</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de flujos de un qullqa y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Cuántas unidades salieron en total? (0.5) (b) ¿Cuántas quedan de reserva? (0.5) (c) ¿Qué salida muestra la función social de la redistribución y por qué? (1)</p>\n')
    h += AP(17, "Un ayllu piurano mantiene colonos en la costa (pescado y sal) y en la quechua (maíz). (a) Enumera dos productos que el ayllu obtiene sin comprarlos en mercados. (1) (b) Explica cómo la lana de la puna llega al ayllu aunque no tenga colonos allí. (1) (c) ¿Qué papel cumplen las llamas? (1)", "3")
    h += AP(18, "Caso: una comunidad de Ayabaca debe reparar el tramo del Qhapaq Ñan que pasa por su territorio y, al mismo tiempo, una familia perdió su casa por un incendio. Identifica el problema económico, las instituciones que resolverían cada necesidad (mita y minka o ayni) y una conclusión razonada.", "3")
    h += AP(19, "Explica la diferencia entre la mita incaica y un impuesto en dinero actual.", "1")
    h += AP(20, "¿Por qué se afirma que el ayni y la minka son historia económica viva en el Perú?", "1")
    return h

SOL_C = [
    ("B", "Reciprocidad, redistribución y trabajo colectivo coordinaban la economía sin moneda ni mercados."),
    ("D", "Reserva = 400 − 260 = 140 unidades."),
    ("C", "El tributo andino era trabajo organizado: tierras del Sol y del Inca primero, mitas y turnos."),
    ("D", "Los chasquis transmitían mensajes de memoria y movían quipus por relevos."),
    ("A", "El waru waru protege del frío y regula la humedad alrededor del Titicaca."),
    ("C", "Los quipucamayos llevaban y leían los quipus: contadores oficiales del Estado."),
    ("A", "Piura se integró en las últimas campañas de expansión, en tiempos de Huayna Cápac."),
    ("B", "Los Tallán combinaban valle, pesca y trueque, integrados después a la organización imperial."),
    ("V", "El ayllu asignaba tierras por necesidad y organizaba el trabajo: funciones de la comunidad."),
    ("V", "La reciprocidad obligaba a devolver: era la norma económica que ataba a familias, curacas y Estado."),
    ("V", "Un tambo por día de marcha sostenía al ejército, a los funcionarios y a los viajeros oficiales."),
    ("F", "Es prehispánico. Corrección: el Qhapaq Ñan es la red vial del Tahuantinsuyo, Patrimonio Mundial desde 2014."),
    ("tres", "Tierras del Sol, del Inca y del ayllu: tres categorías."),
    ("mitmac", "El mitmac (mitimaes) trasladaba familias para poblar, producir y controlar territorios."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Reciprocidad (A), redistribución (B), tributo andino (C), quipu (D), ayllu (E)."),
    ("(a) 350 unidades; (b) 250 unidades; (c) la salida por sequía: protege del hambre",
     "(a) 150 + 90 + 110 = 350. (b) 600 − 350 = 250. (c) La salida por sequía muestra la protección social del sistema: el almacén estatal se abre para comunidades afectadas."),
    ("Respuesta esperada",
     "(a) Pescado y sal de la costa; maíz de la quechua. (b) Por reciprocidad y trueque con ayllus vecinos de la puna, y por caravanas de llamas que mueven la lana entre pisos. (c) Las llamas son el transporte andino: cargan productos entre pisos ecológicos."),
    ("Respuesta esperada",
     "Problema: el trabajo disponible debe repartirse entre una obra estatal y una emergencia familiar. La mita cubre el tramo del camino (obligación con el Estado); la minka o el ayni reconstruyen la casa (ayuda comunal o recíproca). Conclusión razonada: el sistema andino tiene instituciones específicas para cada situación; el orden social se sostiene porque cada obligación tiene su forma de trabajo."),
    ("Respuesta esperada",
     "La mita incaica se pagaba en trabajo por turnos y el Estado alimentaba al trabajador; el impuesto actual se paga en soles sobre ingresos, ventas o propiedades. Ambos financian bienes comunes, pero cambian la forma y la administración."),
    ("Respuesta esperada",
     "Porque siguen practicándose en comunidades campesinas: la ayuda recíproca (ayni) y el trabajo comunal (minka) continúan organizando la producción en la sierra piurana y en todo el Ande peruano."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 02 (3.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: la economía del Tahuantinsuyo.</strong> Ayllu, pisos ecológicos, trabajo colectivo, redistribución y registro forman un sistema completo sin moneda ni mercados. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m32c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="250" y="14" width="280" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="36" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">TAHUANTINSUYO</text>
        <text x="390" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Estado planificador sin moneda ni mercados</text>
        <line x1="390" y1="58" x2="390" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32c)"/>
        <rect x="250" y="94" width="280" height="44" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="390" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#3c6e3c">AYLLU</text>
        <text x="390" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">tierras comunes · curaca · ayuda mutua</text>
        <line x1="250" y1="138" x2="170" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32c)"/>
        <line x1="530" y1="138" x2="610" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m32c)"/>
        <rect x="40" y="178" width="300" height="120" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="190" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">TRABAJO Y TERRITORIO</text>
        <text x="190" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Pisos ecológicos: archipiélago vertical</text>
        <text x="190" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Ayni · minka · mita · mitmac</text>
        <text x="190" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Tierras del Sol, del Inca y del ayllu</text>
        <text x="190" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">el tributo se paga en trabajo</text>
        <rect x="440" y="178" width="300" height="120" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="590" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">REDISTRIBUCIÓN Y REGISTRO</text>
        <text x="590" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Qullqas y tambos del Estado</text>
        <text x="590" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Ejército, fiestas y años de mala cosecha</text>
        <text x="590" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Quipus y quipucamayos</text>
        <text x="590" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">el almacén es la política económica</text>
        <line x1="190" y1="298" x2="330" y2="338" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m32c)"/>
        <line x1="590" y1="298" x2="450" y2="338" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m32c)"/>
        <rect x="220" y="340" width="340" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="360" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">QHAPAQ ÑAN</text>
        <text x="390" y="376" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">más de 30 000 km · tambos · chasquis · Piura: Ayabaca y Huancabamba</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El ciclo de la redistribución, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) caja de producción del ayllu; (2) flecha hacia el qullqa central; (3) tres flechas de salida: ejército y mita, fiestas y reciprocidades, años de mala cosecha; (4) el quipu registrando entradas y salidas al costado. Esquema didáctico con datos de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Ciclo de la redistribución para la pizarra">
        <defs>
          <marker id="m32d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <rect x="40" y="70" width="170" height="56" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="125" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">paso 1: PRODUCCIÓN</text>
        <text x="125" y="110" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">pisos ecológicos del ayllu</text>
        <line x1="210" y1="98" x2="290" y2="98" stroke="#20242c" stroke-width="1.8" marker-end="url(#m32d)"/>
        <rect x="292" y="64" width="150" height="68" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="2"/>
        <text x="367" y="90" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">paso 2: QULLQA</text>
        <text x="367" y="108" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">almacén del Estado</text>
        <line x1="442" y1="80" x2="520" y2="42" stroke="#7a1e1e" stroke-width="1.8" marker-end="url(#m32d)"/>
        <line x1="442" y1="98" x2="520" y2="98" stroke="#7a1e1e" stroke-width="1.8" marker-end="url(#m32d)"/>
        <line x1="442" y1="116" x2="520" y2="152" stroke="#7a1e1e" stroke-width="1.8" marker-end="url(#m32d)"/>
        <text x="526" y="42" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">paso 3: ejército y mita</text>
        <text x="526" y="102" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">fiestas y reciprocidades</text>
        <text x="526" y="158" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">años de mala cosecha</text>
        <rect x="292" y="180" width="150" height="40" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="367" y="204" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">paso 4: QUIPU</text>
        <text x="80" y="250" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">Ejemplo en la pizarra: entra 500; salen 140 (ejército), 90 (mita) y 70 (heladas); quedan 200 de reserva.</text>
        <rect x="60" y="268" width="580" height="30" rx="6" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.4"/>
        <text x="76" y="288" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#7a1e1e">Leer en voz alta: «sin almacén ni registro no hay redistribución: el qullqa es la política económica del Estado inca».</text>
        <text x="80" y="326" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Puede funcionar un país sin dinero?" Anotar respuestas y anunciar que hoy se estudia un caso histórico real.<br>'
         '☐ Conectar: el tema anterior terminó en la secuencia andina; hoy se llega al Estado que la unificó.<br>'
         '☐ Anunciar el tema: ayllu, trabajo colectivo, redistribución y registro.'),
        ("Bloque 1<br>(12 min)",
         '☐ El ayllu: tierras comunes, curaca, ayuda mutua.<br>'
         '☐ Pisos ecológicos en la pizarra: costa, yunga, quechua, suni y puna.<br>'
         '☐ Archipiélago vertical: un ayllu con colonos en varios pisos (Murra).'),
        ("Bloque 2<br>(13 min)",
         '☐ Tierras del Sol, del Inca y del ayllu; el orden de cultivo como tributo.<br>'
         '☐ Ayni, minka y mita con la tabla comparativa; mitmac para poblar.<br>'
         '☐ Ejercicio rápido: clasificar cuatro situaciones de trabajo.'),
        ("Bloque 3<br>(12 min)",
         '☐ Dibujar el ciclo de la redistribución (Figura 2 de este documento) paso a paso.<br>'
         '☐ Qullqas, tambos y chasquis: infraestructura del Estado.<br>'
         '☐ Quipus y quipucamayos: el registro contable andino.'),
        ("Bloque 4<br>(9 min)",
         '☐ Piura: anexión tardía, Tallán, ramales del Qhapaq Ñan en Ayabaca y Huancabamba.<br>'
         '☐ Ayni y minka hoy: la economía andina como historia viva.<br>'
         '☐ Resolver dudas: mita incaica frente a mita minera colonial (advertir la diferencia).'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Instituciones del trabajo (versión corta)",
         ["Institución", "Quién se beneficia", "Ejemplo"],
         [24, 38, 38],
         [
             ("Ayni", "Las dos familias", "Siembra cruzada entre vecinos"),
             ("Minka", "Toda la comunidad", "Limpiar el canal"),
             ("Mita", "El Estado", "Tramo del Qhapaq Ñan"),
             ("Mitmac", "El Estado y la zona nueva", "Poblar un piso ecológico"),
         ]),
        ("Tabla 3. Pisos ecológicos (versión corta)",
         ["Piso", "Producto típico"],
         [50, 50],
         [
             ("Costa", "Pescado, sal, algodón"),
             ("Quechua", "Maíz de laderas"),
             ("Suni y puna", "Papa, quinua, camélidos"),
         ]),
        ("Tabla 4. Ciclo de la redistribución (versión corta)",
         ["Flujo", "Ejemplo (datos de estudio)"],
         [50, 50],
         [
             ("Entra al qullqa", "500 unidades"),
             ("Sale a ejército y mita", "140 + 90 unidades"),
             ("Sale a años malos", "70 unidades"),
             ("Queda de reserva", "200 unidades"),
         ]),
        ("Tabla 5. Piura inca (versión corta)",
         ["Aspecto", "Dato de estudio"],
         [40, 60],
         [
             ("Anexión", "Época de Huayna Cápac"),
             ("Pueblos", "Tallán de la costa y comunidades de sierra"),
             ("Qhapaq Ñan", "Ramales en Ayabaca y Huancabamba"),
             ("Hoy", "Ayni y minka en comunidades altoandinas"),
         ]),
    ]
    errores = [
        "Confundir ayni con mita: el ayni se devuelve entre familias; la mita es un turno para el Estado.",
        "Creer que existió moneda inca: el intercambio funcionó con reciprocidad y redistribución.",
        "Igualar la mita incaica con la mita minera colonial: la primera fue turnos alimentados por el Estado; la segunda se estudia en el próximo tema y fue un sistema de extracción distinto.",
        "Pensar que la redistribución era caridad: era una obligación económica recíproca.",
        "Olvidar el registro: sin quipus, la redistribución no habría sido administrable.",
    ]
    preguntas = [
        "¿Qué funciones del dinero cumplían el qullqa y la reciprocidad en el Tahuantinsuyo?",
        "¿Por qué el archipiélago vertical funciona como un seguro económico para el ayllu?",
        "¿Qué tienen en común el quipu inca y la estadística oficial actual?",
    ]
    cotejo = [
        "Describir el ayllu y su papel de unidad económica básica.",
        "Distinguir ayni, minka y mita con ejemplos propios.",
        "Explicar la redistribución a partir de los qullqas y los tambos.",
        "Ubicar los pisos ecológicos y el archipiélago vertical (Murra).",
        "Nombrar las huellas del Tahuantinsuyo en Piura con ejemplos.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: partir del ayllu y subir hacia el Estado, preguntando en cada nivel quién decide y quién registra. Encerrar «sin almacén ni registro no hay redistribución» en un recuadro doble: es la idea que más se confunde al explicar la economía inca.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que decida en qué orden se dibujan las tres salidas del qullqa y por qué (la salida por años malos suele ir al final: es la reserva de emergencia). Cerrar preguntando qué pasaría si los quipus desaparecieran.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
