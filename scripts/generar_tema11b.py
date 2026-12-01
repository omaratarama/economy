#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tema 11 — prácticas calificadas A/B/C, apuntes de pizarra y ensamblaje de los seis archivos."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ed_share import (doc_html, escribir, OM, AP, LINEA, comprobar_prohibidos,
                      dist_letras, DOC_PRA, SUB_PRA, DOC_SEP, DOC_CUE, DOC_APU,
                      SUB_SEP, SUB_CUE, SUB_APU, GRADO_CORTO)
from generar_tema11 import (NUM, NOMBRE, CARPETA, separata_body, cuestionario_body)

# ------------------------------------------------------------------
# Esqueleto de práctica calificada
# ------------------------------------------------------------------
TIPOS_POND = (
    [("Opción múltiple", "0.5")] * 8
    + [("Verdadero o falso con justificación", "0.5")] * 4
    + [("Completar", "1")] * 2
    + [("Relacionar columnas", "2"),
       ("Interpretación de tabla", "2"),
       ("Ejercicio aplicado (ahorro y meta)", "3"),
       ("Análisis de caso", "3"),
       ("Razonamiento (hábitos de ahorro)", "1"),
       ("Razonamiento (explicación)", "1")]
)

ID_SECCION = {"A": 3, "B": 4, "C": 5}


def practica_body(letra, items_html, pond_html):
    n = ID_SECCION[letra]
    b = [f'<section class="parte" id="parte{n}">\n']
    b.append(f'    <h2 class="parte-titulo">PRÁCTICA CALIFICADA {letra}</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Valor: 20 puntos.</strong> La prueba contiene 20 preguntas con formatos combinados. Lee con atención y muestra el procedimiento donde se pida. Los casos y ejercicios usan situaciones hipotéticas de estudio.</p>\n')
    b.append('    </div>\n')
    b.append('    <table class="datos-practica">\n')
    b.append('      <tr><td class="etiqueta">Apellidos y nombres</td><td>______________________________________________</td></tr>\n')
    b.append(f'      <tr><td class="etiqueta">Grado y sección</td><td>{GRADO_CORTO} ________ — Fecha: ______________</td></tr>\n')
    b.append('      <tr><td class="etiqueta">Nota</td><td><strong>__________ / 20</strong></td></tr>\n')
    b.append('    </table>\n')
    b.append(items_html)
    b.append(pond_html)
    b.append('  </section>\n')
    return "".join(b)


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


def zona_docente_practica(letra, sol_rows):
    filas = "".join(f'<tr><td>{i}</td><td>{r}</td><td>{j}</td></tr>'
                    for i, (r, j) in enumerate(sol_rows, 1))
    b = ['<section class="parte zona-docente" id="docente">\n']
    b.append('    <div class="banner-docente">MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE</div>\n')
    b.append('    Esta sección contiene el solucionario de esta práctica calificada, con explicaciones que permiten comprobar por qué cada respuesta es correcta; en preguntas abiertas se admite toda respuesta equivalente que mantenga el significado económico correcto. No se presenta únicamente una lista de letras.\n')
    b.append(f'\n    <h3>Solucionario de la Práctica {letra}</h3>\n')
    b.append(f'    <table class="datos" id="sol-{letra}">\n')
    b.append(f'      <caption>Solucionario — Práctica {letra}</caption>\n')
    b.append('      <tr><th style="width:12%;">Ítem</th><th style="width:30%;">Respuesta</th><th>Justificación</th></tr>\n')
    b.append('      ' + filas + '\n')
    b.append('    </table>\n')
    b.append('\n    <p>Registro global de distribución de claves de todas las pruebas del tema (cuestionario de estudio y prácticas A, B y C): ver cuestionario.html, zona docente.</p>\n')
    b.append('  </section>\n')
    return "".join(b)


def VF(num, enunciado, puntaje="0.5"):
    return AP(num, f'"{enunciado}" ¿Verdadero o falso? Justifica brevemente.', puntaje)


