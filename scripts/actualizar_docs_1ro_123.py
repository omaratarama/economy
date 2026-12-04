#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Actualiza docs/registro_de_avances.md y 1RO_SECUNDARIA/TEMARIO.md con la
revisión al formato reducido de los temas 01-03 de 1.º (2026-12-04).
Determinista: verifica cada sustitución y aborta si no encuentra el texto."""
import re

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"

REG = BASE + "/docs/registro_de_avances.md"
TEM = BASE + "/1RO_SECUNDARIA/TEMARIO.md"

NOTA_01 = (" Revisión al formato reducido (2026-12-04, decisión del propietario): separata condensada "
           "de 11 a 9 apartados (desarrollo de 9 a 3 subsecciones, 2 cuadros comparativos, 1 esquema SVG, "
           "2 ejercicios resueltos, glosario de 10 términos y 3 referencias); cuestionario de 22 preguntas "
           "(10 marcar, 6 V o F, 6 completar; claves 2/3/2/3); prácticas A/B/C de 20 preguntas de 1 punto "
           "solo con marcar, V o F y completar (claves OM A2 B3 C3 D2; V o F 3V/3F; sin relacionar, "
           "interpretación, casos ni razonamiento). Reverificado con verificar_tema_v2.py (Tema 01 aprobado). "
           "Apuntes de pizarra sin cambios.")
NOTA_02 = (" Revisión al formato reducido (2026-12-04, decisión del propietario): separata condensada "
           "de 11 a 9 apartados (desarrollo en 3 subsecciones, cuadros «Necesidad y deseo» y «Necesidades "
           "naturales y sociales», 1 esquema SVG —pirámide de Maslow—, 2 ejercicios resueltos, glosario de "
           "10 términos y 3 referencias); cuestionario de 22 preguntas (10 marcar, 6 V o F, 6 completar; "
           "claves 3/3/2/2); prácticas A/B/C de 20 preguntas de 1 punto solo con marcar, V o F y completar "
           "(claves OM entre 2 y 3 por letra; V o F 3V/3F; sin relacionar, interpretación, casos ni "
           "razonamiento). Reverificado con verificar_tema_v2.py (Tema 02 aprobado). Apuntes de pizarra "
           "sin cambios.")
NOTA_03 = (" Revisión al formato reducido (2026-12-04, decisión del propietario): separata condensada "
           "de 11 a 9 apartados (desarrollo en 3 subsecciones, cuadros «Bien y servicio» y «Bien libre y "
           "bien económico», 1 esquema SVG, 2 ejercicios resueltos, glosario de 10 términos y 3 referencias); "
           "cuestionario de 22 preguntas (10 marcar, 6 V o F, 6 completar; claves 2/2/3/3); prácticas A/B/C "
           "de 20 preguntas de 1 punto solo con marcar, V o F y completar (claves OM entre 2 y 3 por letra; "
           "V o F 3V/3F; sin relacionar, interpretación, casos ni razonamiento). Reverificado con "
           "verificar_tema_v2.py (Tema 03 aprobado). Apuntes de pizarra sin cambios.")

SECCION_12 = """
## 12. Revisión al formato reducido de los temas 01 a 03 de 1.º de secundaria (2026-12-04)

Por instrucción del propietario («la información que estás colocando es demasiado extensa, vas a tener que reducir todo, además, los exámenes ahora los quiero solo de marcar, v o f y completar, nada de juicio crítico»), el proyecto adopta el **formato reducido**, documentado en `docs/estandares_de_evaluacion.md` y en el README (secciones 8 a 12):

