#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 01 de 3.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_3ro01 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (cálculo del excedente)", "3"),
    ("Análisis de caso", "3"),
    ("Razonamiento (excedente y especialización)", "1"),
    ("Razonamiento (tributo y registro)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 01 (3.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La revolución agrícola consistió en:", ["inventar la escritura.",
                                                        "sembrar y domesticar en lugar de recolectar.",
                                                        "construir las primeras pirámides.",
                                                        "crear el primer banco."], "0.5")
    h += OM(2, "El excedente de una aldea se calcula:", ["sumando la producción y el consumo.",
                                                         "restando del consumo la producción.",
                                                         "restando del total producido el consumo y la semilla.",
                                                         "multiplicando la producción por el tributo."], "0.5")
    h += OM(3, "Las tablillas cuneiformes más antiguas registraban:", ["granos, animales, deudas y pagos.",
                                                                       "leyendas de dioses.",
                                                                       "mapas de estrellas.",
                                                                       "recetas de cocina."], "0.5")
    h += OM(4, "Caral, la ciudad más antigua de América, se ubica en:", ["la meseta del Collao.",
                                                                        "el valle de Supe, costa central del Perú.",
                                                                        "la sierra de Ayabaca, Piura.",
                                                                        "el valle del Ebro."], "0.5")
    h += OM(5, "Con el excedente agrícola, por primera vez una parte de la población pudo:", ["abandonar la agricultura y especializarse en otras tareas.",
                                                                                             "prohibir el trueque con otras aldeas.",
                                                                                             "imprimir monedas de papel.",
                                                                                             "vivir sin comer."], "0.5")
    h += OM(6, "En el antiguo Egipto el tributo se pagaba y almacenaba en:", ["monedas de plata.",
                                                                             "tablillas de hierro.",
                                                                             "graneros del Estado, en grano.",
                                                                             "billeteras móviles."], "0.5")
    h += OM(7, "La economía de la cultura Vicús (Piura) combinó:", ["banca, seguros y comercio electrónico.",
                                                                    "industria automotriz y minería a gran escala.",
                                                                    "solo caza de ballenas.",
                                                                    "agricultura de valle, pesca, cerámica y metalurgia."], "0.5")
    h += OM(8, "El Código de Hammurabi es un antecedente histórico de:", ["la prohibición del trabajo.",
                                                                          "el abandono de los canales.",
                                                                          "la desaparición del grano.",
                                                                          "las normas sobre salarios, precios y préstamos."], "0.5")
    h += VF(9, "El tributo de las primeras civilizaciones es el antecedente histórico del impuesto actual.")
    h += VF(10, "Las tablillas cuneiformes más antiguas eran poemas y canciones.")
    h += VF(11, "Caral levantó su arquitectura monumental usando monedas de oro.")
    h += VF(12, "El algodón de Caral sirvió para tejer las redes de pesca que se intercambiaban con la costa.")
    h += AP(13, "Completa: La división del trabajo fue posible porque la agricultura generó un ____________________ de alimentos.", "1")
    h += AP(14, "Completa: En Mesopotamia, la escritura surgió primero como ____________________ para registrar granos, deudas y pagos.", "1")
    rel = rel_tabla([
        ("Revolución agrícola", "A. Sembrar y domesticar en lugar de recolectar."),
        ("Excedente", "B. Producción que sobra tras el consumo y la semilla."),
        ("Tributo", "C. Entrega obligatoria de parte de la cosecha al Estado."),
        ("Escriba", "D. Especialista que registra granos, deudas y pagos."),
        ("Irrigación", "E. Conducción de agua por canales para regar los campos."),
    ])
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Aldea</th><th>Cosecha anual</th><th>Consumo y semilla</th><th>Excedente</th></tr>\n'
              '        <tr><td>Aldea 1</td><td>400 unidades</td><td>400 unidades</td><td>0 unidades</td></tr>'
              '<tr><td>Aldea 2</td><td>700 unidades</td><td>400 unidades</td><td>300 unidades</td></tr>'
              '<tr><td>Aldea 3</td><td>400 unidades</td><td>500 unidades</td><td>−100 unidades</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de producción de tres aldeas y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué aldea no puede mantener especialistas y por qué? (0.5) (b) ¿Qué aldea está en déficit? (0.5) (c) Explica qué puede hacer la aldea 2 con su excedente. (1)</p>\n')
    h += AP(17, "Una aldea agrícola cosecha 1 200 unidades de maíz al año; la población consume 900 unidades entre comida y semilla. (a) Calcula el excedente. (1) (b) Si cada grupo de especialistas consume 100 unidades al año, ¿cuántos grupos puede alimentar la aldea? (1) (c) Menciona dos especializaciones que podrían surgir. (1)", "3")
    h += AP(18, "Caso: en un valle piurano antiguo, las familias cultivan maíz y algodón en el valle, otras familias pescan en la costa y otras crían animales en la sierra. Identifica el problema económico (necesidades distintas en cada zona), las alternativas de intercambio y una conclusión razonada sobre el papel del trueque.", "3")
    h += AP(19, "Explica en tres pasos por qué sin excedente no puede existir una ciudad.", "1")
    h += AP(20, "El registro contable (tablillas, listas, quipus) fue tan importante como la cosecha misma. Explica por qué.", "1")
    return h

