#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 05 de 3.º de secundaria — prácticas calificadas A/B/C, apuntes de
pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ed_3ro_tpl as tpl
from ed_3ro_tpl import (ensamblar_tema, practica_body, zona_docente_practica,
                        VF, OM, AP, LINEA, rel_tabla)
from generar_3ro05 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

TIPOS_EXTRA = (
    ("Ejercicio aplicado (producción y productividad)", "3"),
    ("Análisis de caso (economía exportadora)", "3"),
    ("Razonamiento (división del trabajo)", "1"),
    ("Razonamiento (transporte y mercados)", "1"),
)

# ------------------------------------------------------------------
# PRÁCTICA A — Tema 05 (3.º)
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "La Revolución Industrial comenzó en:", ["Francia.",
                                                        "Gran Bretaña.",
                                                        "España.",
                                                        "Rusia."], "0.5")
    h += OM(2, "La máquina de vapor usaba como combustible:", ["madera pura.",
                                                              "carbón.",
                                                              "viento.",
                                                              "gas natural."], "0.5")
    h += OM(3, "Adam Smith explicó el aumento de la producción mediante:", ["el monopolio.",
                                                                           "la inflación.",
                                                                           "la división del trabajo.",
                                                                           "el diezmo."], "0.5")
    h += OM(4, "El ferrocarril Liverpool-Manchester (1830) mostró que:", ["los mercados crecen cuando el transporte se abarata.",
                                                                          "el transporte era imposible de abaratar.",
                                                                          "el carbón no servía como energía.",
                                                                          "las fábricas debían cerrar."], "0.5")
    h += OM(5, "El proletariado vendía:", ["sus máquinas.",
                                           "sus tierras.",
                                           "sus acciones.",
                                           "su trabajo a cambio de un salario."], "0.5")
    h += OM(6, "Los sindicatos buscaron:", ["prohibir las fábricas.",
                                            "mejorar salarios y jornadas de los trabajadores.",
                                            "cobrar el quinto real.",
                                            "vender guano."], "0.5")
    h += OM(7, "La Segunda Revolución Industrial se apoyó en:", ["molinos de viento.",
                                                                 "velas de barco.",
                                                                 "trueque y permuta.",
                                                                 "electricidad, acero y petróleo."], "0.5")
    h += OM(8, "La cadena de montaje de Ford:", ["redujo costos con la producción en serie.",
                                                 "eliminó el carbón.",
                                                 "creó el ferrocarril.",
                                                 "abandonó las fábricas."], "0.5")
    h += VF(9, "La fábrica concentró máquinas y trabajadores bajo un mismo techo.")
    h += VF(10, "El Perú del siglo XIX exportaba manufacturas industriales al mundo.")
    h += VF(11, "Las ciudades crecieron con el éxodo rural durante la industrialización.")
    h += VF(12, "La división del trabajo reduce la productividad de los obreros.")
    h += AP(13, "Completa: La ____________________ de las naciones (1776) es la obra de Adam Smith sobre la división del trabajo.", "1")
    h += AP(14, "Completa: La ____________________ industrial fue la clase que poseía las fábricas y los capitales.", "1")
    rel = rel_tabla([
        ("Carbón", "A. Energía de la Primera Revolución Industrial."),
        ("Sindicato", "B. Defensa de los trabajadores."),
        ("División del trabajo", "C. Especialización por fases del proceso."),
        ("Cadena de montaje", "D. Producción en serie de Ford."),
        ("Ferrocarril", "E. Abarató el transporte y amplió los mercados."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Tipo de economía</th><th>Qué vende al mundo</th><th>Qué recibe</th></tr>\n'
              '        <tr><td>País industrializado</td><td>Manufacturas: telas y máquinas</td><td>Materias primas y dinero</td></tr>'
              '<tr><td>País exportador de materias primas</td><td>Abonos, fibras, minerales</td><td>Manufacturas caras</td></tr>'
              '<tr><td>Economía regional artesanal</td><td>Productos locales de calidad</td><td>Ingresos regionales</td></tr>'
              '<tr><td>Producción en serie</td><td>Bienes estandarizados</td><td>Precio unitario menor</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de economías en la era industrial y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué tipo de economía vendía manufacturas? (0.5) (b) ¿Qué posición ocupó el Perú? (0.5) (c) Explica por qué el valor agregado se queda en quien transforma. (1)</p>\n')
    h += AP(17, "Un taller produce 40 telas al día con 10 artesanos (4 cada uno). En la fábrica con división del trabajo, cada obrero produce 9 telas. (a) Calcula la producción del taller. (1) (b) La producción de la fábrica con los mismos 10 obreros. (1) (c) El porcentaje de aumento. (1)", "3")
    h += AP(18, "Caso: un país exporta guano y compra telas importadas; en un año el precio del guano cae y el de las telas sube. Identifica el problema económico, evalúa las consecuencias y entrega una conclusión razonada.", "3")
    h += AP(19, "Explica en dos pasos por qué el ferrocarril amplía los mercados de una fábrica.", "1")
    h += AP(20, "¿Por qué exportar materia prima y comprar manufactura deja menos ganancia que transformar localmente?", "1")
    return h

SOL_A = [
    ("B", "Comenzó en Gran Bretaña en la segunda mitad del siglo XVIII."),
    ("B", "El carbón alimentó la máquina de vapor mejorada por Watt."),
    ("C", "La división del trabajo especializa a cada obrero y multiplica la producción."),
    ("A", "Un transporte barato amplía los mercados: la lección del ferrocarril."),
    ("D", "El proletariado no poseía más que su trabajo: lo vendía por salario."),
    ("C", "Negociar salarios y jornadas fue la función histórica de los sindicatos."),
    ("D", "Electricidad, acero, petróleo y química son la base de la Segunda Revolución Industrial."),
    ("A", "La cadena de montaje produjo el Modelo T en serie y abarató su precio."),
    ("V", "Máquinas, obreros y fases bajo un mismo techo: la definición de fábrica."),
    ("F", "Exportaba materias primas. Corrección: el Perú vendía guano, salitre, algodón y azúcar sin transformar."),
    ("V", "La fábrica atrajo millones de campesinos: éxodo rural y crecimiento urbano."),
    ("F", "La aumenta. Corrección: la especialización multiplica la productividad de cada fase."),
    ("Riqueza", "La riqueza de las naciones, obra de 1776."),
    ("burguesía", "Dueña de fábricas y capitales en la era industrial."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Carbón (A), sindicato (B), división del trabajo (C), cadena de montaje (D), ferrocarril (E)."),
    ("(a) el país industrializado; (b) exportador de materias primas; (c) la transformación incorpora trabajo, máquinas y diseño", "(a) El país industrializado vende manufacturas. (b) El Perú vendía abonos y fibras sin transformar. (c) La materia prima entra barata al circuito; la manufactura incorpora transformación y se vende cara: el margen se queda en la fábrica."),
    ("Respuesta esperada", "(a) 10 × 4 = 40 telas. (b) 10 × 9 = 90 telas. (c) (90 − 40) ÷ 40 = 125 % de aumento."),
    ("Respuesta esperada", "Problema: ingresos dependientes de un solo precio (renta volátil) mientras se compra lo esencial. Consecuencias: menos ingresos fiscales, importaciones más caras, déficit y presión sobre las familias. Conclusión razonada: diversificar y avanzar en la transformación local es la salida; depender de un precio único expone todo el presupuesto."),
    ("Respuesta esperada", "Primero: transporte barato permite vender más lejos sin que el flete devore la ganancia. Segundo: también puede comprar insumos de zonas lejanas, así que produce en mayor escala y a menor costo unitario."),
    ("Respuesta esperada", "Porque la materia prima se vende sin el valor de la transformación (trabajo, máquinas, diseño): el margen mayor queda en la fábrica compradora. Por eso la discusión sobre industrializar la economía atraviesa la historia peruana."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 05 (3.º)
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "La Primera Revolución Industrial se concentró primero en la industria:", ["textil.",
                                                                                          "automotriz.",
                                                                                          "aeroespacial.",
                                                                                          "petrolera."], "0.5")
    h += OM(2, "James Watt mejoró la máquina de vapor en:", ["1848.",
                                                            "1908.",
                                                            "1733.",
                                                            "1769."], "0.5")
    h += OM(3, "El Manifiesto Comunista de Marx y Engels apareció en:", ["1776.",
                                                                        "1848.",
                                                                        "1863.",
                                                                        "1901."], "0.5")
    h += OM(4, "El acero barato del proceso Bessemer (1856) impulsó:", ["ferrocarriles, puentes y edificios.",
                                                                        "el trueque.",
                                                                        "la caza de ballenas.",
                                                                        "el galeón de Manila."], "0.5")
    h += OM(5, "En la división internacional del trabajo del siglo XIX, los países andinos:", ["exportaban materias primas.",
                                                                                              "vendían máquinas.",
                                                                                              "dirigían los bancos.",
                                                                                              "fabricaban autos."], "0.5")
    h += OM(6, "El éxodo rural significó:", ["el traslado de familias del campo a las ciudades fabriles.",
                                             "el cierre de los puertos.",
                                             "la vuelta al trueque.",
                                             "el fin de las ciudades."], "0.5")
    h += OM(7, "En Catacaos (Piura), los sombreros de paja toquilla:", ["se vendían en mercados regionales y externos.",
                                                                        "reemplazaron al algodón.",
                                                                        "se producían en fábricas de vapor.",
                                                                        "se prohibieron en 1863."], "0.5")
    h += OM(8, "La producción en serie de Ford (Modelo T) permitió:", ["subir el precio de las telas.",
                                                                       "eliminar los bancos.",
                                                                       "cerrar los ferrocarriles.",
                                                                       "bajar el precio unitario del auto."], "0.5")
    h += VF(9, "El carbón fue la energía central de la Primera Revolución Industrial.")
    h += VF(10, "La electricidad fue la energía principal de la Primera Revolución Industrial.")
    h += VF(11, "Los sindicatos buscaron mejorar salarios y jornadas de los trabajadores.")
    h += VF(12, "Piura produjo automóviles en serie a fines del siglo XIX.")
    h += AP(13, "Completa: La ____________________ de montaje organiza la producción por fases con piezas estándar.", "1")
    h += AP(14, "Completa: El ____________________ abarató el transporte de mercancías en el siglo XIX y amplió los mercados.", "1")
    rel = rel_tabla([
        ("Textil", "A. Industria punta de la Primera Revolución Industrial."),
        ("Bessemer", "B. Proceso del acero barato."),
        ("Proletariado", "C. Clase que vende su trabajo."),
        ("Ford", "D. Producción en serie del automóvil."),
        ("Paja toquilla", "E. Sombreros de Catacaos."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Medio de transporte</th><th>Costo por tonelada</th><th>Velocidad</th></tr>\n'
              '        <tr><td>Carreta</td><td>30 pesos</td><td>Baja</td></tr>'
              '<tr><td>Ferrocarril</td><td>6 pesos</td><td>Alta</td></tr>'
              '<tr><td>Barco a vapor</td><td>3 pesos</td><td>Alta (larga distancia)</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla de costos de transporte y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué medio abarata más el transporte? (0.5) (b) ¿Qué porcentaje de ahorro da el ferrocarril frente a la carreta? (0.5) (c) Explica qué cambia para una fábrica cuando el transporte se abarata. (1)</p>\n')
    h += AP(17, "Una fábrica vende 1 000 telas a 5 pesos cada una y su costo total es de 3 500 pesos. (a) Calcula el ingreso. (1) (b) La ganancia. (1) (c) El margen porcentual de ganancia. (1)", "3")
    h += AP(18, "Caso: un taller familiar de sombreros de Catacaos decide comprar máquinas a vapor y dividir el trabajo entre sus integrantes. Identifica la decisión económica, evalúa costos, calidad y empleo, y entrega una conclusión razonada.", "3")
    h += AP(19, "¿Por qué la especialización aumenta la productividad de un taller o una fábrica?", "1")
    h += AP(20, "¿Por qué el ferrocarril y el barco a vapor conectaron al Perú con los mercados europeos?", "1")
    return h

SOL_B = [
    ("A", "El textil fue la industria punta de la Primera Revolución Industrial."),
    ("D", "Watt mejoró la máquina de vapor en 1769."),
    ("B", "El Manifiesto Comunista se publicó en 1848."),
    ("C", "El acero barato alimentó ferrocarriles, puentes y edificios."),
    ("A", "Los países andinos exportaban materias primas sin transformar."),
    ("B", "Éxodo rural: del campo a la ciudad fabril."),
    ("C", "Los sombreros de Catacaos alcanzaron mercados regionales y externos."),
    ("D", "La escala de la serie abarata el precio unitario: el auto llegó al obrero."),
    ("V", "Carbón y vapor: el par energético de la primera ola."),
    ("F", "Pertenece a la Segunda. Corrección: la Primera se basó en el carbón y la máquina de vapor."),
    ("V", "Negociar salarios y jornadas fue su función histórica."),
    ("F", "Piura no fabricaba autos. Corrección: la región vendía sombreros, jabón y algodón a los mercados de la época."),
    ("cadena", "Fases encadenadas con piezas estándar: la lógica de la serie."),
    ("ferrocarril", "Abarató y aceleró el transporte interno: mercados más amplios."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Textil (A), Bessemer (B), proletariado (C), Ford (D), paja toquilla (E)."),
    ("(a) el barco a vapor; (b) 80 %; (c) los mercados se amplían y la escala aumenta", "(a) El barco a vapor: 3 pesos por tonelada. (b) (30 − 6) ÷ 30 = 80 % de ahorro. (c) Con transporte barato la fábrica vende más lejos y compra insumos de más zonas: produce en mayor escala y a menor costo."),
    ("Respuesta esperada", "(a) Ingreso = 1 000 × 5 = 5 000 pesos. (b) Ganancia = 5 000 − 3 500 = 1 500 pesos. (c) Margen = 1 500 ÷ 5 000 = 30 %."),
    ("Respuesta esperada", "Decisión: mecanizar y especializar. A favor: más producción diaria, precio unitario menor, acceso a mercados más amplios. En contra: costo de las máquinas, necesidad de energía, posible cambio de roles del taller. Conclusión razonada: conviene si el aumento de la productividad paga la inversión; es la versión pequeña de la Revolución Industrial aplicada a un taller piurano."),
    ("Respuesta esperada", "Porque quien repite una sola fase aprende más rápido, pierde menos tiempo en cambios de tarea y trabaja con herramientas adecuadas: la producción total crece con el mismo número de personas."),
    ("Respuesta esperada", "Porque abarataron el flete de larga distancia: el guano y el algodón pudieron cruzar el océano a costos que hacían negocio; los mercados europeos quedaron conectados con la costa peruana."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 05 (3.º)
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "La Revolución Industrial transformó:", ["solo la política.",
                                                        "la producción, el trabajo y las ciudades.",
                                                        "solo el arte.",
                                                        "únicamente el transporte."], "0.5")
    h += OM(2, "La fábrica se diferencia del taller porque:", ["no usa máquinas.",
                                                               "no paga salarios.",
                                                               "concentra máquinas y obreros especializados por fase.",
                                                               "no vende productos."], "0.5")
    h += OM(3, "La riqueza de las naciones se publicó en:", ["1776.",
                                                             "1848.",
                                                             "1769.",
                                                             "1908."], "0.5")
    h += OM(4, "La línea ferroviaria Liverpool-Manchester abrió en:", ["1854.",
                                                                       "1863.",
                                                                       "1908.",
                                                                       "1830."], "0.5")
    h += OM(5, "El proceso Bessemer se usa para:", ["producir acero barato.",
                                                    "tejer algodón.",
                                                    "refinar guano.",
                                                    "acuñar monedas."], "0.5")
    h += OM(6, "El trabajo infantil en la industrialización:", ["estuvo prohibido por ley desde el inicio.",
                                                                "fue una dura realidad denunciada por reformadores y sindicatos.",
                                                                "no existió.",
                                                                "pagaba salarios altos."], "0.5")
    h += OM(7, "El petróleo entra como energía clave en:", ["la Primera Revolución Industrial.",
                                                            "el galeón de Manila.",
                                                            "la Segunda Revolución Industrial.",
                                                            "el Tahuantinsuyo."], "0.5")
    h += OM(8, "El Perú exportaba a las fábricas europeas:", ["autos y máquinas.",
                                                              "telescopios.",
                                                              "monedas de cobre.",
                                                              "abonos como el guano y fibras como el algodón."], "0.5")
    h += VF(9, "La Segunda Revolución Industrial incluyó la electricidad y la química.")
    h += VF(10, "La Revolución Industrial aumentó los costos de transporte de mercancías.")
    h += VF(11, "Adam Smith explicó la riqueza a partir de la división del trabajo.")
    h += VF(12, "El guano peruano servía para fabricar telas industriales.")
    h += AP(13, "Completa: La ____________________ urbana creció con el éxodo rural durante la industrialización.", "1")
    h += AP(14, "Completa: Los ____________________ negociaron salarios y jornadas en nombre de los trabajadores.", "1")
    rel = rel_tabla([
        ("Electricidad", "A. Energía de la Segunda Revolución Industrial."),
        ("Taller", "B. Producción artesanal previa a la fábrica."),
        ("Fábrica", "C. Producción mecanizada concentrada."),
        ("Materias primas", "D. Lo que vendía el Perú al mundo."),
        ("Vapor", "E. Energía del carbón."),
    ])
    h += AP(15, "Relaciona las columnas. Cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Factor</th><th>Taller artesanal</th><th>Fábrica industrial</th></tr>\n'
              '        <tr><td>Máquinas</td><td>Herramientas manuales</td><td>Máquinas de vapor o electricidad</td></tr>'
              '<tr><td>Producción diaria</td><td>Baja y lenta</td><td>Alta y en serie</td></tr>'
              '<tr><td>Precio unitario</td><td>Alto</td><td>Menor</td></tr>'
              '<tr><td>Empleo</td><td>Gremios y aprendizaje largo</td><td>Asalariados por fase</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa la tabla comparativa y responde. (Datos de estudio.)", "2", "\n" + interp +
            '      <p>(a) ¿Qué lado de la tabla usa energía fósil? (0.5) (b) ¿Qué lado baja el precio unitario? (0.5) (c) Explica el cambio del empleo del taller a la fábrica. (1)</p>\n')
    h += AP(17, "Con la división del trabajo, cada obrero pasa de 8 a 14 piezas por día y su salario diario de 3 a 4 pesos. (a) Calcula el porcentaje de aumento de la productividad. (1) (b) El porcentaje de aumento del costo salarial. (1) (c) ¿Qué conviene al dueño y por qué? (1)", "3")
    h += AP(18, "Caso: una región que vende solo guano descubre que una fábrica extranjera lanzó un abono químico más barato gracias a una innovación. Identifica el problema económico, evalúa las opciones de la región y entrega una conclusión razonada.", "3")
    h += AP(19, "¿Por qué la Revolución Industrial cambió la posición económica del mundo andino?", "1")
    h += AP(20, "¿Qué ventaja tuvo Piura al vender sombreros, jabón y algodón a los mercados de su tiempo?", "1")
    return h

SOL_C = [
    ("B", "Producción, trabajo, ciudades y sociedad: el cambio fue completo."),
    ("C", "Máquinas, obreros y fases especializadas bajo un mismo techo."),
    ("A", "La riqueza de las naciones, de 1776."),
    ("D", "Liverpool-Manchester, 1830: el ferrocarril como negocio y símbolo."),
    ("A", "Bessemer abarató el acero (1856)."),
    ("B", "Fue una realidad dura que reformadores, leyes y sindicatos combatieron con el tiempo."),
    ("C", "Electricidad, petróleo y química: la Segunda Revolución Industrial."),
    ("D", "Guano para abonar campos; algodón para las textiles."),
    ("V", "Electricidad, acero, petróleo y química: la segunda ola."),
    ("F", "Los redujo. Corrección: ferrocarril y barco a vapor abarataron el transporte y ampliaron los mercados."),
    ("V", "La especialización como fuente de productividad es la idea central de Smith."),
    ("F", "Era abono agrícola. Corrección: el guano fertilizaba campos; las telas salían de las fibras como el algodón."),
    ("población", "Éxodo rural más salarios urbanos: ciudades en expansión."),
    ("sindicatos", "Negociación colectiva de salarios y condiciones."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Electricidad (A), taller (B), fábrica (C), materias primas (D), vapor (E)."),
    ("(a) la fábrica; (b) la fábrica; (c) del artesano que domina el proceso al asalariado especializado por fase", "(a) La fábrica usa vapor o electricidad (energía fósil y de red). (b) La fábrica baja el precio unitario con la serie. (c) El taller formaba artesanos con aprendizaje largo; la fábrica contrató asalariados que dominan una fase: empleo más numeroso, menos cualificado por persona."),
    ("Respuesta esperada", "(a) (14 − 8) ÷ 8 = 75 %. (b) (4 − 3) ÷ 3 ≈ 33.3 %. (c) Conviene: la productividad crece más que el costo salarial, así que el costo por pieza baja (de 3 ÷ 8 = 0.375 a 4 ÷ 14 ≈ 0.286 pesos por pieza)."),
    ("Respuesta esperada", "Problema: monoproducto, con renta vulnerable a la innovación ajena. Opciones: diversificar cultivos y productos, explorar la transformación local, negociar contratos más estables. Conclusión razonada: cuando la competencia aparece por el lado tecnológico, la región que no transforma su producción queda atrapada en precios a la baja; diversificar es la defensa mínima."),
    ("Respuesta esperada", "Porque las industrias europeas demandaban abonos y fibras: el mundo andino pasó a ser proveedor de materias primas y comprador de manufacturas, con las ventajas y dependencias que eso implica."),
    ("Respuesta esperada", "Acceso a mercados regionales y externos, ingresos en efectivo y fama de calidad (sombreros de Catacaos): la región participó del comercio de la era industrial desde su artesanía y su campo."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 05 (3.º)
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: la Revolución Industrial.</strong> Energía, fábrica y transporte forman el corazón técnico; sociedad y economía mundial muestran sus consecuencias; el bloque final conecta con el Perú exportador. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual del tema">
        <defs>
          <marker id="m05c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="250" y="14" width="280" height="44" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="36" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1f3a5f">REVOLUCIÓN INDUSTRIAL</text>
        <text x="390" y="50" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Gran Bretaña · desde fines del siglo XVIII</text>
        <line x1="390" y1="58" x2="390" y2="92" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m05c)"/>
        <rect x="250" y="94" width="280" height="44" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.8"/>
        <text x="390" y="116" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#7a1e1e">CARBÓN · VAPOR · FÁBRICA</text>
        <text x="390" y="130" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Watt 1769 · división del trabajo · producción en serie</text>
        <line x1="250" y1="138" x2="170" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m05c)"/>
        <line x1="530" y1="138" x2="610" y2="176" stroke="#1f3a5f" stroke-width="1.8" marker-end="url(#m05c)"/>
        <rect x="40" y="178" width="300" height="120" rx="8" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.6"/>
        <text x="190" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#8a5a13">TRANSPORTE Y MERCADOS</text>
        <text x="190" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Ferrocarril: Liverpool-Manchester 1830</text>
        <text x="190" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Fletes menores · mercados mayores</text>
        <text x="190" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Escala: precio unitario menor</text>
        <text x="190" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#8a5a13">transporte barato = mercado amplio</text>
        <rect x="440" y="178" width="300" height="120" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.6"/>
        <text x="590" y="198" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#3c6e3c">SOCIEDAD INDUSTRIAL</text>
        <text x="590" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">1. Burguesía industrial y proletariado</text>
        <text x="590" y="238" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">2. Jornadas duras · éxodo rural</text>
        <text x="590" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">3. Sindicatos · leyes · Manifiesto (1848)</text>
        <text x="590" y="282" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" font-weight="bold" fill="#3c6e3c">la fábrica reordenó la sociedad</text>
        <line x1="190" y1="298" x2="330" y2="338" stroke="#8a5a13" stroke-width="1.6" marker-end="url(#m05c)"/>
        <line x1="590" y1="298" x2="450" y2="338" stroke="#3c6e3c" stroke-width="1.6" marker-end="url(#m05c)"/>
        <rect x="220" y="340" width="340" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="390" y="360" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">DIVISIÓN INTERNACIONAL DEL TRABAJO</text>
        <text x="390" y="376" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10" fill="#20242c">Perú y Piura: guano, algodón, sombreros de Catacaos, jabón</text>
      </svg>
    </figure>'''


def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. La productividad, dibujada paso a paso.</strong> Cómo dibujarla en la pizarra: (1) trazar dos barras con la misma base (10 trabajadores): taller 80 piezas y fábrica 140; (2) marcar el salto y rotularlo «+75 % por división del trabajo»; (3) anotar debajo el costo por pieza de cada caso; (4) repetir con otras cifras (por ejemplo, 8 y 15 piezas) para practicar. Esquema didáctico con cifras de estudio.</figcaption>
      <svg width="700" height="340" viewBox="0 0 700 340" role="img" aria-label="Productividad para la pizarra">
        <defs>
          <marker id="m05d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="290" x2="655" y2="290" stroke="#20242c" stroke-width="1.6" marker-end="url(#m05d)"/>
        <line x1="70" y1="290" x2="70" y2="50" stroke="#20242c" stroke-width="1.6" marker-end="url(#m05d)"/>
        <text x="86" y="62" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#4a5361">paso 1: misma base, 10 trabajadores</text>
        <rect x="150" y="180" width="170" height="110" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.8"/>
        <text x="235" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#1f3a5f">TALLER 80</text>
        <text x="235" y="192" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">8 piezas por artesano</text>
        <rect x="390" y="120" width="170" height="170" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="475" y="112" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#3c6e3c">FÁBRICA 140</text>
        <text x="475" y="132" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#20242c">14 piezas por obrero</text>
        <line x1="320" y1="180" x2="390" y2="150" stroke="#8a5a13" stroke-width="1.6" stroke-dasharray="4,3"/>
        <text x="500" y="100" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" font-weight="bold" fill="#8a5a13">paso 2: salto +75 %</text>
        <text x="500" y="118" text-anchor="start" font-family="Segoe UI, Arial" font-size="9.5" fill="#8a5a13">división del trabajo</text>
        <text x="230" y="266" text-anchor="middle" font-family="Segoe UI, Arial" font-size="9.5" fill="#1f3a5f">paso 3: costo por pieza abajo</text>
        <rect x="60" y="300" width="580" height="28" rx="6" fill="#fff7ec" stroke="#8a5a13" stroke-width="1.4"/>
        <text x="76" y="319" text-anchor="start" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#8a5a13">Leer en voz alta: «misma gente, mejor organización: la productividad no siempre exige gastar más».</text>
        <text x="80" y="336" text-anchor="start" font-family="Segoe UI, Arial" font-size="10" fill="#8b97a8">Cifras de estudio para la clase, no estadística oficial.</text>
      </svg>
    </figure>'''


def apuntes_body():
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué pasa cuando una máquina reemplaza al taller?"<br>'
         '☐ Conectar: el Perú vendía guano y fibras; ¿quién los compraba y para qué?<br>'
         '☐ Anunciar el tema: carbón, fábrica, ferrocarril y un mundo dividido en industrial y exportador.'),
        ("Bloque 1<br>(12 min)",
         '☐ Qué fue la Revolución Industrial: del taller a la fábrica (Gran Bretaña, siglo XVIII).<br>'
         '☐ Carbón y máquina de vapor (Watt, 1769): energía que se puede llevar a cualquier parte.<br>'
         '☐ Textil como industria punta.'),
        ("Bloque 2<br>(13 min)",
         '☐ Fábrica y división del trabajo: Smith 1776; dibujar la Figura 2 con las dos barras.<br>'
         '☐ Ejercicio rápido: 8 piezas contra 14 piezas con la misma gente.<br>'
         '☐ Producción en serie: piezas estándar y precio unitario menor.'),
        ("Bloque 3<br>(12 min)",
         '☐ Ferrocarril (1830): fletes menores, mercados mayores.<br>'
         '☐ Burguesía y proletariado; jornadas, éxodo rural, sindicatos y leyes.<br>'
         '☐ Marx y Engels (1848): la crítica que nació en la fábrica.'),
        ("Bloque 4<br>(9 min)",
         '☐ Segunda Revolución Industrial: electricidad, acero (Bessemer 1856), petróleo; Ford 1908-1913.<br>'
         '☐ División internacional del trabajo: Perú y Piura exportadores (guano, algodón, Catacaos, jabón).<br>'
         '☐ Resolver dudas sobre productividad y costo por pieza.'),
        ("Cierre<br>(8 min)",
         '☐ Repasar el mapa conceptual (Figura 1 de este documento) en voz alta.<br>'
         '☐ Lista de cotejo de cierre (sección 6 de este documento).<br>'
         '☐ Tarea: leer la separata (apartados 3.1 a 3.5) y resolver los bloques A y B del cuestionario.'),
    ]
    tablas = [
        ("Tabla 2. Taller frente a fábrica (versión corta)",
         ["Criterio", "Taller", "Fábrica"],
         [30, 35, 35],
         [
             ("Máquinas", "Manuales", "Vapor o electricidad"),
             ("Trabajo", "Un artesano hace todo", "Cada obrero una fase"),
             ("Producción", "Baja y lenta", "Alta y en serie"),
         ]),
        ("Tabla 3. Primera y Segunda Revolución Industrial (versión corta)",
         ["Criterio", "Primera", "Segunda"],
         [30, 35, 35],
         [
             ("Energía", "Carbón y vapor", "Electricidad y petróleo"),
             ("Símbolo", "Textil y ferrocarril", "Acero y automóvil"),
             ("Figura", "Watt y Smith", "Bessemer y Ford"),
         ]),
        ("Tabla 4. Energías por época (versión corta)",
         ["Época", "Energía principal"],
         [50, 50],
         [
             ("Taller artesanal", "Fuerza humana y animal"),
             ("Primera Revolución Industrial", "Carbón (vapor)"),
             ("Segunda Revolución Industrial", "Electricidad y petróleo"),
         ]),
        ("Tabla 5. Piura y los mercados industriales (versión corta)",
         ["Producto", "Mercado"],
         [40, 60],
         [
             ("Sombreros de paja toquilla", "Catacaos hacia mercados regionales y externos"),
             ("Jabón de algarrobo", "Ciudades del norte"),
             ("Algodón de los valles", "Textiles nacionales y extranjeros"),
         ]),
    ]
    errores = [
        "Atribuir la electricidad a la Primera Revolución Industrial: fue energía de la Segunda.",
        "Creer que el proletariado era dueño de las fábricas: vendía su trabajo por salario.",
        "Olvidar que el ferrocarril abarató el transporte: los mercados crecen cuando el flete baja.",
        "Pensar que el Perú exportaba manufacturas: exportaba materias primas sin transformar.",
        "Desconocer los productos piuranos de la época: sombreros de Catacaos, jabón de algarrobo, algodón.",
    ]
    preguntas = [
        "¿Por qué la especialización aumenta la productividad sin contratar más gente?",
        "¿Qué cambia para una fábrica cuando el transporte se abarata a la mitad?",
        "¿Por qué el país que transforma gana más que el país que solo vende la materia prima?",
    ]
    cotejo = [
        "Explicar la máquina de vapor y el carbón como base de la Primera Revolución Industrial.",
        "Comparar taller y fábrica con el ejemplo de las piezas por día.",
        "Distinguir las dos revoluciones industriales con sus energías y símbolos.",
        "Calcular aumentos porcentuales de productividad y margen de ganancia.",
        "Ubicar al Perú y a Piura en la división internacional del trabajo.",
    ]
    return tpl.apuntes_body(NUM, guion, figura1_apu(),
                            "Uso en pizarra: partir de la caja central (carbón, vapor, fábrica) y abrir hacia transporte y sociedad, preguntando en cada nivel qué se abarata y quién gana. Encerrar «transporte barato = mercado amplio» y «el valor se queda en quien transforma» en recuadros dobles: son las dos confusiones más frecuentes del tema.",
                            figura2_apu(),
                            "Indicación de dibujo: pedir a la sección que calcule el porcentaje de aumento ((140 − 80) ÷ 80) antes de rotular el salto, y repetir el gráfico con 8 y 15 piezas por trabajador. Cerrar preguntando qué trabajo actual se organiza por fases como una cadena de montaje.",
                            tablas, errores, preguntas, cotejo)


def main():
    ensamblar_tema(NUM, NOMBRE, CARPETA, separata_body, cuestionario_body,
                   ((practica_A_items(), SOL_A),
                    (practica_B_items(), SOL_B),
                    (practica_C_items(), SOL_C)),
                   TIPOS_EXTRA, apuntes_body)


if __name__ == "__main__":
    main()