- **Separata de nueve apartados con párrafos cortos:** introducción (dos párrafos), propósito (cuatro viñetas), desarrollo en tres subsecciones con dos párrafos cortos cada una, un esquema SVG con su figcaption, dos cuadros comparativos de tres filas, aplicaciones al Perú y a Piura (dos párrafos), dos ejercicios resueltos, síntesis de cinco viñetas, glosario de diez términos y tres referencias bibliográficas.
- **Cuestionario de estudio de 22 preguntas en tres bloques:** marcar la alternativa correcta (10), verdadero o falso (6, con 3 V y 3 F) y completar enunciados (6); el solucionario del docente queda en la zona docente del mismo archivo.
- **Prácticas calificadas A/B/C de 20 preguntas de 1 punto cada una:** 10 de marcar, 6 de V o F y 4 de completar; claves de marcar con dos o tres respuestas por letra. Quedan retirados de las evaluaciones los formatos de relacionar columnas, interpretación de tablas, ejercicios numéricos, análisis de casos y razonamiento (juicio crítico).
- **Instrumentos actualizados:** `scripts/verificar_tema_v2.py` verifica el formato reducido; `docs/plantillas/` (separata, cuestionario y práctica) se regeneraron con `scripts/regenerar_plantillas_1ro.py`; se crearon `scripts/ed_1ro_tpl.py` (constructores) y los generadores `scripts/revisar_1ro01.py`, `revisar_1ro02.py` y `revisar_1ro03.py`.
- **Resultado:** los temas 01, 02 y 03 de 1.º fueron regenerados y reverificados («Tema 01 aprobado», «Tema 02 aprobado», «Tema 03 aprobado»). El material del estudiante se redujo a menos de la mitad: la separata del tema 01 pasó de 51 KB a 23 KB, el cuestionario de 32 KB a 21 KB y cada práctica de 25 KB a 20 KB. Los apuntes de pizarra no se modifican en esta revisión.
- **Transición:** los demás temas del proyecto conservan el formato integral anterior hasta su regeneración progresiva por orden del propietario; la auditoría de grados con `verificar_tema_v2.py` solo debe aplicarse, por ahora, a los temas ya regenerados.
"""

# ---- registro: actualizar filas de los temas 01-03 de 1.º ----
texto = open(REG, encoding="utf-8").read()

PREFIJOS = {
    "01": "| 1.º de secundaria | 01 | Introducción a la Economía | Completado | 1RO_SECUNDARIA/01_INTRODUCCION_A_LA_ECONOMIA/ (separata.html, cuestionario.html, practica_A.html, practica_B.html, practica_C.html, apuntes_pizarra.html) | 2026-12-01 |",
    "02": "| 1.º de secundaria | 02 | Necesidades humanas y deseos | Completado | 1RO_SECUNDARIA/02_NECESIDADES_HUMANAS_Y_DESEOS/ (separata.html, cuestionario.html, practica_A.html, practica_B.html, practica_C.html, apuntes_pizarra.html) | 2026-12-01 |",
    "03": "| 1.º de secundaria | 03 | Bienes y servicios | Completado | 1RO_SECUNDARIA/03_BIENES_Y_SERVICIOS/ (separata.html, cuestionario.html, practica_A.html, practica_B.html, practica_C.html, apuntes_pizarra.html) | 2026-12-01 |",
}
NOTAS = {"01": NOTA_01, "02": NOTA_02, "03": NOTA_03}

for num, prefijo in PREFIJOS.items():
    assert prefijo in texto, f"prefijo no hallado en registro: tema {num}"
    texto = texto.replace(prefijo, prefijo.replace("2026-12-01", "2026-12-04"), 1)

# anexar la nota al final de cada fila (antes del cierre de la fila " |")
FINES = {
    "01": "y cuarto ejercicio resuelto añadido a la separata. Reverificado con verificar_tema_v2.py (aprobado). |",
    "02": "8. Ejercicios resueltos con 4 ejercicios). Reverificado con verificar_tema_v2.py (aprobado). |",
    "03": "Bibliografía verificada (Mankiw 2020; Parkin 2018; Samuelson y Nordhaus 2010). |",
}
for num, fin in FINES.items():
    assert fin in texto, f"fin de fila no hallado en registro: tema {num}"
    texto = texto.replace(fin, fin[:-2] + NOTAS[num] + " |", 1)

if "## 12. Revisión al formato reducido" not in texto:
    texto = texto.rstrip() + "\n" + SECCION_12

open(REG, "w", encoding="utf-8").write(texto)
print("registro_de_avances.md actualizado")

# ---- temario 1.º: filas 01-03 y observaciones del grado ----
tem = open(TEM, encoding="utf-8").read()
temas_tem = {
    "| 01 | Introducción a la Economía | `01_INTRODUCCION_A_LA_ECONOMIA` | seis archivos creados y verificados (2026-12-01) |":
        "| 01 | Introducción a la Economía | `01_INTRODUCCION_A_LA_ECONOMIA` | seis archivos creados y verificados (2026-12-01); regenerados en el formato reducido y reverificados (2026-12-04) |",
    "| 02 | Necesidades humanas y deseos | `02_NECESIDADES_HUMANAS_Y_DESEOS` | seis archivos creados y verificados (2026-12-01) |":
        "| 02 | Necesidades humanas y deseos | `02_NECESIDADES_HUMANAS_Y_DESEOS` | seis archivos creados y verificados (2026-12-01); regenerados en el formato reducido y reverificados (2026-12-04) |",
    "| 03 | Bienes y servicios | `03_BIENES_Y_SERVICIOS` | seis archivos creados y verificados (2026-12-01) |":
        "| 03 | Bienes y servicios | `03_BIENES_Y_SERVICIOS` | seis archivos creados y verificados (2026-12-01); regenerados en el formato reducido y reverificados (2026-12-04) |",
}
for viejo, nuevo in temas_tem.items():
    assert viejo in tem, f"fila no hallada en TEMARIO: {viejo[:40]}"
    tem = tem.replace(viejo, nuevo, 1)

VIEJA_OBS = "- Sin observaciones específicas de este grado al 2026-12-01. El grado cuenta con los 13 temas elaborados y verificados en la estructura de seis archivos. Las observaciones generales sobre el temario están registradas en `docs/registro_de_avances.md` y requieren autorización del propietario antes de cualquier cambio."
NUEVA_OBS = (VIEJA_OBS + "\n\n- 2026-12-04: por decisión del propietario, el material adopta el formato reducido (separata de nueve apartados; evaluaciones solo con marcar, V o F y completar). Los temas 01, 02 y 03 de este grado fueron regenerados y reverificados con `verificar_tema_v2.py`. Los temas 04 a 13 conservan el formato integral hasta su regeneración, por orden del propietario. Detalle en `docs/registro_de_avances.md`, sección 12.")
assert VIEJA_OBS in tem, "observaciones del grado no halladas en TEMARIO"
tem = tem.replace(VIEJA_OBS, NUEVA_OBS, 1)

open(TEM, "w", encoding="utf-8").write(tem)
print("TEMARIO.md de 1.º actualizado")