SOL_A = [
    ("B", "La revolución agrícola es el paso de la recolección a la siembra y la domesticación; las demás opciones describen otros hitos."),
    ("C", "Excedente = producción total − consumo − semilla; es el alimento disponible para los especialistas."),
    ("A", "Las tablillas más antiguas son registros contables: granos, animales, deudas y pagos."),
    ("B", "Caral está en el valle de Supe, costa central del Perú, y es la ciudad más antigua de América."),
    ("A", "El excedente alimenta a quienes dejan de cultivar: artesanos, comerciantes, escribas y autoridades."),
    ("C", "El Estado egipcio cobraba el tributo en grano y lo almacenaba en graneros estatales."),
    ("D", "Vicús combinó agricultura irrigada de valle, pesca costera, cerámica y metalurgia."),
    ("D", "El Código de Hammurabi fijó salarios y reguló préstamos y pagos: primera normativa económica conocida."),
    ("V", "El tributo es la entrega obligatoria de parte de la producción al Estado: antecedente directo del impuesto."),
    ("F", "Eran registros económicos. Corrección: las tablillas más antiguas registraban granos, animales, deudas y pagos."),
    ("F", "Caral no usó metales ni cerámica en su etapa inicial. Corrección: su base fue el algodón, la irrigación y el trueque."),
    ("V", "Ruth Shady mostró que el algodón se tejía en redes de pesca y se intercambiaba con las comunidades costeras."),
    ("excedente", "Sin excedente nadie puede dejar de cultivar; con él se alimenta a los especialistas."),
    ("registro contable", "La escritura cuneiforme nació para registrar operaciones económicas."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Revolución agrícola (A), excedente (B), tributo (C), escriba (D), irrigación (E). Cada letra se usa una sola vez."),
    ("(a) la aldea 1; (b) la aldea 3; (c) mantener artesanos, comerciantes y escribas",
     "(a) Producción 400 = consumo 400: excedente cero. (b) Consumo 500 mayor que cosecha 400: déficit de 100. (c) Con 300 unidades puede alimentar a tres grupos de especialistas o financiar almacenes y obras."),
    ("Respuesta esperada",
     "(a) Excedente = 1 200 − 900 = 300 unidades. (b) 300 ÷ 100 = 3 grupos de especialistas. (c) Por ejemplo, ceramistas y tejedores, o comerciantes y escribas que registren la cosecha."),
    ("Respuesta esperada",
     "Problema: cada zona produce lo que la otra necesita y sin intercambio quedan desatendidas. Alternativas: trueque directo por zona (pescado por maíz, maíz por carne) o circuitos en cadena entre mar, valle y sierra. Conclusión: el trueque conecta los pisos productivos, aumenta la variedad de alimentos y crea la función del comerciante."),
    ("Respuesta esperada",
     "Primero: sin excedente, todos deben cultivar para comer. Segundo: si todos cultivan, no hay artesanos ni comerciantes ni autoridades. Tercero: sin esas ocupaciones no hay almacenes, obras ni administración: no existe ciudad."),
    ("Respuesta esperada",
     "Porque una cosecha sin registro no se puede administrar: el Estado no sabría cuánto tributo cobró, cuánto guardó ni a quién repartir. El registro convierte el excedente en información y permite planear, cobrar y auditar."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 01 (3.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "Antes de la revolución agrícola, las sociedades obtenían su alimento:", ["sembrando trigo y cebada.",
                                                                                          "recolectando, cazando y pescando.",
                                                                                          "comprándolo con monedas.",
                                                                                          "importándolo de otras civilizaciones."], "0.5")
    h += OM(2, "La irrigación permitió a las primeras civilizaciones:", ["abandonar los ríos.",
                                                                        "cobrar tributo en monedas.",
                                                                        "dejar de almacenar alimentos.",
                                                                        "cultivar en zonas áridas y de estación seca."], "0.5")
    h += OM(3, "En las primeras civilizaciones, los escribas y contadores:", ["trabajaban el cobre y el oro.",
                                                                             "transportaban sal a otras aldeas.",
                                                                             "registraban granos, deudas y tributos.",
                                                                             "regaban los canales."], "0.5")
    h += OM(4, "Una singularidad económica de Caral fue:", ["levantar arquitectura monumental sin cerámica ni metales.",
                                                            "acuñar la primera moneda de América.",
                                                            "producir hierro para sus herramientas.",
                                                            "usar billetes de algodón."], "0.5")
    h += OM(5, "La estratificación social de las primeras civilizaciones se explica económicamente porque:", ["todos tenían las mismas tierras.",
                                                                                                              "no existía el tributo.",
                                                                                                              "quienes dirigían y registraban el excedente concentraban poder y riqueza.",
                                                                                                              "la escritura se prohibió a los agricultores."], "0.5")
    h += OM(6, "El grano en el antiguo Egipto funcionó casi como dinero porque:", ["se regalaba a los extranjeros.",
                                                                                   "era el medio de pago del Estado para trabajadores y funcionarios.",
                                                                                   "era más pequeño que la moneda.",
                                                                                   "se exportaba a Mesopotamia."], "0.5")
    h += OM(7, "La cultura Vicús se desarrolló principalmente en:", ["el norte de la actual región Piura.",
                                                                     "el altiplano de Puno.",
                                                                     "el valle de Ica.",
                                                                     "la selva de Loreto."], "0.5")
    h += OM(8, "Un préstamo de semilla en una civilización antigua era:", ["un regalo obligatorio del rey.",
                                                                           "un impuesto sobre el consumo.",
                                                                           "una obra pública.",
                                                                           "una operación económica registrada en tablillas."], "0.5")
    h += VF(9, "La división del trabajo mejora la calidad de los productos porque cada especialista gana destreza.")
    h += VF(10, "El excedente es la diferencia entre la producción total y el consumo más la semilla.")
    h += VF(11, "El Código de Hammurabi prohibió los préstamos de grano en Mesopotamia.")
    h += VF(12, "Vicús practicó el trueque entre el mar de Paita, los valles piuranos y la sierra de Ayabaca.")
    h += AP(13, "Completa: La entrega obligatoria de parte de la cosecha al Estado o al templo se llama ____________________.", "1")
    h += AP(14, "Completa: La primera civilización se desarrolló en Mesopotamia, entre los ríos Tigris y ____________________.", "1")
    rel = rel_tabla([
        ("Aldea agrícola", "A. Produce el alimento y el excedente."),
        ("Artesano", "B. Transforma materias primas en bienes."),
        ("Comerciante", "C. Transporta e intercambia productos."),
        ("Escriba", "D. Registra granos, deudas y tributos."),
        ("Autoridad del canal", "E. Organiza el riego y el trabajo colectivo."),
    ])
    h += AP(15, "Relaciona cada ocupación con su función económica. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Civilización</th><th>Río base</th><th>Registro</th><th>Obra pública típica</th></tr>\n'
              '        <tr><td>Mesopotamia</td><td>Tigris y Éufrates</td><td>Tablillas cuneiformes</td><td>Canales y templos</td></tr>'
              '<tr><td>Egipto</td><td>Nilo</td><td>Listas de escribas</td><td>Graneros y pirámides</td></tr>'
              '<tr><td>Caral</td><td>Río Supe</td><td>Sin escritura</td><td>Pirámides y plazas</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla comparativa y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué civilización usó la escritura cuneiforme? (0.5) (b) ¿Cuál no desarrolló escritura y qué alternativa usó para administrar? (0.5) (c) Explica una semejanza económica entre las tres. (1)</p>\n')
    h += AP(17, "Una aldea cosecha 2 000 unidades y consume 1 400 entre comida y semilla. (a) Calcula el excedente. (1) (b) Si con 200 unidades se mantiene a un artesano durante un año, ¿a cuántos artesanos puede alimentar? (1) (c) ¿Qué ocurriría si una sequía reduce la cosecha a 1 400 unidades? (1)", "3")
    h += AP(18, "Caso: el templo de una civilización antigua recibe 500 unidades de tributo y quiere decidir entre (1) almacenarlas para los años malos, (2) repartirlas entre artesanos o (3) financiar un nuevo canal. Identifica el problema económico, evalúa las tres alternativas y entrega una conclusión razonada.", "3")
    h += AP(19, "Explica por qué el trueque entre pisos productivos (mar, valle, sierra) aumentaba la variedad de alimentos disponibles.", "1")
    h += AP(20, "¿Por qué las primeras normas económicas (salarios, precios y deudas) aparecieron junto con las primeras ciudades?", "1")
    return h

SOL_B = [
    ("B", "Recolectar, cazar y pescar era la forma de obtener alimentos antes de la agricultura."),
    ("D", "La irrigación hizo posible cultivar donde la lluvia no alcanza: valles áridos y estaciones secas."),
    ("C", "El escriba y el contador registraban granos, deudas y tributos: producían información para administrar."),
    ("A", "Caral levantó pirámides y plazas sin cerámica ni metales; su base fue el algodón y el trueque."),
    ("C", "La administración del excedente concentró poder y riqueza en los grupos que dirigían y registraban."),
    ("B", "El grano era el medio de pago del Estado egipcio: pagaba trabajo con entregas de trigo, pan y cerveza."),
    ("A", "Vicús floreció en el norte de Piura (zona de Chulucanas y valles del Piura y el Chira)."),
    ("D", "Los préstamos de semilla se registraban en tablillas; Hammurabi reguló sus condiciones."),
    ("V", "La especialización gana destreza: quien repite una tarea la hace mejor y más rápido."),
    ("V", "Excedente = producción − (consumo + semilla); es la base de la división del trabajo."),
    ("F", "Hammurabi reguló los préstamos (intereses y condiciones), no los prohibió. Corrección: los normó y dio seguridad a las transacciones."),
    ("V", "Vicús conectó mar, valle y sierra mediante el trueque."),
    ("tributo", "El tributo es la entrega obligatoria de parte de la producción al Estado o al templo."),
    ("Éufrates", "Mesopotamia nació entre el Tigris y el Éufrates, en el Creciente Fértil."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Aldea agrícola (A), artesano (B), comerciante (C), escriba (D), autoridad del canal (E)."),
    ("(a) Mesopotamia; (b) Caral; (c) todas combinaron río, agricultura y obra pública",
     "(a) La escritura cuneiforme es mesopotámica. (b) Caral administró sin escritura, con reciprocidad y festines. (c) Las tres usaron ríos irrigados, generaron excedente y levantaron obras monumentales."),
    ("Respuesta esperada",
     "(a) Excedente = 2 000 − 1 400 = 600 unidades. (b) 600 ÷ 200 = 3 artesanos. (c) La cosecha igualaría al consumo: excedente cero; los artesanos deberían volver al campo y la aldea perdería su especialización."),
    ("Respuesta esperada",
     "Problema: el excedente es único y los usos compiten. Almacenar protege contra sequías pero frena la artesanía; repartir activa la producción artesanal pero deja sin reserva; el canal aumenta la futura cosecha pero requiere trabajo ahora. Conclusión razonada: la mezcla más prudente combina reserva mínima, pago a artesanos del canal y obra pública, porque equilibra presente y futuro. Se admite cualquier combinación bien justificada."),
    ("Respuesta esperada",
     "Cada piso productivo ofrece lo que los otros no tienen: pescado y sal del mar, maíz y algodón del valle, carne y lana de la sierra. El trueque en cadena hace circular esos bienes y la dieta de cada zona se vuelve más variada y segura."),
    ("Respuesta esperada",
     "Porque la ciudad concentra intercambios, tributos y préstamos entre desconocidos: sin normas fijas, cada precio y cada deuda se vuelven disputa. Las normas estabilizan expectativas y reducen conflictos, lo que permite que la economía urbana funcione."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 01 (3.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La revolución agrícola produjo como resultado económico directo:", ["la desaparición de las aldeas.",
                                                                                    "asentamientos permanentes y cosechas almacenables.",
                                                                                    "el fin del comercio.",
                                                                                    "la prohibición del tributo."], "0.5")
    h += OM(2, "Si una aldea produce 900 unidades y consume 750 entre comida y semilla, su excedente es:", ["1 650 unidades.",
                                                                                                            "750 unidades.",
                                                                                                            "150 unidades.",
                                                                                                            "900 unidades."], "0.5")
    h += OM(3, "La división del trabajo significa que:", ["cada persona realiza todas las tareas.",
                                                          "no existe el comercio.",
                                                          "el Estado produce todo.",
                                                          "el trabajo se reparte entre especialistas."], "0.5")
    h += OM(4, "El tributo en las primeras civilizaciones era:", ["un préstamo voluntario.",
                                                                  "un premio al agricultor más productivo.",
                                                                  "una entrega obligatoria de parte de la producción.",
                                                                  "el salario de los escribas."], "0.5")
    h += OM(5, "El registro contable en los Andes se realizó históricamente con:", ["tablillas de arcilla.",
                                                                                    "quipus de cuerdas anudadas.",
                                                                                    "monedas grabadas.",
                                                                                    "periódicos pintados."], "0.5")
    h += OM(6, "Mesopotamia y Egipto comparten como base económica:", ["la agricultura irrigada junto a un río.",
                                                                       "el oro extraído de montañas.",
                                                                       "el comercio electrónico.",
                                                                       "la ganadería de llamas."], "0.5")
    h += OM(7, "En Piura prehispánica, los valles del Piura y del Chira permitieron:", ["cultivar con irrigación en zonas áridas.",
                                                                                        "navegar hasta Mesopotamia.",
                                                                                        "imprimir billetes de algodón.",
                                                                                        "evitar todo tipo de trueque."], "0.5")
    h += OM(8, "El excedente almacenado en graneros y depósitos estatales servía para:", ["comprar ciudades extranjeras.",
                                                                                          "borrar las deudas de todos.",
                                                                                          "exportar monedas de oro.",
                                                                                          "pagar obras, repartir en años malos y sostener especialistas."], "0.5")
    h += VF(9, "Caral está ubicada en el valle de Supe, en la costa central del Perú.")
    h += VF(10, "La estratificación social desapareció cuando apareció el excedente.")
    h += VF(11, "El trabajo de los escribas creó la información necesaria para administrar el tributo y los almacenes.")
    h += VF(12, "La cerámica de Vicús es hoy una inspiración del estilo cerámico de Chulucanas.")
    h += AP(13, "Completa: La sociedad que siembra y domestica reemplazó a la sociedad ____________________, que cazaba y recolectaba.", "1")
    h += AP(14, "Completa: El Código de ____________________, en Mesopotamia, fijó salarios y reguló préstamos y pagos.", "1")
    rel = rel_tabla([
        ("Excedente", "A. Alimento disponible para los especialistas."),
        ("Tributo", "B. Entrega de parte de la cosecha al Estado o al templo."),
        ("Irrigación", "C. Canales que llevan agua a los campos."),
        ("Escritura contable", "D. Registro de granos, deudas y pagos."),
        ("Obra pública", "E. Construcción colectiva financiada por el Estado."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Actividad de Vicús</th><th>Zona</th><th>Producto</th><th>Destino</th></tr>\n'
              '        <tr><td>Pesca y marisqueo</td><td>Costa de Paita y Talara</td><td>Pescado y sal</td><td>Trueque con valles</td></tr>'
              '<tr><td>Agricultura irrigada</td><td>Valles del Piura y el Chira</td><td>Maíz y frijoles</td><td>Consumo y trueque</td></tr>'
              '<tr><td>Cerámica y metalurgia</td><td>Talleres de Vicús</td><td>Vasijas y adornos</td><td>Uso, tributo e intercambio</td></tr>'
              '<tr><td>Intercambio de sierra</td><td>Camino a Ayabaca</td><td>Carne y lana</td><td>Trueque con valles</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de la economía de Vicús y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué productos salían de la costa hacia los valles? (0.5) (b) ¿Qué zona fabricaba las vasijas y los adornos? (0.5) (c) Explica por qué el trueque conectaba las tres zonas. (1)</p>\n')
    h += AP(17, "El templo de una civilización recibe 600 unidades de tributo al año y gasta 240 en artesanos y 160 en la construcción de un granero. (a) ¿Cuántas unidades quedan almacenadas? (1) (b) ¿Para qué podría servir esa reserva? (1) (c) ¿Qué información del almacén debe registrar el escriba? (1)", "3")
    h += AP(18, "Caso: una aldea antigua descubre una técnica de riego que duplica su cosecha. Identifica el problema económico (qué hacer con el nuevo excedente), las alternativas y una conclusión razonada sobre cómo esto podría transformar la aldea en una ciudad.", "3")
    h += AP(19, "Explica por qué el impuesto actual y el tributo antiguo cumplen la misma función económica, aunque cambien sus formas.", "1")
    h += AP(20, "¿Qué le enseñan Caral y Vicús a un estudiante piurano sobre la antigüedad de la economía organizada en el Perú?", "1")
    return h

SOL_C = [
    ("B", "La agricultura creó asentamientos permanentes y cosechas que se podían almacenar: la base de la economía organizada."),
    ("C", "Excedente = 900 − 750 = 150 unidades."),
    ("D", "La división del trabajo reparte las tareas entre especialistas: artesanos, comerciantes, escribas y autoridades."),
    ("C", "El tributo es la entrega obligatoria de parte de la producción al Estado o al templo."),
    ("B", "En los Andes el registro se hizo con quipus: cuerdas con nudos usadas para el control administrativo."),
    ("A", "Ambas nacieron de la agricultura irrigada junto a un río: Tigris-Éufrates y Nilo."),
    ("A", "Los valles piuranos permitieron la irrigación en zonas áridas; Vicús es el ejemplo estudiado."),
    ("D", "El almacén estatal pagaba obras, repartía en años malos y sostenía a los especialistas."),
    ("V", "Caral se ubica en el valle de Supe, costa central del Perú, y es la ciudad más antigua de América."),
    ("F", "La estratificación social surgió con el excedente. Corrección: quienes dirigían y registraban concentraban poder y riqueza."),
    ("V", "Sin registro no hay administración: el escriba convierte el excedente en información utilizable."),
    ("V", "La cerámica de Chulucanas actual retoma rasgos de la tradición Vicús de la región."),
    ("recolectora y cazadora", "Antes de la agricultura, el ser humano obtenía el alimento del entorno, sin producirlo."),
    ("Hammurabi", "El Código de Hammurabi (Mesopotamia, aproximadamente siglo XVIII a. C.) fijó salarios y reguló préstamos."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Excedente (A), tributo (B), irrigación (C), escritura contable (D), obra pública (E)."),
    ("(a) pescado y sal; (b) los talleres de Vicús; (c) cada zona produce lo que las otras necesitan",
     "(a) De la costa salían pescado y sal hacia los valles. (b) La zona de talleres de Vicús fabricaba vasijas y adornos. (c) El trueque conecta mar, valle y sierra: cada zona aporta lo que las demás no producen, y todos ganan variedad."),
    ("Respuesta esperada",
     "(a) 600 − 240 − 160 = 200 unidades almacenadas. (b) Repartir en años de mala cosecha, prestar semilla o financiar nuevas obras. (c) Cuánto entró por tributo, cuánto salió y en qué, y cuánto queda: el inventario del almacén."),
    ("Respuesta esperada",
     "Problema: el nuevo excedente debe asignarse. Alternativas: almacenarlo, repartirlo entre familias, financiar obras o sostener especialistas a tiempo completo. Conclusión razonada: una combinación prudente (reserva más especialistas y obra pública) genera división del trabajo estable, administración y arquitectura: exactamente los ingredientes de la ciudad. Se admite cualquier justificación equivalente."),
    ("Respuesta esperada",
     "Ambos son la entrega obligatoria de parte de la producción para financiar al Estado y sus obras; cambia la forma (grano frente a soles) y la administración, pero la función económica de financiar bienes comunes es la misma."),
    ("Respuesta esperada",
     "Que la economía organizada —excedente, especialización, irrigación, trueque y registro— tiene casi cinco mil años de continuidad en el territorio peruano: el estudiante piurano pertenece a una historia económica muy antigua, con ejemplos locales como Vicús."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 01 (3.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: de la agricultura a la civilización.</strong> La cadena excedente-especialización-ciudad-tributo-registro explica la economía de las primeras civilizaciones y sus ejemplos peruanos. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m31c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="250" y="14" width="280" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="36" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">REVOLUCIÓN AGRÍCOLA</text>
        <text x="390" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">sembrar, domesticar, irrigar</text>
        <line x1="390" y1="58" x2="390" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31c)"/>
        <rect x="250" y="94" width="280" height="44" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="390" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#3c6e3c">EXCEDENTE</text>
        <text x="390" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">producción − (consumo + semilla)</text>
        <line x1="250" y1="138" x2="170" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31c)"/>
        <line x1="530" y1="138" x2="610" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m31c)"/>
        <rect x="40" y="178" width="300" height="120" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="190" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#7a1e1e">DIVISIÓN DEL TRABAJO</text>
        <text x="190" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Agricultores: producen el alimento</text>
        <text x="190" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Artesanos y comerciantes: bienes y trueque</text>
        <text x="190" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Escribas y autoridades: registro y orden</text>
        <text x="190" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#7a1e1e">el excedente paga a los especialistas</text>
        <rect x="440" y="178" width="300" height="120" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="590" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">CIUDAD Y ESTADO</text>
        <text x="590" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Centro del intercambio y de la obra pública</text>
        <text x="590" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Tributo: entrega de parte de la cosecha</text>
        <text x="590" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Registro: tablillas, listas y quipus</text>
        <text x="590" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">sin registro no hay administración</text>
        <line x1="190" y1="298" x2="330" y2="338" stroke="#7a1e1e" stroke-width="1.6" marker-end="url(#m31c)"/>
        <line x1="590" y1="298" x2="450" y2="338" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m31c)"/>
        <rect x="220" y="340" width="340" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="360" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">PRIMERAS CIVILIZACIONES</text>
        <text x="390" y="376" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Mesopotamia · Egipto · Caral · Vicús (Piura)</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El gráfico del excedente, dibujado paso a paso.</strong> Cómo dibujarlo en la pizarra: (1) ejes: años y unidades de la cosecha; (2) barras de producción de la aldea; (3) línea horizontal del consumo mínimo (comer y sembrar); (4) marcar con color la franja que sobra: el excedente que paga a los especialistas. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Gráfico del excedente para la pizarra">
        <defs>
          <marker id="m31d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="290" x2="655" y2="290" stroke="#20242c" stroke-width="1.6" marker-end="url(#m31d)"/>
        <line x1="70" y1="290" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m31d)"/>
        <text x="86" y="62" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: ejes (años, unidades)</text>
        <rect x="140" y="200" width="60" height="90" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <rect x="260" y="160" width="60" height="130" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <rect x="380" y="120" width="60" height="170" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <rect x="500" y="160" width="60" height="130" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="170" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#1f3a5f">paso 2: barras de cosecha</text>
        <line x1="60" y1="160" x2="640" y2="160" stroke="#7a1e1e" stroke-width="1.8" stroke-dasharray="6,4"/>
        <text x="380" y="152" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#7a1e1e">paso 3: consumo mínimo (comer y sembrar)</text>
        <rect x="380" y="120" width="60" height="40" fill="#cfe3cf" stroke="#3c6e3c" stroke-width="1.4"/>
        <text x="560" y="140" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">paso 4: franja del excedente</text>
        <rect x="60" y="310" width="580" height="26" rx="6" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.4"/>
        <text x="76" y="328" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">Leer en voz alta: «el excedente es la primera cifra de la historia económica: sin él no hay especialista ni ciudad».</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué tendría que pasar para que tú puedas dejar de cultivar y dedicarte a tejer?" Concluir: alguien más debe producir tu comida.<br>'
         '☐ Conectar: en 2.º se estudió la evolución del intercambio; hoy se vuelve al origen: la primera vez que el ser humano produjo sus alimentos.<br>'
         '☐ Anunciar el tema: revolución agrícola, excedente y primeras civilizaciones.'),
        ("Bloque 1<br>(12 min)",
         '☐ Contraste recolección frente a agricultura: moverse frente a asentarse.<br>'
         '☐ Definir excedente en la pizarra: producción − (consumo + semilla).<br>'
         '☐ Ejercicio rápido: aldea con cosecha 1 000 y consumo 800; excedente 200.'),
        ("Bloque 2<br>(13 min)",
         '☐ Dibujar el gráfico del excedente (Figura 2 de este documento) paso a paso.<br>'
         '☐ De la cifra a la sociedad: quién puede dejar de cultivar y qué produce.<br>'
         '☐ División del trabajo: artesano, comerciante, escriba, autoridad; estratificación.'),
        ("Bloque 3<br>(12 min)",
         '☐ Mesopotamia: canales, templos, tributo y tablillas cuneiformes; Hammurabi.<br>'
         '☐ Egipto: Nilo, granero estatal, pago en grano, obras públicas.<br>'
         '☐ Caral: valle de Supe, algodón y trueque con pescadores; sin cerámica ni metales.'),
        ("Bloque 4<br>(9 min)",
         '☐ Piura: Vicús, valles del Piura y el Chira, cerámica y metalurgia, trueque mar-valle-sierra.<br>'
         '☐ Instituciones vivas: tributo-impuesto, registro-boleta, almacén-reserva.<br>'
         '☐ Resolver dudas sobre el cálculo del excedente y la clasificación de especialistas.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Del excedente a la civilización (versión corta)",
         ["Eslabón", "Qué aporta", "Ejemplo"],
         [24, 38, 38],
         [
             ("Excedente", "Alimenta a los no agricultores", "1 000 − 800 = 200 unidades"),
             ("División del trabajo", "Especialistas y mejores bienes", "Artesano, comerciante, escriba"),
             ("Ciudad", "Centro del intercambio", "Mesopotamia, Caral"),
             ("Tributo y registro", "Financia y administra", "Graneros y tablillas"),
         ]),
        ("Tabla 3. Comparación rápida (versión corta)",
         ["Civilización", "Río", "Base económica"],
         [30, 30, 40],
         [
             ("Mesopotamia", "Tigris y Éufrates", "Grano, templos, tablillas"),
             ("Egipto", "Nilo", "Grano estatal, pago en alimentos"),
             ("Caral", "Supe", "Algodón, trueque mar-sierra"),
             ("Vicús (Piura)", "Piura y Chira", "Valle, pesca, cerámica y metales"),
         ]),
        ("Tabla 4. Instituciones antiguas y actuales (versión corta)",
         ["Antigua", "Actual"],
         [50, 50],
         [
             ("Tributo al Estado o al templo", "Impuesto"),
             ("Tablillas y quipus", "Boleta y libro de ventas"),
             ("Granero estatal", "Reserva y planificación"),
             ("Canal de irrigación", "Infraestructura pública"),
         ]),
        ("Tabla 5. Piura prehispánica (versión corta)",
         ["Zona", "Actividad", "Producto"],
         [30, 35, 35],
         [
             ("Costa de Paita", "Pesca y marisqueo", "Pescado y sal"),
             ("Valles del Piura y el Chira", "Agricultura irrigada", "Maíz y frijoles"),
             ("Talleres de Vicús", "Cerámica y metalurgia", "Vasijas y adornos"),
             ("Camino a Ayabaca", "Intercambio con la sierra", "Carne y lana"),
         ]),
    ]
    errores = [
        "Confundir la revolución agrícola con la revolución industrial: la primera es milenaria; la segunda, del siglo XVIII.",
        "Creer que Caral acumuló oro y monedas: no usó cerámica ni metales en su etapa inicial.",
        "Ubicar a Caral fuera del Perú o a Vicús fuera de Piura: revisar el mapa.",
        "Pensar que el tributo era un premio o un regalo: es una entrega obligatoria, antecedente del impuesto.",
        "Olvidar que sin excedente no hay división del trabajo: la cadena se rompe en el primer eslabón.",
    ]
    preguntas = [
        "¿Por qué el grano del Egipto antiguo funcionó casi como dinero y qué función cumplía?",
        "Si una aldea duplica su cosecha, ¿qué decisiones económicas nuevas puede tomar?",
        "¿Qué tienen en común una tablilla cuneiforme y una boleta de venta de hoy?",
    ]
    cotejo = [
        "Explicar la revolución agrícola y su efecto sobre el asentamiento permanente.",
        "Calcular el excedente de una aldea con producción y consumo dados.",
        "Describir la división del trabajo y nombrar al menos tres especializaciones.",
        "Comparar Mesopotamia, Egipto y Caral en río, base económica y registro.",
        "Ubicar Caral y Vicús y explicar sus bases económicas con ejemplos.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: dibujar la cadena desde arriba y preguntar a la sección qué eslabón se rompe si la cosecha falla. Encerrar «sin excedente no hay especialistas» en un recuadro doble: es la idea que más se confunde al explicar la división del trabajo.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que decida qué se dibuja primero (la línea del consumo mínimo, porque fija el umbral) y luego las barras de cosecha. Cerrar preguntando cuánto excedente tendría la aldea del ejemplo si el consumo subiera de 800 a 900 unidades.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