# ------------------------------------------------------------------
# PRÁCTICA A — Tema 11
# ------------------------------------------------------------------
def practica_A_items():
    h = ""
    h += OM(1, "Ahorrar es:", ["gastar todo el sueldo cada mes.",
                               "la parte del ingreso que no se gasta y se reserva con un destino.",
                               "fiar en la bodega del barrio.",
                               "pagar la canasta del mes."], "0.5")
    h += OM(2, "Una meta de ahorro completa:", ["solo indica el monto.",
                                                "solo indica el plazo.",
                                                "indica monto, plazo y destino.",
                                                "no se calcula."], "0.5")
    h += OM(3, "Frente a la alcancía, la cuenta de ahorros:", ["no permite depósitos.",
                                                               "es más fácil de gastar por impulso.",
                                                               "no sirve para metas de mediano plazo.",
                                                               "protege el dinero y puede generar interés."], "0.5")
    h += OM(4, "El interés simple de S/100 al 2% mensual durante 3 meses es:", ["S/6.", "S/2.", "S/20.", "S/60."], "0.5")
    h += OM(5, "El presupuesto se elabora:", ["después de gastar.", "solo en diciembre.",
                                              "antes de gastar y se revisa cada periodo.",
                                              "cuando aparece la deuda."], "0.5")
    h += OM(6, "El fondo de emergencia:", ["financia los deseos del fin de semana.",
                                           "es la reserva solo para imprevistos urgentes.",
                                           "es el fiado de la bodega.",
                                           "se gasta cada mes."], "0.5")
    h += OM(7, "Si el balance del mes es déficit, antes de ahorrar la familia debe:", ["pedir fiado sin registro.",
                                                                                      "aumentar sus deseos.",
                                                                                      "esperar a que el déficit desaparezca solo.",
                                                                                      "recortar deseos hasta equilibrar el plan."], "0.5")
    h += OM(8, "'Ahorrar primero' significa:", ["separar la parte del ahorro apenas entra el ingreso.",
                                                "ahorrar lo que sobra al final del mes.",
                                                "ahorrar solo montos grandes.",
                                                "guardar todo en la alcancía."], "0.5")
    h += VF(9, "La alcancía es útil para iniciar el hábito, pero no protege el dinero ni genera interés.")
    h += VF(10, "El interés simple de un depósito es igual sin importar el tiempo transcurrido.")
    h += VF(11, "Una meta de ahorro completa indica monto, plazo y destino.")
    h += VF(12, "El fondo de emergencia puede usarse para los deseos del fin de semana.")
    h += AP(13, "Completa: El plan de ingresos y gastos elaborado antes de gastar se llama " + LINEA() + ".", "1")
    h += AP(14, "Completa: La parte del ingreso que no se gasta y se reserva se llama " + LINEA() + ".", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Presupuesto ( )</td><td>A. Plan previo de ingresos y gastos.</td></tr>'
           '<tr><td>2. Meta de ahorro ( )</td><td>B. Monto, plazo y destino.</td></tr>'
           '<tr><td>3. Cuenta de ahorros ( )</td><td>C. Depósito protegido con posible interés.</td></tr>'
           '<tr><td>4. Interés ( )</td><td>D. Ganancia del capital depositado.</td></tr>'
           '<tr><td>5. Fondo de emergencia ( )</td><td>E. Reserva solo para imprevistos.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Propina (S/)</th><th>Gastos (S/)</th><th>Ahorro (S/)</th><th>Acumulado (S/)</th></tr>\n'
              '        <tr><td>1</td><td>20</td><td>14</td><td>6</td><td>6</td></tr>'
              '<tr><td>2</td><td>20</td><td>12</td><td>8</td><td>14</td></tr>'
              '<tr><td>3</td><td>20</td><td>14</td><td>6</td><td>20</td></tr>'
              '<tr><td>4</td><td>20</td><td>12</td><td>8</td><td>28</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el plan de ahorro semanal de un estudiante y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Calcula el ahorro acumulado de las cuatro semanas. (1) (b) ¿Se alcanzó la meta de S/28 para los cuadernos? (0.5) (c) Si la meta fuera S/35, ¿qué ajuste propone con el gasto semanal? (0.5)</p>\n')
    h += AP(17, "Un estudiante recibe S/30 por semana: gasta S/12 en el recreo, S/8 en transporte y S/6 en golosinas. (a) Calcula su balance semanal. (1) (b) Si recorta las golosinas de S/6 a S/2, ¿cuánto ahorra por semana? (1.5) (c) ¿En cuántas semanas alcanza una meta de S/40 con ese ahorro? (0.5)", "3")
    h += AP(18, "La familia Vega tiene ingresos de S/900 y gastos de S/860, de los cuales S/120 son de deseo. Quiere ahorrar S/100 al mes para su fondo de emergencia. (a) Calcula el balance actual. (1) (b) Propón un ajuste que alcance el ahorro deseado sin tocar necesidades. (1) (c) Explica por qué el fondo de emergencia no debe financiarse reduciendo la canasta o el colegio. (1)", "3")
    h += AP(19, "¿Por qué la constancia de montos pequeños logra metas que los montos grandes esperados no alcanzan?", "1")
    h += AP(20, "Explica cómo el registro de gastos ayuda a proteger el fondo de emergencia.", "1")
    return h


