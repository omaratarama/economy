#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 06 de 3.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_3ro06 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (presupuesto y renta)", "3"),
    ("Análisis de caso (renta única frente a diversificación)", "3"),
    ("Razonamiento (rentas naturales)", "1"),
    ("Razonamiento (ciclos exportadores)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 06 (3.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "El guano peruano es:", ["un mineral de cobre.",
                                        "el excremento de las aves guaneras usado como abono.",
                                        "una tela de exportación.",
                                        "una moneda colonial."], "0.5")
    h += OM(2, "La exportación comercial del guano comenzó hacia:", ["1821.",
                                                                    "1863.",
                                                                    "1841.",
                                                                    "1879."], "0.5")
    h += OM(3, "El guano se vendía principalmente a:", ["la agricultura europea.",
                                                        "las fábricas de autos.",
                                                        "los galeones de Manila.",
                                                        "los obrajes coloniales."], "0.5")
    h += OM(4, "Las islas Chincha están frente a la costa de:", ["Piura.",
                                                                 "Arequipa.",
                                                                 "Trujillo.",
                                                                 "Pisco (Ica)."], "0.5")
    h += OM(5, "La renta del guano ingresaba al Estado como:", ["tributo de los campesinos.",
                                                                "quinto minero.",
                                                                "diezmo eclesiástico.",
                                                                "ingreso por la venta al exterior."], "0.5")
    h += OM(6, "La consolidación de la deuda interna (1849) fue obra de:", ["San Martín.",
                                                                           "Bolívar.",
                                                                           "Ramón Castilla.",
                                                                           "Nicolás de Piérola."], "0.5")
    h += OM(7, "La abolición de la esclavitud (1854) se pagó:", ["con oro de Potosí.",
                                                                 "con bonos compensatorios financiados por la renta guanera.",
                                                                 "con préstamos de España.",
                                                                 "con el galeón de Manila."], "0.5")
    h += OM(8, "El primer ferrocarril del Perú (1851) unió:", ["Lima y el Callao.",
                                                               "Piura y Paita.",
                                                               "Cusco y Puno.",
                                                               "Arequipa y Mollendo."], "0.5")
    h += VF(9, "En muchos años del auge, el guano aportó más de la mitad de los ingresos fiscales del Estado.")
    h += VF(10, "El Estado ahorró toda la renta del guano en un fondo para el futuro.")
    h += VF(11, "La ocupación española de las Chinchas (1864) mostró el valor estratégico del guano.")
    h += VF(12, "El guano se vendía transformado en productos químicos fabricados en el Perú.")
    h += AP(13, "Completa: Las casas ____________________ vendían el guano en el exterior a cambio de una comisión.", "1")
    h += AP(14, "Completa: La ____________________ de la esclavitud (1854) compensó a los dueños con bonos.", "1")
    rel = rel_tabla([
        ("Guano", "A. Abono natural exportado."),
        ("Chincha", "B. Islas guaneras del sur."),
        ("Castilla", "C. Consolidación de deudas y abolición."),
        ("Lima-Callao", "D. Ferrocarril de 1851."),
        ("Foca", "E. Isla guanera frente a Paita."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Uso de la renta</th><th>Año</th><th>Qué buscaba</th><th>Resultado</th></tr>\n'
              '        <tr><td>Consolidación de la deuda interna</td><td>1849</td><td>Ordenar las deudas</td><td>Finanzas más claras</td></tr>'
              '<tr><td>Ferrocarril Lima-Callao</td><td>1851</td><td>Abaratar el transporte</td><td>Primera línea del Perú</td></tr>'
              '<tr><td>Abolición de la esclavitud</td><td>1854</td><td>Libertad con bonos a los dueños</td><td>Reforma con costo fiscal</td></tr>'
              '<tr><td>Gasto corriente y deuda</td><td>años de auge</td><td>Sostener sueldos</td><td>Poca industria; deuda final</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de usos de la renta del guano y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué uso ordenó las deudas internas? (0.5) (b) ¿Qué uso dejó infraestructura? (0.5) (c) Explica por qué el resultado depende del destino del gasto. (1)</p>\n')
    h += AP(17, "En un año de auge, el Estado recibe 2 000 000 de pesos por el guano y los gasta así: 800 000 en deuda, 600 000 en sueldos, 400 000 en ferrocarriles y 200 000 en educación. (a) Calcula el total gastado. (1) (b) ¿Qué porcentaje fue a infraestructura y educación? (1) (c) ¿Qué porcentaje no quedó como obra duradera? (1)", "3")
    h += AP(18, "Caso: el país con una sola renta (el guano) decide entre crear un fondo de ahorro para el futuro o gastarla toda en el presente. Identifica el problema económico, evalúa las dos alternativas y entrega una conclusión razonada.", "3")
    h += AP(19, "Explica en dos pasos por qué una renta volátil exige un presupuesto prudente.", "1")
    h += AP(20, "¿Qué papel jugaron las islas frente a la costa piurana en el ciclo guanero?", "1")
    return h

SOL_A = [
    ("B", "El guano es el excremento acumulado de las aves marinas: abono natural extraordinario."),
    ("C", "La exportación comercial a gran escala arrancó hacia 1841."),
    ("A", "La agricultura europea intensiva era la gran compradora del abono."),
    ("D", "Las Chinchas están frente a Pisco (Ica); la isla Foca sí está frente a Paita."),
    ("D", "La renta venía de la venta al exterior, no de impuestos internos."),
    ("C", "Castilla ordenó en 1849 la consolidación de la deuda interna."),
    ("B", "Los dueños fueron compensados con bonos pagados con la renta guanera."),
    ("A", "Lima-Callao, 1851: la primera línea ferroviaria del Perú."),
    ("V", "En muchos años del auge, el guano superó la mitad del presupuesto nacional."),
    ("F", "Se gastó en presente. Corrección: no existió un fondo que guardara toda la renta; al final del ciclo quedó deuda."),
    ("V", "Una escuadra española tomó las islas: el guano valía lo que valía un territorio."),
    ("F", "Salía sin transformar. Corrección: el guano se cargaba directo de las islas hacia los mercados."),
    ("consignatarias", "Intermediarias del circuito: carga y venta a cambio de comisión."),
    ("abolición", "Decreto de 1854 de Ramón Castilla."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Guano (A), Chincha (B), Castilla (C), Lima-Callao (D), Foca (E)."),
    ("(a) la consolidación de la deuda interna; (b) el ferrocarril Lima-Callao; (c) cada destino deja herencias distintas", "(a) La consolidación de 1849. (b) El ferrocarril de 1851. (c) El gasto en deuda y orden deja instituciones; la inversión deja infraestructura; el gasto corriente no deja obra: el mismo peso de renta produce herencias distintas según su destino."),
    ("Respuesta esperada", "(a) Total = 800 000 + 600 000 + 400 000 + 200 000 = 2 000 000 pesos. (b) (400 000 + 200 000) ÷ 2 000 000 = 30 %. (c) El 70 % restante fue a deuda y sueldos: gasto que no queda como obra duradera."),
    ("Respuesta esperada", "Problema: renta única, finita y volátil. Ahorrarla en un fondo: protege el futuro, exige disciplina y cuesta hoy. Gastarla toda: beneficios inmediatos, cero cuando el ciclo termine. Conclusión razonada: la opción prudente combina gasto productivo y ahorro; el Perú real eligió sobre todo el gasto y terminó endeudado."),
    ("Respuesta esperada", "Primero: el precio del producto puede caer de un año al otro. Segundo: el gasto fijo del Estado no baja igual, así que la renta que se presupone al alza deja déficit cuando cae; por eso los auges deben ahorrarse."),
    ("Respuesta esperada", "La isla Foca, frente a Paita, participó del circuito guanero del norte: embarques de abono hacia los mercados externos y actividad exportadora para el puerto piurano."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 06 (3.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "El guano servía para:", ["abonar cultivos en Europa.",
                                         "fabricar telas.",
                                         "acuñar monedas.",
                                         "construir ferrocarriles."], "0.5")
    h += OM(2, "El modelo exportador primario significa:", ["vender materias primas sin transformar.",
                                                            "importar abono para la costa.",
                                                            "producir autos para el mundo.",
                                                            "prohibir el comercio."], "0.5")
    h += OM(3, "Los consignatarios eran:", ["mineros de Potosí.",
                                            "curacas del Tahuantinsuyo.",
                                            "obreros textiles.",
                                            "casas comerciales que vendían el guano a cambio de comisión."], "0.5")
    h += OM(4, "El fin del auge del guano se vinculó con:", ["el salitre y los abonos químicos competidores.",
                                                             "la falta de barcos.",
                                                             "el cierre de Lima.",
                                                             "el galeón de Manila."], "0.5")
    h += OM(5, "La Guerra del Pacífico (1879) encontró al Estado:", ["rico y diversificado.",
                                                                     "endeudado y dependiente de un producto.",
                                                                     "con la renta del guano plena.",
                                                                     "ya industrializado."], "0.5")
    h += OM(6, "En Piura, el boom algodonero (1861-1865) se debe a:", ["la Guerra de Secesión de Estados Unidos.",
                                                                       "la guerra con España.",
                                                                       "el galeón de Manila.",
                                                                       "las reformas borbónicas."], "0.5")
    h += OM(7, "La isla Foca frente a Paita:", ["acuñó monedas para Lima.",
                                                "produjo telas finas.",
                                                "fue parte del circuito guanero de la costa piurana.",
                                                "fue capital del Virreinato."], "0.5")
    h += OM(8, "La lección de la renta del guano es:", ["las rentas naturales bastan para desarrollarse.",
                                                        "el comercio debe prohibirse.",
                                                        "la minería es siempre negativa.",
                                                        "las rentas exigen ahorrar y diversificar."], "0.5")
    h += VF(9, "La renta del guano financió la abolición de la esclavitud con compensación a los dueños.")
    h += VF(10, "El ferrocarril Lima-Callao se inauguró en 1879, al inicio de la Guerra del Pacífico.")
    h += VF(11, "La agricultura europea demandaba abonos naturales en el siglo XIX.")
    h += VF(12, "El guano peruano se exportaba después de procesarlo en fábricas peruanas.")
    h += AP(13, "Completa: La ____________________ internacional de materias primas expone el presupuesto a los cambios de precios.", "1")
    h += AP(14, "Completa: La ____________________ de la deuda interna unificó las deudas del Estado en 1849.", "1")
    rel = rel_tabla([
        ("Abolición", "A. Reforma social de 1854."),
        ("Consolidación", "B. Orden fiscal de 1849."),
        ("Salitre", "C. Competidor del guano."),
        ("Algodón piurano", "D. Boom de 1861-1865."),
        ("Consignatarias", "E. Vendedoras del guano en el exterior."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Año del ciclo</th><th>Precio del guano</th><th>Ingreso del Estado</th><th>Presupuesto</th></tr>\n'
              '        <tr><td>Año de auge</td><td>Alto</td><td>Alto</td><td>Holgado</td></tr>'
              '<tr><td>Año medio</td><td>Medio</td><td>Medio</td><td>Ajustado</td></tr>'
              '<tr><td>Año de caída</td><td>Bajo</td><td>Bajo</td><td>Déficit</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla del ciclo de la renta y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué ocurre con el presupuesto cuando el precio cae? (0.5) (b) ¿Qué significa renta volátil? (0.5) (c) ¿Qué política prudente sugiere el ciclo? (1)</p>\n')
    h += AP(17, "El ingreso por guano cae de 2 000 000 a 1 200 000 pesos y el gasto fijo del Estado es de 1 500 000. (a) Calcula el balance en el año de auge. (1) (b) El balance en el año de caída. (1) (c) El porcentaje de caída del ingreso y su implicancia. (1)", "3")
    h += AP(18, "Caso: un gobernador piurano recibe una renta moderada de las islas guaneras y decide entre invertirla en jabonerías, valles y sombreros (diversificar) o remitirla toda a Lima como gasto corriente. Identifica el problema, evalúa las alternativas y concluye.", "3")
    h += AP(19, "¿Por qué el fin del guano dejó al Estado peruano endeudado?", "1")
    h += AP(20, "¿Por qué el boom del algodón piurano también fue un ciclo exportador vulnerable?", "1")
    return h

SOL_B = [
    ("A", "El guano era abono natural para la agricultura europea."),
    ("B", "Materia prima sin transformar sale; manufactura entra: la definición del modelo."),
    ("D", "Casas comerciales del circuito: carga y venta a cambio de comisión."),
    ("C", "El salitre y los abonos químicos competieron con el guano."),
    ("B", "En 1879 el Estado estaba endeudado y la renta había pasado al salitre."),
    ("A", "La Guerra de Secesión (1861-1865) elevó el precio mundial del algodón."),
    ("C", "La isla Foca participó del circuito guanero del norte."),
    ("D", "Ahorrar en los auges y diversificar: la regla que el ciclo enseñó."),
    ("V", "Bonos compensatorios pagados con la renta guanera (1854)."),
    ("F", "Fue en 1851. Corrección: Lima-Callao, primera línea del Perú, se inauguró en 1851, décadas antes de la guerra."),
    ("V", "La agricultura europea intensiva era la gran demanda del abono."),
    ("F", "Salía sin transformar. Corrección: el guano se cargaba directo de las islas; no había fábricas peruanas que lo procesaran."),
    ("demanda", "El precio y el volumen dependen del comprador externo."),
    ("consolidación", "Orden fiscal de Castilla, con la renta del auge."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Abolición (A), consolidación (B), salitre (C), algodón piurano (D), consignatarias (E)."),
    ("(a) aparece el déficit; (b) un ingreso que oscila con el precio de un producto; (c) ahorrar en los auges", "(a) Con el precio bajo, el ingreso cae y el gasto fijo no: déficit. (b) Renta volátil es la que sube y baja con el precio de un producto que el país no controla. (c) Ahorrar en los auges, mantener el gasto fijo moderado y diversificar."),
    ("Respuesta esperada", "(a) Auge: 2 000 000 − 1 500 000 = +500 000 (superávit). (b) Caída: 1 200 000 − 1 500 000 = −300 000 (déficit). (c) Caída = (2 000 000 − 1 200 000) ÷ 2 000 000 = 40 %; en un solo movimiento el Estado pasa de superávit a déficit: por eso los auges exigen fondo de ahorro."),
    ("Respuesta esperada", "Problema: renta pequeña y volátil con opciones de destino. Diversificar (jabonerías, valles, sombreros): crea empleos y reducen la dependencia, pero rinde a largo plazo. Remitirla toda: gasto inmediato sin estructura local. Conclusión razonada: la parte que se invierte localmente multiplica la economía regional; la que solo pasa, deja memoria de auge y nada más."),
    ("Respuesta esperada", "Porque el presupuesto se había acostumbrado a una renta que declinó: gasto fijo alto, ahorro ausente y deudas comprometidas sobre ingresos que ya no llegaron."),
    ("Respuesta esperada", "Porque dependía del precio mundial (que cayó al terminar la Guerra de Secesión) y de un comprador externo: llegó con el mercado y se fue con él."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 06 (3.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "Las aves guaneras se alimentan de:", ["palomas urbanas.",
                                                      "la anchoveta y otros peces del mar frío.",
                                                      "maíz de los valles.",
                                                      "algas de los ríos."], "0.5")
    h += OM(2, "El Estado peruano del auge guanero:", ["dependió en gran parte de la renta del guano.",
                                                       "vivió sin ingresos.",
                                                       "prohibió la exportación.",
                                                       "cerró su presupuesto."], "0.5")
    h += OM(3, "La compensación a los dueños de esclavos se pagó con:", ["oro de Potosí.",
                                                                        "tributo indígena.",
                                                                        "bonos financiados por la renta guanera.",
                                                                        "monedas de cobre."], "0.5")
    h += OM(4, "El ferrocarril Lima-Callao (1851) fue:", ["la primera línea ferroviaria del Perú.",
                                                          "una línea minera de Potosí.",
                                                          "un canal fluvial.",
                                                          "una carretera piurana."], "0.5")
    h += OM(5, "El guano declinó hacia:", ["1821.",
                                           "1863.",
                                           "1908.",
                                           "fines de la década de 1870."], "0.5")
    h += OM(6, "La ocupación de las Chinchas (1864) la realizó:", ["Chile.",
                                                                   "España.",
                                                                   "Brasil.",
                                                                   "Estados Unidos."], "0.5")
    h += OM(7, "En Piura, además del algodón, destacaban:", ["autos y acero.",
                                                             "galeones.",
                                                             "sombreros de Catacaos y jabón de algarrobo.",
                                                             "coches eléctricos."], "0.5")
    h += OM(8, "La regla económica del ciclo guanero es:", ["gastar toda la renta hoy.",
                                                            "prohibir las exportaciones.",
                                                            "volver al trueque.",
                                                            "ahorrar en los auges y diversificar la economía."], "0.5")
    h += VF(9, "El guano era abono natural: su valor dependía de la demanda agrícola europea.")
    h += VF(10, "Las islas Chincha están frente a la costa de Piura.")
    h += VF(11, "El auge del guano mostró los riesgos de depender de un solo producto.")
    h += VF(12, "La renta del guano eliminó la deuda del Perú para siempre.")
    h += AP(13, "Completa: Los ____________________ guaneros trabajaban en las islas retirando el abono para su exportación.", "1")
    h += AP(14, "Completa: La ____________________ de las islas Chincha (1864) mostró el valor estratégico del guano.", "1")
    rel = rel_tabla([
        ("Anchoveta", "A. Alimento de las aves guaneras."),
        ("Bonos", "B. Compensación a los dueños de esclavos."),
        ("1851", "C. Ferrocarril Lima-Callao."),
        ("1864", "D. Ocupación española de las Chinchas."),
        ("Diversificación", "E. Lección del ciclo guanero."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Fase del ciclo</th><th>Qué ocurre</th><th>Efecto fiscal</th></tr>\n'
              '        <tr><td>Descubrimiento del mercado</td><td>Demanda europea de abono</td><td>Ingresos extraordinarios</td></tr>'
              '<tr><td>Auge</td><td>Contratos y consignatarias</td><td>Presupuesto holgado</td></tr>'
              '<tr><td>Competencia y agotamiento</td><td>Salitre y abonos químicos</td><td>Caída de ingresos</td></tr>'
              '<tr><td>Crisis</td><td>Deuda y guerra</td><td>Quiebra fiscal</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla del ciclo de una renta exportadora y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿En qué fase los ingresos son extraordinarios? (0.5) (b) ¿Qué competidores aparecen en la tercera fase? (0.5) (c) Explica el ciclo completo y qué debía hacer el Estado en la fase de auge. (1)</p>\n')
    h += AP(17, "En 1860 el guano aporta 60 % de un presupuesto de 5 000 000 pesos; en 1875 aporta 30 % de un presupuesto de 4 000 000. (a) Calcula el monto del guano en 1860. (1) (b) El monto en 1875. (1) (c) ¿Qué revela la comparación sobre la dependencia? (1)", "3")
    h += AP(18, "Caso: un gobierno decide entre guardar la renta del guano en un fondo de ahorro para las generaciones futuras o comprometerla en gastos de cada año. Identifica el problema económico, evalúa las dos alternativas y concluye qué fue lo que realmente ocurrió en el Perú del guano.", "3")
    h += AP(19, "¿Por qué se dice que el guano fue una renta y no un desarrollo?", "1")
    h += AP(20, "¿Qué aporta el caso piurano (isla Foca, algodón, Catacaos) a la lectura del modelo exportador?", "1")
    return h

SOL_C = [
    ("B", "Las aves guaneras viven del mar frío peruano: anchoveta y otros peces."),
    ("A", "En muchos años del auge, el guano dominó los ingresos fiscales."),
    ("C", "Bonos pagados con la renta guanera (1854)."),
    ("A", "Lima-Callao, 1851: la primera línea ferroviaria del país."),
    ("D", "Hacia fines de los años 1870 el guano declinaba por agotamiento y competencia."),
    ("B", "Una escuadra española tomó las Chinchas en 1864; el conflicto terminó en 1866."),
    ("C", "Sombreros de Catacaos y jabón de algarrobo: complementos artesanales del modelo."),
    ("D", "Ahorrar en los auges y diversificar: la regla que el ciclo enseñó."),
    ("V", "Abono natural: su precio lo fijaba la demanda agrícola del exterior."),
    ("F", "Frente a Pisco (Ica). Corrección: la isla piurana del circuito era la Foca, frente a Paita."),
    ("V", "Monoproducto: cuando una sola renta domina el presupuesto, todo el Estado queda expuesto."),
    ("F", "Quedó deuda. Corrección: al terminar el ciclo, el Estado estaba endeudado; la renta no eliminó la deuda para siempre."),
    ("trabajadores", "La carga y el embarque del guano se hacían a mano en las islas."),
    ("ocupación", "Operación naval española de 1864; el combate del Callao fue en 1866."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Anchoveta (A), bonos (B), 1851 (C), 1864 (D), diversificación (E)."),
    ("(a) el descubrimiento del mercado y el auge; (b) el salitre y los abonos químicos; (c) ahorrar y diversificar durante el auge", "(a) Las fases iniciales: demanda europea e ingresos extraordinarios. (b) El salitre y los abonos químicos. (c) El ciclo sube, brilla y cae; en el auge el Estado debía ahorrar parte, invertir en infraestructura y educación y diversificar antes de la caída."),
    ("Respuesta esperada", "(a) 60 % de 5 000 000 = 3 000 000 pesos. (b) 30 % de 4 000 000 = 1 200 000 pesos. (c) El aporte del guano cae en monto (−60 %) y en proporción: la dependencia de un producto volátil se confirma en las dos lecturas."),
    ("Respuesta esperada", "Problema: renta finita que llega una vez y puede administrarse o quemarse. Fondo de ahorro: beneficios para el futuro, costo político presente. Comprometerla al gasto anual: bienestar inmediato, herencia de deuda. Conclusión razonada: en el Perú real predominó el gasto con algo de ordenamiento (1849, 1854, ferrocarriles); al agotarse el guano, quedó deuda y dependencia del salitre: el desenlace de 1879."),
    ("Respuesta esperada", "Porque fluyó de un recurso natural sin estructura productiva interna: cuando el ciclo terminó, lo único que quedó fue lo construido con la renta; la industria, la técnica y la diversificación quedaron pendientes."),
    ("Respuesta esperada", "Muestra las tres caras del modelo: la renta de la isla (guano), el boom agrícola por el mercado externo (algodón) y el seguro artesanal regional (Catacaos, jabón): rentas que llegan del mercado mundial, ciclos que se van y diversificación como defensa."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 06 (3.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: el auge del guano.</strong> El recurso natural genera renta; la renta entra al presupuesto y se gasta; los usos dejan herencias distintas; el riesgo del monoproducto cierra el circuito con la lección final. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m06c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="250" y="14" width="280" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="36" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">AUGE DEL GUANO</text>
        <text x="390" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">1841-1870 · renta del mar para el presupuesto</text>
        <line x1="390" y1="58" x2="390" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m06c)"/>
        <rect x="250" y="94" width="280" height="44" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="390" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#3c6e3c">ISLAS · CONSIGNATARIAS · EUROPA</text>
        <text x="390" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Chincha · Lobos · Foca (Paita) → abono exportado</text>
        <line x1="250" y1="138" x2="170" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m06c)"/>
        <line x1="530" y1="138" x2="610" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m06c)"/>
        <rect x="40" y="178" width="300" height="120" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="190" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">QUÉ FINANCIÓ</text>
        <text x="190" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Consolidación de deudas (1849)</text>
        <text x="190" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Abolición con bonos (1854)</text>
        <text x="190" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Ferrocarriles (Lima-Callao, 1851)</text>
        <text x="190" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">ordenamiento e infraestructura</text>
        <rect x="440" y="178" width="300" height="120" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="590" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">QUÉ APLAZÓ Y ARRIESGÓ</text>
        <text x="590" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Poca industria y poca técnica</text>
        <text x="590" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Monoproducto y volatilidad</text>
        <text x="590" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Chinchas 1864 · deuda final</text>
        <text x="590" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">renta gastada ≠ desarrollo</text>
        <line x1="190" y1="298" x2="330" y2="338" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m06c)"/>
        <line x1="590" y1="298" x2="450" y2="338" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m06c)"/>
        <rect x="220" y="340" width="340" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="360" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">LECCIÓN: AHORRAR Y DIVERSIFICAR</text>
        <text x="390" y="376" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Piura: isla Foca · boom del algodón 1861-1865 · Catacaos</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El presupuesto del auge, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) trazar la barra de ingresos y sombrear la porción del guano (ejemplo: 60 %); (2) trazar debajo la barra del año de caída y marcar el hueco frente al gasto fijo; (3) rotular «renta volátil → déficit sin fondo de ahorro»; (4) preguntar a la sección cuánto habría que ahorrar en el auge para cubrir la caída. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Presupuesto del auge para la pizarra">
        <defs>
          <marker id="m06d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="290" x2="655" y2="290" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06d)"/>
        <line x1="70" y1="290" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m06d)"/>
        <text x="86" y="62" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: año de auge (ingresos 5 000 · guano 3 000 = 60 %)</text>
        <rect x="150" y="130" width="170" height="160" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <rect x="150" y="130" width="170" height="96" fill="#cfe3cf" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="235" y="180" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#1f3a5f">guano 3 000</text>
        <text x="235" y="262" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">otras rentas 2 000</text>
        <rect x="390" y="196" width="170" height="94" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="475" y="188" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">paso 2: caída 3 200</text>
        <text x="475" y="232" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#7a1e1e">gasto fijo 4 000 (línea)</text>
        <line x1="390" y1="166" x2="560" y2="166" stroke="#7a1e1e" stroke-width="1.8" stroke-dasharray="5,3"/>
        <text x="500" y="104" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">paso 3: hueco → déficit</text>
        <text x="500" y="122" text-anchor="start" font-family="Segoe UI, Arial" font-size="9.5" fill="#8a5a13">sin fondo de ahorro</text>
        <rect x="60" y="300" width="580" height="28" rx="6" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.4"/>
        <text x="76" y="319" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">Leer en voz alta: «la renta del auge se gasta o se guarda: la historia del guano eligió gastarla».</text>
        <text x="80" y="336" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué hace un país cuando el mar le regala una fortuna?"<br>'
         '☐ Conectar: la Revolución Industrial demanda abonos; las islas peruanas los tienen.<br>'
         '☐ Anunciar el tema: circuito del guano, renta pública y lecciones del modelo exportador.'),
        ("Bloque 1<br>(12 min)",
         '☐ Qué es el guano: aves guaneras, anchoveta, islas (Chincha, Lobos, Foca).<br>'
         '☐ Exportación desde 1841: consignatarias y demanda europea.<br>'
         '☐ El concepto de renta: ingreso que no exige estructura productiva interna.'),
        ("Bloque 2<br>(13 min)",
         '☐ El guano en el presupuesto: más de la mitad de los ingresos en muchos años.<br>'
         '☐ Dibujar la Figura 2: auge frente a caída y el déficit sin fondo de ahorro.<br>'
         '☐ Ejercicio rápido: 60 % de 5 000 000 y 30 % de 4 000 000.'),
        ("Bloque 3<br>(12 min)",
         '☐ Qué financió la renta: consolidación 1849, abolición 1854, Lima-Callao 1851.<br>'
         '☐ Qué aplazó: industria, técnica y diversificación.<br>'
         '☐ Cuadro en la pizarra: renta frente a desarrollo.'),
        ("Bloque 4<br>(9 min)",
         '☐ Riesgos y final del ciclo: Chinchas 1864, salitre, agotamiento, deuda.<br>'
         '☐ Piura: isla Foca, boom del algodón 1861-1865, sombreros de Catacaos.<br>'
         '☐ Resolver dudas sobre volatilidad y fondo de ahorro.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. El circuito del guano (versión corta)",
         ["Eslabón", "Función"],
         [40, 60],
         [
             ("Islas guaneras", "Fuente natural del abono"),
             ("Consignatarias", "Carga y venta a cambio de comisión"),
             ("Europa agrícola", "Demanda que fija el precio"),
             ("Estado peruano", "Recibe la renta y decide su destino"),
         ]),
        ("Tabla 3. Usos de la renta (versión corta)",
         ["Uso", "Año", "Herencia"],
         [40, 16, 44],
         [
             ("Consolidación de deudas", "1849", "Orden fiscal"),
             ("Ferrocarril Lima-Callao", "1851", "Infraestructura"),
             ("Abolición con bonos", "1854", "Reforma social"),
             ("Gasto corriente", "auge", "Sin obra duradera"),
         ]),
        ("Tabla 4. Renta frente a desarrollo (versión corta)",
         ["Criterio", "Renta", "Desarrollo"],
         [30, 35, 35],
         [
             ("Origen", "Recurso natural", "Producción organizada"),
             ("Duración", "Ciclo finito", "Perdurable"),
             ("Resultado", "Oportunidad", "Meta a construir"),
         ]),
        ("Tabla 5. Piura en la era del guano (versión corta)",
         ["Aspecto", "Dato de estudio"],
         [40, 60],
         [
             ("Isla", "Foca, frente a Paita, en el circuito del norte"),
             ("Algodón", "Boom con la Guerra de Secesión (1861-1865)"),
             ("Artesanía", "Sombreros de Catacaos y jabón de algarrobo"),
             ("Lección", "Rentas que llegan del mercado y se van con él"),
         ]),
    ]
    errores = [
        "Confundir la renta del guano con un impuesto interno: venía de la venta al exterior.",
        "Creer que el guano se transformaba en el Perú: se cargaba directo de las islas.",
        "Olvidar que el Estado no ahorró la renta: al final del ciclo quedó deuda.",
        "Ubicar las Chinchas frente a Piura: están frente a Pisco; la isla piurana es la Foca.",
        "Pensar que renta garantiza desarrollo: sin ahorro y diversificación, el ciclo se cierra en deuda.",
    ]
    preguntas = [
        "¿Qué debía hacer el Estado en el auge para estar preparado para la caída?",
        "¿Por qué el destino del gasto decide la herencia de una renta?",
        "¿Qué rasgos del modelo guanero reconoces en las rentas mineras actuales?",
    ]
    cotejo = [
        "Explicar el circuito del guano con sus actores.",
        "Calcular porcentajes de la renta en el presupuesto con cifras dadas.",
        "Distinguir qué financió y qué aplazó la renta del guano.",
        "Describir el ciclo exportador: auge, competencia, agotamiento y crisis.",
        "Ubicar la huella piurana del ciclo (isla Foca, algodón, Catacaos).",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: partir del circuito superior (islas → venta → renta) y abrir hacia usos y riesgos, preguntando en cada rama quién gana y quién queda expuesto. Encerrar «renta gastada no es desarrollo» y «monoproducto = presupuesto entero expuesto» en recuadros dobles: son las confusiones más frecuentes del tema.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que calcule el 60 % de 5 000 antes de sombrear la barra del guano, y luego que estime el hueco del año de caída frente al gasto fijo. Cerrar preguntando qué rentas actuales del Perú repiten el patrón del guano y cómo se protegen hoy (fondos de ahorro, regla fiscal).",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
