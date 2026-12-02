#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 04 de 3.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_3ro04 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (deuda e ingresos públicos)", "3"),
    ("Análisis de caso (finanzas del Estado naciente)", "3"),
    ("Razonamiento (endeudamiento público)", "1"),
    ("Razonamiento (inestabilidad y caudillismo)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 04 (3.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La Independencia del Perú fue proclamada el:", ["28 de julio de 1821.",
                                                                "28 de julio de 1831.",
                                                                "9 de diciembre de 1824.",
                                                                "4 de enero de 1821."], "0.5")
    h += OM(2, "La batalla de Ayacucho consolidó la Independencia en:", ["1821.",
                                                                        "1822.",
                                                                        "1824.",
                                                                        "1826."], "0.5")
    h += OM(3, "El primer préstamo externo del Perú se contrató en Londres en:", ["1819.",
                                                                                  "1822.",
                                                                                  "1841.",
                                                                                  "1863."], "0.5")
    h += OM(4, "La restauración de la contribución de indígenas en 1826 muestra:", ["la riqueza de la minería republicana.",
                                                                                    "la debilidad fiscal del Estado nuevo.",
                                                                                    "el éxito de las aduanas.",
                                                                                    "el fin de los impuestos."], "0.5")
    h += OM(5, "El caudillismo afectó la economía porque:", ["atraía capitales estables.",
                                                             "aumentaba el quinto real.",
                                                             "generaba gastos militares y revoluciones constantes.",
                                                             "creaba monedas fuertes."], "0.5")
    h += OM(6, "Ramón Castilla consolidó la deuda interna en:", ["1822.",
                                                                 "1849.",
                                                                 "1863.",
                                                                 "1879."], "0.5")
    h += OM(7, "La moneda nacional adoptada en 1863 fue:", ["el peso de a ocho.",
                                                            "el real.",
                                                            "la libra.",
                                                            "el sol."], "0.5")
    h += OM(8, "Piura declaró su independencia el:", ["28 de julio de 1821.",
                                                      "4 de enero de 1821.",
                                                      "9 de diciembre de 1824.",
                                                      "5 de diciembre de 1854."], "0.5")
    h += VF(9, "Tras la Independencia, los puertos peruanos se abrieron al comercio de cualquier nación.")
    h += VF(10, "El préstamo de 1822 entró completo a las cajas fiscales y resolvió el problema fiscal del Estado.")
    h += VF(11, "Ramón Castilla ordenó las finanzas públicas apoyado en la renta del guano.")
    h += VF(12, "Las jabonerías de Piura producían plata refinada para la exportación.")
    h += AP(13, "Completa: La batalla de ____________________ (1824) consolidó la Independencia del Perú.", "1")
    h += AP(14, "Completa: La ____________________ de indígenas, restaurada en 1826, reprodujo el tributo colonial con otro nombre.", "1")
    rel = rel_tabla([
        ("Préstamo de 1822", "A. Primera deuda externa del Perú."),
        ("Batalla de Ayacucho", "B. Consolidó la Independencia en 1824."),
        ("Contribución directa", "C. Impuesto republicano sobre rentas y propiedades."),
        ("Ramón Castilla", "D. Consolidación de la deuda interna en 1849."),
        ("Paita", "E. Puerto piurano reactivado con el comercio libre."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Fuente de ingreso</th><th>De dónde venía</th><th>Quién la aportaba</th><th>Destino</th></tr>\n'
              '        <tr><td>Aduanas</td><td>Comercio exterior</td><td>Comerciantes y exportadores</td><td>Gastos del Estado nuevo</td></tr>'
              '<tr><td>Contribución directa</td><td>Rentas y propiedades declaradas</td><td>Propietarios</td><td>Cajas fiscales</td></tr>'
              '<tr><td>Contribución de indígenas</td><td>Pago anual (1826)</td><td>Hombres indígenas adultos</td><td>Cajas fiscales</td></tr>'
              '<tr><td>Renta del guano</td><td>Venta al exterior (desde 1841)</td><td>Compradores europeos</td><td>Financiamiento del Estado</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de ingresos del Estado republicano temprano y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué fuente de ingreso se restauró en 1826? (0.5) (b) ¿Qué ingreso creció desde 1841? (0.5) (c) Explica por qué las aduanas se volvieron la fuente central de la recaudación. (1)</p>\n')
    h += AP(17, "Un año fiscal de la república temprana recauda 400 000 pesos de aduanas, 150 000 de contribución directa y 100 000 de contribución de indígenas. (a) Calcula el total recaudado. (1) (b) ¿Qué porcentaje representan las aduanas? (1) (c) ¿Qué revela esa proporción sobre la economía del Estado temprano? (1)", "3")
    h += AP(18, "Caso: el Estado nuevo debe decidir entre subir las contribuciones internas a una población ya agotada o apoyarse en las aduanas del comercio libre. Identifica el problema económico, evalúa las dos alternativas y entrega una conclusión razonada.", "3")
    h += AP(19, "Explica en dos pasos por qué el préstamo de 1822 comprometió los ingresos del futuro.", "1")
    h += AP(20, "¿Por qué el caudillismo es un problema económico además de un problema político?", "1")
    return h

SOL_A = [
    ("A", "La Independencia fue proclamada el 28 de julio de 1821 por San Martín."),
    ("C", "Ayacucho consolidó la Independencia el 9 de diciembre de 1824."),
    ("B", "El préstamo de Londres de 1822 fue la primera deuda externa del Perú."),
    ("B", "Restaurar el tributo muestra que la caja del Estado nuevo seguía vacía."),
    ("C", "Revoluciones y gastos militares desalientan la inversión y drenan la caja."),
    ("D", "Castilla ordenó en 1849 la consolidación de la deuda interna."),
    ("D", "El sol, moneda nacional de sistema decimal, se adoptó en 1863."),
    ("A", "Piura declaró su independencia el 4 de enero de 1821."),
    ("V", "Terminó el monopolio español: los puertos se abrieron al mundo."),
    ("F", "Entró una fracción del monto y se comprometió todo. Corrección: el préstamo trasladó costos al futuro en lugar de resolverlos."),
    ("V", "La renta del guano permitió a Castilla consolidar deudas y ordenar las finanzas."),
    ("F", "Producían jabón de algarrobo y cueros. Corrección: la plata no era producto piurano de esa época."),
    ("Ayacucho", "Victoria decisiva del 9 de diciembre de 1824."),
    ("contribución", "El tributo colonial volvió con otro nombre ante la falta de ingresos."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Préstamo de 1822 (A), Ayacucho (B), contribución directa (C), Castilla (D), Paita (E)."),
    ("(a) la contribución de indígenas; (b) la renta del guano; (c) porque el comercio libre creció y las aduanas gravan cada operación", "(a) La contribución de indígenas, restaurada en 1826. (b) La renta del guano desde 1841. (c) El comercio libre multiplicó las operaciones de importación y exportación; gravarlas produce ingresos regulares sin castigar de nuevo a la misma población."),
    ("Respuesta esperada", "(a) Total = 400 000 + 150 000 + 100 000 = 650 000 pesos. (b) 400 000 ÷ 650 000 ≈ 61.5 %. (c) El comercio exterior era la columna vertebral de la recaudación: el Estado temprano vivía de los puertos."),
    ("Respuesta esperada", "Problema: llenar una caja vacía sin asfixiar a la población. Subir contribuciones: ingreso rápido, pero carga sobre base pobre y riesgo de descontento (el antecedente de 1826). Aduanas: ingresos que crecen con el comercio, menos dolorosos, aunque requieren puertos activos. Conclusión razonada: la vía sostenible apoya el ingreso en el comercio; el Estado combinó ambas y terminó necesitando una renta nueva (el guano)."),
    ("Respuesta esperada", "Primero: entró menos dinero del pactado (por ejemplo, un 60 %). Segundo: se comprometió devolver el monto completo más intereses; los ingresos de años siguientes quedaron hipotecados."),
    ("Respuesta esperada", "Cada revolución exige gastos imprevistos (tropas, armas) y genera inseguridad: sin estabilidad, nadie invierte, la producción no crece y la recaudación tampoco."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 04 (3.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "La Independencia significó para el comercio peruano:", ["más monopolio español.",
                                                                        "puertos abiertos a comerciantes de cualquier nación.",
                                                                        "el fin de las aduanas.",
                                                                        "la prohibición de exportar."], "0.5")
    h += OM(2, "El guano comenzó a exportarse comercialmente hacia:", ["1821.",
                                                                       "1841.",
                                                                       "1863.",
                                                                       "1879."], "0.5")
    h += OM(3, "La consolidación de la deuda interna (1849) consistió en:", ["ordenar y unificar las deudas del Estado.",
                                                                             "pedir un nuevo préstamo en Londres.",
                                                                             "abolir los impuestos.",
                                                                             "cerrar las aduanas."], "0.5")
    h += OM(4, "La cascarilla era un producto de exportación:", ["minero.",
                                                                 "de las islas guaneras.",
                                                                 "de las jabonerías.",
                                                                 "andino usado por la farmacia europea."], "0.5")
    h += OM(5, "El caudillismo se tradujo en:", ["gastos militares y revoluciones constantes.",
                                                 "presupuestos estables.",
                                                 "crecimiento industrial rápido.",
                                                 "monedas únicas desde 1821."], "0.5")
    h += OM(6, "La libertad de comercio se implementó porque:", ["España lo ordenó.",
                                                                 "el monopolio terminó con la Independencia.",
                                                                 "Potosí lo exigía.",
                                                                 "el guano estaba agotado."], "0.5")
    h += OM(7, "En la economía piurana de mediados del siglo XIX destacaban:", ["las minas de mercurio.",
                                                                                "los hatos, las jabonerías y el algodón de los valles.",
                                                                                "los obrajes textiles.",
                                                                                "el galeón de Manila."], "0.5")
    h += OM(8, "La abolición de la esclavitud (1854) fue posible porque:", ["Potosí financió la compra de los esclavos.",
                                                                            "España pagó la indemnización.",
                                                                            "no había esclavos en el Perú.",
                                                                            "la renta del guano permitió compensar a los dueños."], "0.5")
    h += VF(9, "San Martín abolió la contribución de indígenas en 1821 y, ante la caja vacía, se restauró en 1826.")
    h += VF(10, "El sol se adoptó como moneda nacional en 1821, al nacer la República.")
    h += VF(11, "Piura declaró su independencia antes de la proclamación general del Perú.")
    h += VF(12, "La Independencia terminó de inmediato con los problemas fiscales del Estado.")
    h += AP(13, "Completa: La ____________________ externa es la deuda contratada con prestamistas de otros países, como el préstamo de 1822.", "1")
    h += AP(14, "Completa: El ____________________ es la moneda nacional adoptada en 1863 con sistema decimal.", "1")
    rel = rel_tabla([
        ("Deuda externa", "A. Préstamo londinense de 1822."),
        ("Cascarilla", "B. Producto andino de exportación previo al guano."),
        ("Aduanas", "C. Ingreso por el comercio exterior."),
        ("Caudillismo", "D. Gastos militares e inestabilidad."),
        ("Paita", "E. Puerto de Piura en la vida exportadora."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Fuente</th><th>Período</th><th>Característica</th></tr>\n'
              '        <tr><td>Quinto real</td><td>Virreinato</td><td>20 % de la plata extraída</td></tr>'
              '<tr><td>Aduanas</td><td>República temprana</td><td>Gravamen del comercio libre</td></tr>'
              '<tr><td>Contribución de indígenas</td><td>Restaurada en 1826</td><td>Antiguo tributo con otro nombre</td></tr>'
              '<tr><td>Guano</td><td>Desde 1841</td><td>Renta de exportación al exterior</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de fuentes de ingresos por período y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué fuente pertenecía al Virreinato? (0.5) (b) ¿Cuál se restauró en 1826? (0.5) (c) Explica el cambio del quinto real a las aduanas como cambio de reglas económicas. (1)</p>\n')
    h += AP(17, "Un Estado recauda 300 000 pesos de aduanas y 200 000 de contribuciones, y gasta 600 000 en el año. (a) Calcula el déficit. (1) (b) Exprésalo como porcentaje del gasto. (1) (c) ¿Qué opciones razonables tiene el Estado frente a ese déficit? (1)", "3")
    h += AP(18, "Caso: un comerciante piurano de 1845 decide enviar cueros y jabón desde Paita al mercado nacional con la nueva libertad de comercio. Identifica la oportunidad económica, evalúa los riesgos de la época y entrega una conclusión razonada.", "3")
    h += AP(19, "¿Por qué la libertad de comercio no trajo de inmediato riqueza a la caja del Estado?", "1")
    h += AP(20, "¿Qué relación hay entre inestabilidad política y débil recaudación fiscal?", "1")
    return h

SOL_B = [
    ("B", "Terminó el monopolio: los puertos se abrieron a cualquier nación."),
    ("B", "La exportación comercial del guano arrancó hacia 1841."),
    ("A", "Consolidar es ordenar y unificar las deudas del Estado (1849)."),
    ("D", "La cascarilla era corteza andina demandada por la farmacia europea."),
    ("A", "El caudillismo significaba gastos imprevistos y revoluciones permanentes."),
    ("C", "La Independencia acabó con el monopolio español."),
    ("C", "Hatos de cabras, jabonerías de algarrobo y algodón en los valles."),
    ("D", "La renta del guano permitió compensar a los dueños con bonos."),
    ("V", "Abolida en 1821 y restaurada en 1826 ante la falta de ingresos."),
    ("F", "Se adoptó en 1863. Corrección: en 1821 el país circulaba con monedas mezcladas de varios orígenes."),
    ("V", "Piura declaró su independencia el 4 de enero de 1821, antes de la proclamación de San Martín."),
    ("F", "La caja nació vacía. Corrección: la Independencia cambió las reglas, pero el Estado siguió pobre fiscalmente y endeudándose."),
    ("deuda", "La deuda externa compromete ingresos futuros con prestamistas del exterior."),
    ("sol", "Moneda nacional de 1863, con sistema decimal."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Deuda externa (A), cascarilla (B), aduanas (C), caudillismo (D), Paita (E)."),
    ("(a) el quinto real; (b) la contribución de indígenas; (c) del impuesto sobre la plata colonial al gravamen del comercio libre", "(a) El quinto real era colonial. (b) La contribución de indígenas, restaurada en 1826. (c) El Virreinato gravaba la plata que extraía para España; la república, sin minería fuerte, grava el comercio que ahora es libre: cambia la fuente y la lógica fiscal."),
    ("Respuesta esperada", "(a) Déficit = 600 000 − (300 000 + 200 000) = 100 000 pesos. (b) 100 000 ÷ 600 000 ≈ 16.7 % del gasto. (c) Opciones razonables: ampliar la base de ingresos (comercio, nuevas rentas), recortar gastos evitables o endeudarse con cuidado, sabiendo que traslada el problema al futuro."),
    ("Respuesta esperada", "Oportunidad: puertos abiertos y demanda nacional de cueros y jabón. Riesgos: caminos y transporte frágiles, inestabilidad política de la época, pagos inciertos. Conclusión razonada: la libertad de comercio abre el mercado, pero el negocio real depende de costos de transporte y estabilidad; el comerciante que administra esos riesgos puede prosperar."),
    ("Respuesta esperada", "Porque la recaudación depende de la producción y de la riqueza real, no de las reglas: la minería seguía débil, la población pobre y el Estado debía gastar en guerra y deudas."),
    ("Respuesta esperada", "Con gobiernos que cambian por la fuerza, los presupuestos no se cumplen, los impuestos cambian de nombre y la inversión se frena: sin producción estable no hay base para recaudar."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 04 (3.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "El Estado peruano nació en 1821:", ["con la caja llena gracias a Potosí.",
                                                    "endeudado y sin una minería fuerte.",
                                                    "con el monopolio español intacto.",
                                                    "sin población ni territorio."], "0.5")
    h += OM(2, "El gasto militar del caudillismo:", ["ahorraba presupuesto.",
                                                     "drenaba la caja fiscal e impedía inversiones estables.",
                                                     "aumentaba la producción de plata.",
                                                     "estabilizaba la moneda."], "0.5")
    h += OM(3, "La contribución de indígenas fue abolida por San Martín en:", ["1819.",
                                                                               "1826.",
                                                                               "1841.",
                                                                               "1821."], "0.5")
    h += OM(4, "La primera línea ferroviaria del Perú (Lima-Callao, 1851) se financió:", ["con el quinto real colonial.",
                                                                                          "con tributos indígenas.",
                                                                                          "con la renta del guano.",
                                                                                          "con el galeón de Manila."], "0.5")
    h += OM(5, "La adopción del sol (1863) buscaba:", ["multiplicar las monedas en circulación.",
                                                       "ordenar la circulación monetaria con un sistema decimal.",
                                                       "reinstaurar el quinto real.",
                                                       "cerrar los puertos."], "0.5")
    h += OM(6, "La agricultura piurana creció a mediados del siglo XIX por la demanda de:", ["algodón para las fábricas textiles.",
                                                                                             "mercurio.",
                                                                                             "especias orientales.",
                                                                                             "cobres de Potosí."], "0.5")
    h += OM(7, "El 4 de enero de 1821 en Piura se declaró:", ["la guerra contra el comercio libre.",
                                                              "el restablecimiento del monopolio.",
                                                              "la independencia.",
                                                              "la Restauración española."], "0.5")
    h += OM(8, "La renta del guano pasó a ser la fuente principal del Estado hacia:", ["1821.",
                                                                                       "1863.",
                                                                                       "1879.",
                                                                                       "a partir de 1841."], "0.5")
    h += VF(9, "La renta del guano financió la consolidación de la deuda interna y los primeros ferrocarriles.")
    h += VF(10, "El préstamo de 1822 fue la única deuda externa que el Perú contrató en toda su historia.")
    h += VF(11, "Piura declaró su independencia el 4 de enero de 1821, antes de la proclamación de San Martín.")
    h += VF(12, "Los hatos de Piura producían telas para las fábricas europeas.")
    h += AP(13, "Completa: La ____________________ directa gravaba las rentas y propiedades declaradas por los propietarios.", "1")
    h += AP(14, "Completa: La batalla de ____________________ consolidó la Independencia el 9 de diciembre de 1824.", "1")
    rel = rel_tabla([
        ("Sol", "A. Moneda nacional desde 1863."),
        ("Contribución de indígenas", "B. Tributo restaurado en 1826."),
        ("Libertad de comercio", "C. Puertos abiertos tras 1821."),
        ("Ayacucho", "D. Victoria decisiva de 1824."),
        ("Hato", "E. Explotación de ganado menor en Piura."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Decisión</th><th>Año</th><th>Efecto económico</th></tr>\n'
              '        <tr><td>Proclamación de la Independencia</td><td>1821</td><td>Fin del monopolio comercial</td></tr>'
              '<tr><td>Préstamo de Londres</td><td>1822</td><td>Primera deuda externa</td></tr>'
              '<tr><td>Restauración de la contribución</td><td>1826</td><td>Ingreso forzado ante caja vacía</td></tr>'
              '<tr><td>Adopción del sol</td><td>1863</td><td>Orden monetario decimal</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de decisiones y efectos y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué decisión buscó ingresos ante la caja vacía? (0.5) (b) ¿Qué decisión ordenó la moneda? (0.5) (c) Explica por qué la secuencia 1821-1863 muestra un Estado aprendiendo a financiarse. (1)</p>\n')
    h += AP(17, "El Estado debe pagar 300 000 libras anuales por su deuda y recauda 750 000 pesos de aduanas; cada libra equivale a 5 pesos. (a) ¿Cuánto vale la deuda anual en pesos? (1) (b) ¿Qué porcentaje de la recaudación ocupa? (1) (c) ¿Qué conclusiones sacas sobre la sostenibilidad de la deuda? (1)", "3")
    h += AP(18, "Caso: un gobierno de mediados del siglo XIX recibe por primera vez una renta grande (el guano) y debe decidir entre gastarla toda en sueldos y fiestas o invertirla en ferrocarriles, escuelas y ordenamiento de deudas. Identifica el problema, evalúa las dos alternativas y entrega una conclusión razonada.", "3")
    h += AP(19, "¿Por qué restaurar el tributo indígena en 1826 contradecía el espíritu de la Independencia?", "1")
    h += AP(20, "¿Qué papel cumplió Piura en la primera economía republicana del Perú?", "1")
    return h

SOL_C = [
    ("B", "Minería agotada, deudas y gastos de guerra: la caja nació vacía."),
    ("B", "Cada revolución drenaba recursos e impedía inversiones estables."),
    ("D", "San Martín abolió la contribución de indígenas en 1821."),
    ("C", "Los primeros ferrocarriles se financiaron con la renta del guano."),
    ("A", "El sol ordenó la moneda con sistema decimal en 1863."),
    ("A", "La demanda de algodón para textiles creció a mediados del siglo XIX."),
    ("C", "Piura declaró su independencia el 4 de enero de 1821."),
    ("D", "Desde 1841 el guano se volvió la gran renta pública."),
    ("V", "El ordenamiento de Castilla y los ferrocarriles se apoyaron en la renta guanera."),
    ("F", "Hubo deudas posteriores. Corrección: la de 1822 fue la primera, no la única; el endeudamiento se repitió a lo largo de la historia."),
    ("V", "Una de las primeras declaraciones del país, meses antes de San Martín."),
    ("F", "Los hatos daban cueros. Corrección: las telas no eran producto del ganado menor piurano."),
    ("contribución", "Gravaba las rentas y propiedades declaradas."),
    ("Ayacucho", "Victoria decisiva de 1824."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Sol (A), contribución de indígenas (B), libertad de comercio (C), Ayacucho (D), hato (E)."),
    ("(a) la restauración de la contribución (1826); (b) la adopción del sol (1863); (c) el Estado prueba opciones y corrige", "(a) Restaurar la contribución en 1826. (b) Adoptar el sol en 1863. (c) El Estado pasa de improvisar ingresos (deuda, tributos restaurados) a ordenar reglas (consolidación, moneda): cuatro décadas de ensayo y corrección."),
    ("Respuesta esperada", "(a) 300 000 × 5 = 1 500 000 pesos. (b) 1 500 000 ÷ 750 000 = 200 % de la recaudación. (c) La deuda anual duplica lo recaudado: no es sostenible sin nuevas rentas o refinanciación; explica la búsqueda del guano."),
    ("Respuesta esperada", "Problema: la renta nueva es única y perecible. Gastarla en consumo: ganancia inmediata, nada dura. Invertirla en infraestructura, educación y orden de deudas: beneficios que permanecen. Conclusión razonada: la historia mostró que se gastó en consumo y al agotarse el guano el país quedó endeudado; la alternativa prudente era invertir y ahorrar parte."),
    ("Respuesta esperada", "Porque prometía terminar con las cargas coloniales y, por necesidad fiscal, volvió a cobrarles a los mismos pueblos que la Independencia debía aliviar."),
    ("Respuesta esperada", "Fue protagonista política (declaración de 1821) y aportó economía real: cueros, jabón y algodón para los mercados, y el puerto de Paita reactivado por el comercio libre."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 04 (3.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: la economía de la república temprana.</strong> La caja vacía, la deuda y el caudillismo forman el lado de los problemas; las aduanas, las contribuciones, el ordenamiento de Castilla y el guano son el lado de las respuestas. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m04c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="250" y="14" width="280" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="36" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">REPÚBLICA TEMPRANA</text>
        <text x="390" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">1821-1863 · Estado con caja vacía</text>
        <line x1="390" y1="58" x2="390" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m04c)"/>
        <rect x="250" y="94" width="280" height="44" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="390" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#7a1e1e">INDEPENDENCIA: CAMBIO DE REGLAS</text>
        <text x="390" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">fin del monopolio · puertos abiertos · gastos de guerra</text>
        <line x1="250" y1="138" x2="170" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m04c)"/>
        <line x1="530" y1="138" x2="610" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m04c)"/>
        <rect x="40" y="178" width="300" height="120" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="190" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">PROBLEMAS</text>
        <text x="190" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Deuda externa (1822)</text>
        <text x="190" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Desorden monetario</text>
        <text x="190" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Caudillismo e inestabilidad</text>
        <text x="190" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">caja vacía · inversión asustada</text>
        <rect x="440" y="178" width="300" height="120" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="590" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">RESPUESTAS</text>
        <text x="590" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Aduanas y contribuciones</text>
        <text x="590" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Castilla: consolidación 1849 · abolición 1854</text>
        <text x="590" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Sol, moneda nacional (1863)</text>
        <text x="590" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">renta nueva: el guano desde 1841</text>
        <line x1="190" y1="298" x2="330" y2="338" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m04c)"/>
        <line x1="590" y1="298" x2="450" y2="338" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m04c)"/>
        <rect x="220" y="340" width="340" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="360" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">CAMINO AL TEMA 6</text>
        <text x="390" y="376" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Piura: independencia 1821 · hatos, jabonerías y Paita</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La caja del Estado temprano, dibujada paso a paso.</strong> Cómo dibujarla en la pizarra: (1) trazar una barra de ingresos y dividirla en aduanas y contribuciones; (2) marcar el bloque de gastos (guerra, deudas, sueldos); (3) mostrar el hueco (déficit) y rotular «se cubre con deuda → costos futuros»; (4) repetir con una renta nueva (guano) y comparar. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Caja del Estado para la pizarra">
        <defs>
          <marker id="m04d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="290" x2="655" y2="290" stroke="#20242c" stroke-width="1.6" marker-end="url(#m04d)"/>
        <line x1="70" y1="290" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m04d)"/>
        <text x="86" y="62" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: ingresos del año (ejemplo: aduanas 400 + contribuciones 250 = 650)</text>
        <rect x="150" y="150" width="160" height="140" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="230" y="170" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#1f3a5f">INGRESOS 650</text>
        <text x="230" y="188" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">aduanas + contribuciones</text>
        <rect x="330" y="110" width="160" height="180" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="410" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#7a1e1e">GASTOS 800</text>
        <text x="410" y="148" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">guerra · deuda · sueldos</text>
        <rect x="510" y="150" width="110" height="140" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.4" stroke-dasharray="4,3"/>
        <text x="565" y="140" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">paso 3: hueco 150</text>
        <text x="565" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#8a5a13">se cubre con deuda</text>
        <text x="565" y="176" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9" fill="#8a5a13">→ costos futuros</text>
        <rect x="60" y="268" width="580" height="30" rx="6" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.4"/>
        <text x="76" y="288" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">Leer en voz alta: «cuando el gasto supera al ingreso, alguien lo paga hoy con deuda o lo pagará mañana».</text>
        <text x="80" y="326" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Con qué caja nació el Perú como país independiente?"<br>'
         '☐ Conectar: del Virreinato con plata decreciente al Estado nuevo sin riqueza fiscal.<br>'
         '☐ Anunciar el tema: Independencia, deuda, caudillismo y primeros órdenes.'),
        ("Bloque 1<br>(12 min)",
         '☐ Fechas clave: proclamación 1821 (San Martín) y Ayacucho 1824.<br>'
         '☐ Cambio de reglas: fin del monopolio, puertos abiertos, fin del quinto real.<br>'
         '☐ La caja vacía: minería agotada y gastos de guerra.'),
        ("Bloque 2<br>(13 min)",
         '☐ Deuda de 1822: 1 200 000 libras pactadas, entrada parcial; dibujar la Figura 2.<br>'
         '☐ Contribuciones: abolición 1821 y restauración 1826 (advertencia explícita).<br>'
         '☐ Desorden monetario y su salida: el sol en 1863.'),
        ("Bloque 3<br>(12 min)",
         '☐ Caudillismo: revoluciones, gastos militares e inversión asustada.<br>'
         '☐ Tabla comparativa en la pizarra: Virreinato frente a república temprana.<br>'
         '☐ Ejercicio rápido: clasificar cargas fiscales en coloniales y republicanas.'),
        ("Bloque 4<br>(9 min)",
         '☐ Castilla: consolidación 1849 y abolición 1854 financiadas por el guano.<br>'
         '☐ Piura: declaración del 4 de enero de 1821, hatos, jabonerías y Paita.<br>'
         '☐ Resolver dudas sobre el cálculo del déficit (Figura 2).'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Fechas económicas clave (versión corta)",
         ["Año", "Hecho", "Significado económico"],
         [16, 40, 44],
         [
             ("1821", "Proclamación de la Independencia", "Fin del monopolio; caja vacía"),
             ("1822", "Préstamo de Londres", "Primera deuda externa"),
             ("1849", "Consolidación de la deuda interna", "Ordenamiento fiscal de Castilla"),
             ("1863", "Adopción del sol", "Moneda nacional con sistema decimal"),
         ]),
        ("Tabla 3. Ingresos del Estado temprano (versión corta)",
         ["Fuente", "Sobre qué recaía"],
         [40, 60],
         [
             ("Aduanas", "El comercio exterior libre"),
             ("Contribución directa", "Rentas y propiedades declaradas"),
             ("Contribución de indígenas", "Pago anual restaurado en 1826"),
             ("Guano (desde 1841)", "Venta al exterior del abono de islas"),
         ]),
        ("Tabla 4. Virreinato y república (versión corta)",
         ["Criterio", "Virreinato", "República temprana"],
         [20, 40, 40],
         [
             ("Meta", "Extraer plata para España", "Sostener al Estado propio"),
             ("Comercio", "Monopolio de puertos", "Libertad de comercio"),
             ("Moneda", "Peso de a ocho", "Monedas mezcladas; sol desde 1863"),
         ]),
        ("Tabla 5. Piura republicana (versión corta)",
         ["Aspecto", "Dato de estudio"],
         [40, 60],
         [
             ("Independencia", "Declarada el 4 de enero de 1821"),
             ("Producción", "Hatos de cabras y jabonerías de algarrobo"),
             ("Valles", "Algodón en crecimiento"),
             ("Puerto", "Paita reactivado con el comercio libre"),
         ]),
    ]
    errores = [
        "Creer que la Independencia trajo riqueza inmediata: la caja fiscal nació vacía.",
        "Confundir la proclamación (28 de julio de 1821) con la consolidación en Ayacucho (1824).",
        "Olvidar que la contribución de indígenas, abolida en 1821, volvió en 1826.",
        "Pensar que el préstamo de 1822 resolvió el problema fiscal: lo trasladó al futuro.",
        "Desconocer que Piura declaró su independencia el 4 de enero de 1821.",
    ]
    preguntas = [
        "¿Qué diferencias hay entre cambiar las reglas económicas y construir la riqueza fiscal?",
        "¿Por qué la inestabilidad política desalienta la inversión privada?",
        "¿Qué hace prudente (o imprudente) un préstamo público?",
    ]
    cotejo = [
        "Explicar los costos económicos de la Independencia con ejemplos.",
        "Distinguir deuda externa, aduanas y contribuciones con casos.",
        "Relacionar el caudillismo con la debilidad de la recaudación.",
        "Calcular déficit y porcentajes de recaudación con cifras dadas.",
        "Ubicar la huella republicana de Piura (1821, hatos, jabonerías, Paita).",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: partir de la caja superior (cambio de reglas) y abrir hacia problemas y respuestas, preguntando en cada rama quién paga y quién gana. Encerrar «la caja vacía: cambiar reglas no es crear riqueza» en un recuadro doble: es la confusión más frecuente del tema.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que calcule el hueco (800 − 650) antes de dibujar la caja del déficit, y luego repetir el gráfico suponiendo la renta del guano. Cerrar preguntando qué decisiones públicas actuales repiten la lógica de deuda e inversión.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