SOL_A = [
    ("B", "El ahorro es la parte del ingreso no gastada; las otras opciones son gasto, deuda o compra."),
    ("C", "Meta completa: monto (cuánto), plazo (para cuándo) y destino (para qué)."),
    ("D", "La cuenta protege el dinero y puede generar interés; la alcancía inicia el hábito, pero no protege."),
    ("A", "100 × 0.02 = S/2 por mes; por 3 meses: S/6."),
    ("C", "El presupuesto planifica antes de gastar y se revisa cada periodo con el gasto real."),
    ("B", "El fondo de emergencia es la reserva para imprevistos: medicina, reparación, traslado."),
    ("D", "El déficit se corrige recortando deseos; solo después se retoma el ahorro."),
    ("A", "Ahorrar primero separa el ahorro al recibir el ingreso; el resto se gasta."),
    ("V", "La alcancía enseña el hábito; la protección y el interés los ofrece la cuenta."),
    ("F", "El interés simple depende del tiempo. Corrección: a mayor tiempo, mayor interés acumulado."),
    ("V", "Monto, plazo y destino completan la meta y permiten calcular el ahorro periódico."),
    ("F", "Es solo para imprevistos. Corrección: los deseos se cubren con la parte de ocio del presupuesto, nunca con el fondo."),
    ("presupuesto", "Plan previo de ingresos y gastos del periodo."),
    ("ahorro", "Parte del ingreso no gastada y reservada."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Presupuesto (A), meta (B), cuenta (C), interés (D), fondo (E). Cada letra se usa una sola vez."),
    ("(a) 6 + 8 + 6 + 8 = S/28; (b) sí, la meta se alcanzó en la semana 4; (c) recortar S/7 de los deseos semanales (por ejemplo, de S/14 a S/7 de gasto) para añadir S/7 más en una semana",
     "(a) Se suman los ahorros de las cuatro semanas. (b) El acumulado de la semana 4 es S/28: meta cumplida. (c) Cualquier ajuste equivalente sobre deseos que libere S/7."),
    ("Respuesta esperada",
     "(a) 30 − (12 + 8 + 6) = S/4. (b) Recortar golosinas libera S/4: ahorro semanal de S/8. (c) 40 ÷ 8 = 5 semanas."),
    ("Respuesta esperada",
     "(a) 900 − 860 = +S/60 (superávit). (b) Falta S/40: reducir los deseos de S/120 a S/80 deja el ahorro en S/100. (c) La canasta, la salud y el colegio sostienen la vida y el futuro: son prioritarios y no se recortan; el ajuste sale del deseo."),
    ("Respuesta esperada",
     "Los montos pequeños se sostienen por hábito y constancia; los montos grandes esperados dependen de ocasiones que no llegan o se gastan por impulso. La serie de depósitos constantes cruza la meta, como muestra la Figura 2 de la separata."),
    ("Respuesta esperada",
     "El registro revela cuánto se gasta en deseos y dónde se escapa el dinero; al verlo escrito, se comparan precios y se recorta el deseo, sin tocar el fondo reservado para emergencias. Se admite cualquier explicación equivalente."),
]

# ------------------------------------------------------------------
# PRÁCTICA B — Tema 11
# ------------------------------------------------------------------
def practica_B_items():
    h = ""
    h += OM(1, "Separar una parte del ingreso para un destino concreto se llama:", ["gastar.", "fiar.", "pagar.", "ahorrar."], "0.5")
    h += OM(2, "El primer paso del presupuesto es:", ["registrar los ingresos esperados del periodo.",
                                                     "listar los deseos del mes.",
                                                     "pedir prestado al barrio.",
                                                     "gastar y ver cuánto queda."], "0.5")
    h += OM(3, "Una meta de ahorro con monto, plazo y destino es útil porque:", ["suena bien en la clase.",
                                                                                 "permite calcular el ahorro periódico necesario.",
                                                                                 "la exige la alcancía.",
                                                                                 "elimina los gastos fijos."], "0.5")
    h += OM(4, "El interés simple de S/150 al 2% mensual durante 2 meses es:", ["S/3.", "S/9.", "S/6.", "S/15."], "0.5")
    h += OM(5, "'Ahorrar primero' significa:", ["ahorrar lo que sobra al final del mes.",
                                                "separar el ahorro al recibir el ingreso.",
                                                "gastar primero y ver después.",
                                                "ahorrar solo en diciembre."], "0.5")
    h += OM(6, "El fiado del barrio:", ["es una forma de ahorro.",
                                        "genera interés automático.",
                                        "no afecta al presupuesto.",
                                        "es crédito informal que exige registro para no perder la cuenta."], "0.5")
    h += OM(7, "Para una meta de seis meses conviene:", ["una cuenta de ahorros que protege el dinero.",
                                                         "la alcancía de casa.",
                                                         "el fiado de la bodega.",
                                                         "gastar todo al inicio."], "0.5")
    h += OM(8, "El fondo de emergencia:", ["se usa cada mes para deseos.",
                                           "es el ahorro de la propina.",
                                           "se toca solo ante necesidades urgentes.",
                                           "se usa para fiar a los vecinos."], "0.5")
    h += VF(9, "La alcancía protege el dinero mejor que una cuenta de ahorros.")
    h += VF(10, "El ahorro acumulado se calcula multiplicando el ahorro periódico por el número de periodos.")
    h += VF(11, "Si el presupuesto tiene déficit, conviene recortar primero las necesidades.")
    h += VF(12, "Registrar los gastos pequeños revela dinero que puede convertirse en ahorro.")
    h += AP(13, "Completa: El objetivo de ahorro definido con monto, plazo y destino es la " + LINEA() + ".", "1")
    h += AP(14, "Completa: El " + LINEA() + " es el plan de ingresos y gastos elaborado antes de gastar.", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Presupuesto ( )</td><td>A. Ahorro solo para imprevistos.</td></tr>'
           '<tr><td>2. Meta de ahorro ( )</td><td>B. Plan previo de ingresos y gastos.</td></tr>'
           '<tr><td>3. Cuenta de ahorros ( )</td><td>C. Monto, plazo y destino.</td></tr>'
           '<tr><td>4. Fondo de emergencia ( )</td><td>D. Depósito protegido con posible interés.</td></tr>'
           '<tr><td>5. Interés ( )</td><td>E. Ganancia del capital depositado.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Mes</th><th>Ingresos (S/)</th><th>Gastos (S/)</th><th>Ahorro del mes (S/)</th><th>Acumulado (S/)</th></tr>\n'
              '        <tr><td>1</td><td>900</td><td>860</td><td>40</td><td>40</td></tr>'
              '<tr><td>2</td><td>900</td><td>850</td><td>50</td><td>90</td></tr>'
              '<tr><td>3</td><td>900</td><td>870</td><td>30</td><td>120</td></tr>'
              '<tr><td>4</td><td>900</td><td>860</td><td>40</td><td>160</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el plan de ahorro mensual de la familia Luna (meta: S/80) y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Comprueba el ahorro acumulado de los cuatro meses. (1) (b) ¿En qué mes la familia cruza la meta de S/80? (0.5) (c) Al final quedan S/80 sobre la meta: ¿qué uso les darías? (0.5)</p>\n')
    h += AP(17, "Un estudiante recibe S/40 por semana: gasta S/15 en el recreo, S/10 en transporte y S/9 en recargas. (a) Calcula su balance semanal. (1) (b) ¿En cuántas semanas alcanza una meta de S/36 con ese ahorro? (1.5) (c) Si recorta las recargas de S/9 a S/3, ¿cuánto ahorra por semana y en cuántas semanas alcanza la misma meta? (0.5)", "3")
    h += AP(18, "La familia Salas tiene ingresos de S/1,000 y gastos de S/940, de los cuales S/180 son de deseo. Quiere ahorrar S/100 al mes para su fondo de emergencia. (a) Calcula el balance actual. (1) (b) Propón un ajuste que alcance el ahorro sin tocar necesidades. (1) (c) ¿Dónde conviene guardar ese fondo y por qué? (1)", "3")
    h += AP(19, "¿Por qué el fiado sin registro rompe el presupuesto aunque parezca una ayuda?", "1")
    h += AP(20, "Explica la diferencia entre 'ahorrar primero' y 'ahorrar lo que sobra'.", "1")
    return h


SOL_B = [
    ("D", "Ahorrar es separar una parte del ingreso con un destino; gastar, fiar y pagar son salidas."),
    ("A", "El presupuesto comienza registrando los ingresos esperados; luego lista los gastos por prioridad."),
    ("B", "Con monto, plazo y destino se calcula el ahorro periódico: monto ÷ periodos del plazo."),
    ("C", "150 × 0.02 = S/3 por mes; por 2 meses: S/6."),
    ("B", "Ahorrar primero separa el ahorro como compromiso fijo al recibir el ingreso."),
    ("D", "El fiado es crédito informal: sin registro, las deudas se olvidan y rompen el plan."),
    ("A", "Un plazo de seis meses exige protección e interés posibles: la cuenta; la alcancía es para el hábito inicial."),
    ("C", "El fondo de emergencia permanece intacto hasta que exista una emergencia real."),
    ("F", "Es al revés. Corrección: la cuenta protege el dinero; la alcancía está a la vista y se rompe con facilidad."),
    ("V", "Ahorro acumulado = ahorro periódico × número de periodos."),
    ("F", "Es lo contrario. Corrección: primero se recortan los deseos; las necesidades son prioritarias."),
    ("V", "Los gastos pequeños frecuentes son la fuente más común de ahorro descubierto."),
    ("meta", "Objetivo con monto, plazo y destino."),
    ("presupuesto", "Plan previo de ingresos y gastos del periodo."),
    ("1-B; 2-C; 3-D; 4-A; 5-E", "Presupuesto (B), meta (C), cuenta (D), fondo (A), interés (E). Cada letra se usa una sola vez."),
    ("(a) 40 + 50 + 30 + 40 = S/160; (b) en el mes 2, con S/90; (c) destinados al fondo de emergencia o adelantar la siguiente meta",
     "(a) Se comprueba sumando los ahorros mensuales. (b) El acumulado del mes 2 (S/90) supera S/80. (c) Cualquier destino razonable: fondo de emergencia, metas escolares o capital del negocio familiar."),
    ("Respuesta esperada",
     "(a) 40 − (15 + 10 + 9) = S/6. (b) 36 ÷ 6 = 6 semanas. (c) Recortar recargas libera S/6: ahorro de S/12; 36 ÷ 12 = 3 semanas."),
    ("Respuesta esperada",
     "(a) 1,000 − 940 = +S/60. (b) Falta S/40: reducir deseos de S/180 a S/140 deja el ahorro en S/100. (c) En una cuenta de ahorros: protege el dinero, puede generar interés y el retiro exige tiempo, lo que frena el gasto impulsivo."),
    ("Respuesta esperada",
     "Cada fiado es una deuda pendiente que no se anota; al acumularse, el presupuesto del mes siguiente ya está gastado antes de empezar, y el ahorro planeado desaparece."),
    ("Respuesta esperada",
     "Ahorrar primero separa el ahorro al inicio del periodo como decisión fija; ahorrar lo que sobra deja el ahorro al final, cuando normalmente no queda nada. La primera convierte el ahorro en compromiso; la segunda, en casualidad."),
]

# ------------------------------------------------------------------
# PRÁCTICA C — Tema 11
# ------------------------------------------------------------------
def practica_C_items():
    h = ""
    h += OM(1, "El ahorro del periodo se calcula:", ["sumando los gastos del mes.",
                                                     "dividiendo los ingresos entre los deseos.",
                                                     "restándole a los ingresos los gastos.",
                                                     "multiplicando la propina por las semanas."], "0.5")
    h += OM(2, "La regla orientativa sugiere destinar al ahorro aproximadamente:", ["la mitad del ingreso.",
                                                                                    "todo el ingreso.",
                                                                                    "un tercio del ingreso.",
                                                                                    "una quinta parte del ingreso."], "0.5")
    h += OM(3, "El interés simple de S/300 al 2% mensual por 3 meses es:", ["S/18.", "S/6.", "S/9.", "S/60."], "0.5")
    h += OM(4, "La cuenta de ahorros frente a la alcancía:", ["no permite depósitos.",
                                                              "puede generar interés y protege el dinero.",
                                                              "es más vulnerable al gasto impulsivo.",
                                                              "no sirve para metas de mediano plazo."], "0.5")
    h += OM(5, "El presupuesto se revisa:", ["cada periodo, comparando el plan con el gasto real.",
                                             "nunca, porque ya quedó escrito.",
                                             "solo en enero.",
                                             "después de tres años."], "0.5")
    h += OM(6, "Un fondo de emergencia bien administrado:", ["se gasta cada mes en deseos.",
                                                             "paga los fiados del barrio.",
                                                             "se mantiene intacto hasta que exista una emergencia real.",
                                                             "se confunde con el ahorro de la propina."], "0.5")
    h += OM(7, "Si el ahorro semanal es S/8, la meta de S/56 se alcanza en:", ["6 semanas.", "7 semanas.", "8 semanas.", "9 semanas."], "0.5")
    h += OM(8, "'Ahorrar primero' funciona porque:", ["los deseos se agrandan.",
                                                      "el ingreso sube solo.",
                                                      "sobra más dinero cada mes sin plan.",
                                                      "el ahorro queda asegurado antes de gastar el resto."], "0.5")
    h += VF(9, "Una meta de ahorro completa indica monto, plazo y destino.")
    h += VF(10, "El fiado sin registro no afecta al presupuesto familiar.")
    h += VF(11, "El interés simple se calcula multiplicando el depósito por la tasa y por el tiempo.")
    h += VF(12, "Para metas de largo plazo, la alcancía es la mejor opción de guardado.")
    h += AP(13, "Completa: El dinero reservado solo para imprevistos urgentes es el " + LINEA() + ".", "1")
    h += AP(14, "Completa: El " + LINEA() + " simple se calcula con el depósito, la tasa y el tiempo.", "1")
    rel = ('      <table class="datos">\n'
           '        <tr><th style="width:52%;">Columna A</th><th>Columna B</th></tr>\n'
           '        <tr><td>1. Ahorro acumulado ( )</td><td>A. Ahorro periódico × número de periodos.</td></tr>'
           '<tr><td>2. Alcancía ( )</td><td>B. Inicia el hábito de guardar en casa.</td></tr>'
           '<tr><td>3. Cuenta de ahorros ( )</td><td>C. Protege y puede generar interés.</td></tr>'
           '<tr><td>4. Presupuesto ( )</td><td>D. Plan de ingresos y gastos antes de gastar.</td></tr>'
           '<tr><td>5. Gasto impulsivo ( )</td><td>E. Compra sin planificación por un deseo.</td></tr>\n'
           '      </table>\n')
    h += AP(15, "Relaciona las columnas. Escribe en el paréntesis la letra correcta; cada letra se usa una sola vez.", "2", "\n" + rel)
    interp = ('      <table class="datos">\n'
              '        <tr><th>Semana</th><th>Propina (S/)</th><th>Ahorro (S/)</th><th>Acumulado (S/)</th></tr>\n'
              '        <tr><td>1</td><td>25</td><td>10</td><td>10</td></tr>'
              '<tr><td>2</td><td>25</td><td>15</td><td>25</td></tr>'
              '<tr><td>3</td><td>25</td><td>10</td><td>35</td></tr>'
              '<tr><td>4</td><td>25</td><td>20</td><td>55</td></tr>'
              '<tr><td>5</td><td>25</td><td>15</td><td>70</td></tr>'
              '<tr><td>6</td><td>25</td><td>20</td><td>90</td></tr>\n'
              '      </table>\n')
    h += AP(16, "Observa el plan de ahorro del estudiante Ríos para su casco de bicicleta (meta de etapa: S/90) y responde. (Datos hipotéticos.)", "2", "\n" + interp +
            '      <p>(a) Comprueba el acumulado de la semana 6. (1) (b) ¿En qué semana cruza la meta intermedia de S/55? (0.5) (c) Propón un ajuste para cruzar S/90 una semana antes. (0.5)</p>\n')
    h += AP(17, "Un estudiante recibe S/30 por semana: gasta S/14 en el recreo, S/8 en transporte y S/4 en golosinas. (a) Calcula su balance semanal. (1) (b) Recortar las golosinas a S/2 y comparar precios del recreo libera S/6: ¿cuánto ahorra por semana? (1.5) (c) ¿En cuántas semanas alcanza una meta de S/50? (0.5)", "3")
    h += AP(18, "La familia Luna tiene ingresos de S/850 y gastos de S/810, de los cuales S/120 son de deseo. Quiere ahorrar S/60 al mes para la caja escolar. (a) Calcula el balance actual. (1) (b) Propón el ajuste necesario sin tocar necesidades. (1) (c) ¿Conviene alcancía o cuenta de ahorros para esta meta de cinco meses? Justifica. (1)", "3")
    h += AP(19, "¿Por qué el fondo de emergencia debe permanecer intacto hasta que exista una emergencia?", "1")
    h += AP(20, "Diferencia una meta de corto plazo y una de largo plazo con metas tuyas, y explica cómo cambia la constancia que exige cada una.", "1")
    return h


SOL_C = [
    ("C", "Ahorro del periodo = ingresos − gastos; lo demás mezcla operaciones que no corresponden."),
    ("D", "La regla orientativa: cerca de la mitad necesidades, un tercio deseos, una quinta parte ahorro."),
    ("A", "300 × 0.02 = S/6 por mes; por 3 meses: S/18."),
    ("B", "La cuenta protege el dinero y puede generar interés; la alcancía no."),
    ("A", "El presupuesto se compara cada periodo con el gasto real y se corrige."),
    ("C", "El fondo de emergencia permanece reservado hasta la urgencia real."),
    ("B", "56 ÷ 8 = 7 semanas."),
    ("D", "Ahorrar primero asegura el ahorro antes de decidir el resto del gasto."),
    ("V", "Monto, plazo y destino completan la meta."),
    ("F", "Sí afecta. Corrección: cada fiado es una deuda pendiente que compromete el presupuesto siguiente."),
    ("V", "Interés simple = depósito × tasa × tiempo."),
    ("F", "Es al revés. Corrección: para el largo plazo conviene la cuenta de ahorros, que protege y puede generar interés."),
    ("fondo de emergencia", "Reserva solo para imprevistos urgentes."),
    ("interés", "Ganancia del capital depositado."),
    ("1-A; 2-B; 3-C; 4-D; 5-E", "Ahorro acumulado (A), alcancía (B), cuenta (C), presupuesto (D), gasto impulsivo (E). Cada letra se usa una sola vez."),
    ("(a) 10 + 15 + 10 + 20 + 15 + 20 = S/90; (b) en la semana 4, con S/55; (c) añadir S/5 por semana de ahorro (por ejemplo recortando deseos) para cruzar S/90 en la semana 5",
     "(a) La suma de los ahorros semanales coincide con el acumulado final. (b) El acumulado de la semana 4 es S/55. (c) Cualquier ajuste equivalente que libere al menos S/5 semanales."),
    ("Respuesta esperada",
     "(a) 30 − (14 + 8 + 4) = S/4. (b) El recorte libera S/6: ahorro semanal de S/10. (c) 50 ÷ 10 = 5 semanas."),
    ("Respuesta esperada",
     "(a) 850 − 810 = +S/40. (b) Falta S/20: reducir deseos de S/120 a S/100 deja el ahorro en S/60. (c) Cuenta de ahorros: plazo de cinco meses (mediano plazo) exige protección y posible interés; la alcancía tienta al gasto impulsivo."),
    ("Respuesta esperada",
     "Si el fondo se gasta en deseos, cuando llegue la emergencia real (una medicina, una reparación) no existirá la reserva y la familia recurriría a deudas o a recortar necesidades."),
    ("Respuesta esperada",
     "Corto plazo: días o semanas (un cuaderno): constancia inmediata. Largo plazo: años (los estudios superiores): depósitos constantes y paciencia. Se admite cualquier ejemplo propio equivalente."),
]

# ------------------------------------------------------------------
# APUNTES DE PIZARRA — Tema 11
# ------------------------------------------------------------------
def figura1_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 1. Mapa conceptual: del plan a la meta.</strong> El presupuesto ordena los ingresos; los gastos se atienden por prioridad (primero necesidad, después deseo); la parte reservada se convierte en ahorro y el ahorro, con constancia, alcanza la meta definida con monto, plazo y destino. Esquema ilustrativo elaborado para la clase.</figcaption>
      <svg width="780" height="400" viewBox="0 0 780 400" role="img" aria-label="Mapa conceptual de presupuesto y ahorro">
        <defs>
          <marker id="m11c" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#1f3a5f"/>
          </marker>
        </defs>
        <rect x="270" y="14" width="240" height="42" rx="8" fill="#f1f6f1" stroke="#3c6e3c" stroke-width="1.8"/>
        <text x="390" y="40" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13.5" font-weight="bold" fill="#3c6e3c">INGRESOS DEL PERIODO</text>
        <line x1="390" y1="56" x2="390" y2="92" stroke="#3c6e3c" stroke-width="1.8" marker-end="url(#m11c)"/>
        <rect x="250" y="94" width="280" height="64" rx="10" fill="#eef2f7" stroke="#1f3a5f" stroke-width="2"/>
        <text x="390" y="122" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" font-weight="bold" fill="#1f3a5f">PRESUPUESTO</text>
        <text x="390" y="144" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#20242c">plan antes de gastar, revisado cada periodo</text>
        <line x1="330" y1="158" x2="240" y2="196" stroke="#7a1e1e" stroke-width="1.8" marker-end="url(#m11c)"/>
        <line x1="450" y1="158" x2="540" y2="196" stroke="#5b3d86" stroke-width="1.8" marker-end="url(#m11c)"/>
        <rect x="40" y="198" width="280" height="86" rx="8" fill="#fdf4f4" stroke="#7a1e1e" stroke-width="1.6"/>
        <text x="180" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#7a1e1e">GASTOS (por prioridad)</text>
        <text x="180" y="240" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">primero: necesidad (canasta, luz, colegio)</text>
        <text x="180" y="256" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">después: deseo (recreo, fiestas)</text>
        <text x="180" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">fijos se reservan; variables se vigilan</text>
        <rect x="460" y="198" width="280" height="56" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="600" y="220" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">AHORRO (se reserva primero)</text>
        <text x="600" y="240" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">alcancía para empezar; cuenta para proteger</text>
        <line x1="600" y1="254" x2="600" y2="286" stroke="#5b3d86" stroke-width="1.8" marker-end="url(#m11c)"/>
        <rect x="470" y="288" width="260" height="50" rx="8" fill="#f4f1f9" stroke="#5b3d86" stroke-width="1.6"/>
        <text x="600" y="308" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12.5" font-weight="bold" fill="#5b3d86">META: monto · plazo · destino</text>
        <text x="600" y="326" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">ahorro periódico × periodos = meta</text>
        <line x1="180" y1="284" x2="300" y2="330" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m11c)"/>
        <line x1="470" y1="340" x2="330" y2="340" stroke="#1f3a5f" stroke-width="1.6" marker-end="url(#m11c)"/>
        <rect x="100" y="316" width="230" height="50" rx="8" fill="#eef2f7" stroke="#1f3a5f" stroke-width="1.6"/>
        <text x="215" y="336" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#1f3a5f">BALANCE = ingresos − gastos</text>
        <text x="215" y="354" text-anchor="middle" font-family="Segoe UI, Arial" font-size="10.5" fill="#20242c">positivo permite ahorrar; déficit se corrige con deseos</text>
        <text x="390" y="388" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#4a5361">Interés simple = depósito × tasa × tiempo (para el ahorro en cuenta)</text>
      </svg>
    </figure>'''

def figura2_apu():
    return '''<figure class="grafico">
      <figcaption><strong>Figura 2. El ahorro acumulado, dibujado paso a paso.</strong> Cómo dibujarlo: (1) ejes: soles (vertical) y semanas (horizontal); (2) barras del acumulado: 7, 14, 21, 28, 35 y 42; (3) línea punteada de la meta (S/40); (4) leer el cruce: la meta se alcanza en la semana 6. Interpretación: la constancia vence al impulso. Datos de estudio.</figcaption>
      <svg width="700" height="330" viewBox="0 0 700 330" role="img" aria-label="Ahorro acumulado para la pizarra">
        <defs>
          <marker id="m11d" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L7,3 L0,6 z" fill="#20242c"/>
          </marker>
        </defs>
        <line x1="70" y1="270" x2="640" y2="270" stroke="#20242c" stroke-width="1.6" marker-end="url(#m11d)"/>
        <line x1="70" y1="270" x2="70" y2="40" stroke="#20242c" stroke-width="1.6" marker-end="url(#m11d)"/>
        <text x="60" y="46" text-anchor="start" font-family="Segoe UI, Arial" font-size="10.5" fill="#4a5361">paso 1: ejes</text>
        <text x="340" y="304" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" fill="#20242c">Ahorro acumulado semana a semana (datos de estudio)</text>
        <rect x="100" y="235" width="52" height="35" fill="#5b3d86"/>
        <rect x="180" y="200" width="52" height="70" fill="#5b3d86"/>
        <rect x="260" y="165" width="52" height="105" fill="#5b3d86"/>
        <rect x="340" y="130" width="52" height="140" fill="#5b3d86"/>
        <rect x="420" y="95" width="52" height="175" fill="#5b3d86"/>
        <rect x="500" y="60" width="52" height="210" fill="#5b3d86"/>
        <text x="126" y="228" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">7</text>
        <text x="206" y="193" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">14</text>
        <text x="286" y="158" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">21</text>
        <text x="366" y="123" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">28</text>
        <text x="446" y="88" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">35</text>
        <text x="526" y="53" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#5b3d86">42</text>
        <text x="126" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">paso 2: S1</text>
        <text x="206" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">S2</text>
        <text x="286" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">S3</text>
        <text x="366" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">S4</text>
        <text x="446" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">S5</text>
        <text x="526" y="288" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#20242c">S6</text>
        <line x1="70" y1="70" x2="640" y2="70" stroke="#8b97a8" stroke-width="1" stroke-dasharray="5,4"/>
        <text x="640" y="65" text-anchor="end" font-family="Segoe UI, Arial" font-size="11" fill="#4a5361">paso 3: meta S/40</text>
        <text x="90" y="322" text-anchor="start" font-family="Segoe UI, Arial" font-size="11.5" fill="#3c6e3c">paso 4: el cruce ocurre en la semana 6 — leer la lección: constancia alcanza metas</text>
      </svg>
    </figure>'''

def apuntes_body():
    b = ['  <section class="parte parte-primera" id="apuntes">\n']
    b.append('    <h2 class="parte-titulo">APUNTES DE PIZARRA</h2>\n')
    b.append('    <div class="nota-parte">\n')
    b.append('      <p><strong>Material de apoyo docente.</strong> Este documento organiza lo que el docente lleva a la pizarra durante la clase del Tema 11: la secuencia sugerida con apuntes por checks, el mapa conceptual del tema, los gráficos esenciales para dibujar en la pizarra y las tablas cortas comparativas. No sustituye a la separata: el estudiante estudia con separata.html, practica con cuestionario.html y se evalúa con practica_A.html, practica_B.html o practica_C.html.</p>\n')
    b.append('    </div>\n')
    b.append('    <h3>1. Secuencia de la clase y apuntes por checks</h3>\n')
    b.append('    <p>Cada casilla corresponde a un punto que el docente desarrolla en la pizarra y marca al cerrar el bloque. Los tiempos son orientativos y se ajustan al ritmo de la sección.</p>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 1. Guion de la clase por bloques (apuntes por checks)</caption>\n')
    b.append('      <tr><th style="width:16%;">Bloque</th><th>Puntos a desarrollar en la pizarra</th><th style="width:11%;">Marca al cerrar</th></tr>\n')
    guion = [
        ("Apertura<br>(5 min)",
         '☐ Pregunta detonadora: "¿Qué harías con S/10 extra cada semana?" Concluir: gastarlos todos o reservar una parte es una decisión económica.<br>'
         '☐ Conectar con el tema anterior: ingresos − gastos = balance; hoy el balance positivo se convierte en ahorro.<br>'
         '☐ Anunciar el tema: presupuesto, ahorro y metas con monto, plazo y destino.'),
        ("Bloque 1<br>(12 min)",
         '☐ Pasos del presupuesto en la pizarra: ingresos, gastos por prioridad, balance previsto y ajuste.<br>'
         '☐ Dibujar la regla orientativa (separata, Figura 1): la mitad necesidades, un tercio deseos, una quinta parte ahorro.<br>'
         '☐ Subrayar: el presupuesto se revisa cada periodo comparándolo con el gasto real.'),
        ("Bloque 2<br>(13 min)",
         '☐ Definir el ahorro: la parte del ingreso que no se gasta; regla de oro: ahorrar primero.<br>'
         '☐ Metas de ahorro: monto, plazo y destino; ejemplos de corto, mediano y largo plazo de la sección.<br>'
         '☐ Calcular juntos: ahorro semanal S/6, meta S/48 → 8 semanas.'),
        ("Bloque 3<br>(12 min)",
         '☐ Alcancía frente a cuenta de ahorros: protección, interés y freno al impulso (Tabla 4).<br>'
         '☐ Interés simple en la pizarra: 200 × 0.02 × 4 = S/16; total S/216.<br>'
         '☐ Fondo de emergencia: reserva separada que solo se toca ante urgencias.'),
        ("Bloque 4<br>(9 min)",
         '☐ Obstáculos: gasto impulsivo, fiado sin registro, "ahorrar lo que sobra".<br>'
         '☐ Dibujar el ahorro acumulado (Figura 2 de este documento) y leer el cruce de la meta.<br>'
         '☐ Aplicar a Piura: Caja Piura, la caja escolar de enero y el ahorro de los artesanos de Catacaos.'),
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
    b.append('    <p>Uso en pizarra: dibujar primero la caja del presupuesto y preguntar de dónde vienen los ingresos y a dónde deben ir primero; completar las ramas con participación de la sección. Encerrar "ahorro periódico × periodos" en un recuadro doble: es la operación que más se olvida al definir metas.</p>\n')
    b.append('    <h3>3. Gráficos esenciales para la pizarra</h3>\n')
    b.append(figura2_apu())
    b.append('\n')
    b.append('    <p>Indicación de dibujo: hacer participar a la sección en cada suma (7, 14, 21…) y preguntar qué pasaría si el estudiante abandona el ahorro en la semana 2 (la línea de la meta nunca se cruza). Cerrar preguntando qué deseo recortarían para asegurar la semana siguiente.</p>\n')
    b.append('    <h3>4. Tablas cortas para copiar en la pizarra</h3>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 2. Pasos del presupuesto (versión corta)</caption>\n')
    b.append('<tr><th style="width:14%;">Paso</th><th style="width:86%;">Qué hacer</th></tr>\n')
    for paso, txt in [("1", "Registrar los ingresos esperados del periodo."),
                      ("2", "Listar los gastos: primero necesidades, después deseos."),
                      ("3", "Calcular el balance previsto: ingresos − gastos."),
                      ("4", "Separar el ahorro de la meta: ahorrar primero."),
                      ("5", "Registrar y revisar cada periodo, y ajustar.")]:
        b.append(f'<tr><td>{paso}</td><td>{txt}</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 3. Metas de ahorro por horizonte (versión corta)</caption>\n')
    b.append('<tr><th style="width:22%;">Horizonte</th><th style="width:30%;">Plazo</th><th style="width:48%;">Ejemplo</th></tr>\n')
    b.append('<tr><td>Corto plazo</td><td>Días o semanas</td><td>Un cuaderno, un regalo</td></tr>\n')
    b.append('<tr><td>Mediano plazo</td><td>Meses</td><td>La campaña escolar, un pasaje</td></tr>\n')
    b.append('<tr><td>Largo plazo</td><td>Años</td><td>Los estudios superiores, un negocio</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 4. Alcancía y cuenta de ahorros (versión corta)</caption>\n')
    b.append('<tr><th style="width:28%;">Aspecto</th><th style="width:36%;">Alcancía</th><th style="width:36%;">Cuenta de ahorros</th></tr>\n')
    b.append('<tr><td>¿Protege?</td><td>Poco</td><td>Sí</td></tr>\n')
    b.append('<tr><td>¿Genera interés?</td><td>No</td><td>Puede generarlo</td></tr>\n')
    b.append('<tr><td>Uso</td><td>Iniciar el hábito</td><td>Metas medianas y largas, fondo de emergencia</td></tr>\n')
    b.append('</table>\n')
    b.append('    <table class="datos">\n')
    b.append('      <caption>Tabla 5. La regla orientativa (versión corta)</caption>\n')
    b.append('<tr><th style="width:26%;">Parte del ingreso</th><th style="width:22%;">Proporción</th><th style="width:52%;">Destino</th></tr>\n')
    b.append('<tr><td>Necesidades</td><td>Cerca de la mitad</td><td>Canasta, luz y agua, colegio, salud</td></tr>\n')
    b.append('<tr><td>Deseos</td><td>Un tercio</td><td>Recreo, fiestas, caprichos</td></tr>\n')
    b.append('<tr><td>Ahorro</td><td>Una quinta parte</td><td>Metas e imprevistos: se separa primero</td></tr>\n')
    b.append('</table>\n')
    b.append('    <h3>5. Errores frecuentes y preguntas para la clase</h3>\n')
    b.append('    <p>Checks de puntos que el docente debe corregir o enfatizar durante la explicación:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Confundir la alcancía con la cuenta de ahorros. Corrección: la alcancía inicia el hábito; la cuenta protege y puede generar interés.</li>\n')
    b.append('      <li>☐ Ahorrar lo que sobra. Corrección: ahorrar primero, al recibir el ingreso.</li>\n')
    b.append('      <li>☐ Usar el fondo de emergencia para deseos. Corrección: el fondo solo se toca ante imprevistos reales.</li>\n')
    b.append('      <li>☐ Definir metas sin plazo ni destino. Corrección: monto, plazo y destino permiten calcular el ahorro periódico.</li>\n')
    b.append('      <li>☐ Olvidar registrar el fiado. Corrección: cada fiado es una deuda pendiente que compromete el presupuesto siguiente.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <p>Preguntas para promover el razonamiento (usar una o dos por clase):</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ ¿Qué meta de mediano plazo tendrías tú y cuánto necesitas ahorrar por semana?</li>\n')
    b.append('      <li>☐ ¿Por qué el ahorro de S/6 semanal cruza la meta aunque parezca pequeño?</li>\n')
    b.append('      <li>☐ ¿Qué conviene a una familia de vendedores del mercado: alcancía o cuenta? ¿Por qué?</li>\n')
    b.append('      <li>☐ La caja para la campaña escolar de enero, ¿es fondo de emergencia o meta de ahorro? ¿Por qué?</li>\n')
    b.append('      \n    </ul>\n')
    b.append('    <h3>6. Cierre: lista de cotejo del aprendizaje</h3>\n')
    b.append('    <p>Al terminar la clase, el estudiante debe poder:</p>\n')
    b.append('    <ul style="list-style:none;padding-left:4px;">\n')
    b.append('      <li>☐ Elaborar un presupuesto simple ordenado por prioridades y revisarlo cada periodo.</li>\n')
    b.append('      <li>☐ Definir una meta de ahorro con monto, plazo y destino, y calcular el ahorro periódico.</li>\n')
    b.append('      <li>☐ Calcular el ahorro acumulado y el interés simple básico: depósito × tasa × tiempo.</li>\n')
    b.append('      <li>☐ Comparar la alcancía y la cuenta de ahorros y elegir según el plazo de la meta.</li>\n')
    b.append('      <li>☐ Explicar el hábito de ahorrar primero y el uso correcto del fondo de emergencia.</li>\n')
    b.append('      \n    </ul>\n')
    b.append('  </section>\n')
    return "".join(b)


# ------------------------------------------------------------------
# Ensamblaje y verificación rápida
# ------------------------------------------------------------------
def main():
    errores = []
    dist_cue = dist_letras([x[5] for x in __import__("generar_tema11").CUE_A])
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
    cue = cuerpos["cuestionario.html"]
    import re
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

    resumen = escribir(CARPETA, cuerpos)
    for k, v in resumen.items():
        print(f"{k}: {v} bytes")
    print("Tema 11 generado.")


if __name__ == "__main__":
    main()
