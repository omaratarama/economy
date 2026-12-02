#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Actualiza TEMARIO.md de 2.º, docs/registro_de_avances.md y README.md
al estado de 24 temas completados tras desarrollar 2.º-07 y 2.º-11."""
BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"

FILA_07 = ("| 2.º de secundaria | 07 | Oferta | Completado | 2DO_SECUNDARIA/07_OFERTA/ "
           "(separata.html, cuestionario.html, practica_A.html, practica_B.html, practica_C.html, apuntes_pizarra.html) | 2026-12-02 | "
           "Elaborado en la estructura de seis archivos; verificación por script verificar_tema_v2.py aprobada. "
           "Separata con 11 apartados, 4 cuadros comparativos (demanda frente a oferta; determinantes de la oferta; "
           "movimiento a lo largo de la curva frente a desplazamiento; la oferta en mercados de Piura), 2 figuras SVG "
           "(curva de oferta del limón con tabla de estudio; desplazamiento de la curva O0-O1-O2) y 4 ejercicios resueltos. "
           "Cuestionario de 44 preguntas (claves 4/3/4/3); prácticas A/B/C de 20 preguntas y 20.0 puntos (claves 2/2/2/2). "
           "Ley de la oferta con ceteris paribus; movimiento y desplazamiento; determinantes (costos, tecnología, clima, "
           "número de vendedores, expectativas). Aplicaciones al Perú (campañas agrícolas, sanidad vegetal, riego tecnificado) "
           "y a Piura (mango de Chulucanas, limón del Bajo Piura, pescado de Paita, ferias del barrio). |")

FILA_11 = ("| 2.º de secundaria | 11 | Sistema financiero e intermediarios financieros | Completado | "
           "2DO_SECUNDARIA/11_SISTEMA_FINANCIERO_E_INTERMEDIARIOS_FINANCIEROS/ "
           "(separata.html, cuestionario.html, practica_A.html, practica_B.html, practica_C.html, apuntes_pizarra.html) | 2026-12-02 | "
           "Elaborado en la estructura de seis archivos; verificación por script verificar_tema_v2.py aprobada. "
           "Separata con 11 apartados, 4 cuadros comparativos (depósito frente a crédito; entidades del sistema financiero "
           "peruano; servicios del intermediario; situaciones de Piura), 2 figuras SVG (flujo de la intermediación con la "
           "supervisión de la SBS; entidades del sistema financiero peruano) y 4 ejercicios resueltos. Cuestionario de 44 "
           "preguntas (claves 3/4/3/4); prácticas A/B/C de 20 preguntas y 20.0 puntos (claves 2/2/2/2). Intermediación, "
           "depósito y crédito, interés como precio del dinero ajeno (profundización en el tema 12), papel del BCRP y de la "
           "SBS, Fondo de Seguro de Depósitos y reglas de seguridad frente a entidades no autorizadas. Aplicaciones al Perú "
           "(SBS, BCRP, Fondo de Seguro de Depósitos) y a Piura (Caja Piura, agencias del centro, pagos con QR en bodegas). |")

# --- TEMARIO.md (2DO)
p = BASE + "/2DO_SECUNDARIA/TEMARIO.md"
t = open(p, encoding="utf-8").read()
reps = [
    ("| 07 | Oferta | `07_OFERTA` | seis archivos (por crear) |",
     "| 07 | Oferta | `07_OFERTA` | seis archivos creados y verificados (2026-12-02) |"),
    ("| 11 | Sistema financiero e intermediarios financieros | `11_SISTEMA_FINANCIERO_E_INTERMEDIARIOS_FINANCIEROS` | seis archivos (por crear) |",
     "| 11 | Sistema financiero e intermediarios financieros | `11_SISTEMA_FINANCIERO_E_INTERMEDIARIOS_FINANCIEROS` | seis archivos creados y verificados (2026-12-02) |"),
    ("- Elaboración por indicación del propietario (2026-12-02): los temas 08, 09 y 10 se desarrollaron antes del tema 07 (Oferta), que permanece pendiente. El tema 08 incluye en su apartado 3.1 el repaso de la ley y la curva de oferta, de modo que puede estudiarse de forma autónoma; no se modifica el nombre ni el orden de ningún tema.",
     "- Elaboración por indicación del propietario (2026-12-02): los temas 08, 09 y 10 se desarrollaron antes del tema 07 (Oferta). El tema 08 incluye en su apartado 3.1 el repaso de la ley y la curva de oferta, de modo que puede estudiarse de forma autónoma; el tema 07 se desarrolló después (2026-12-02) y enlaza con el tema 06 (Demanda) y con el repaso del tema 08. No se modifica el nombre ni el orden de ningún tema."),
    ("- Los temas 01 a 06 y 08 a 10 cuentan con la estructura de seis archivos elaborada y verificada (auditoría del grado con `scripts/auditar_2do.py`, 9 de 9 aprobados).",
     "- Los temas 01 a 11 cuentan con la estructura de seis archivos elaborada y verificada (auditoría del grado con `scripts/auditar_2do.py`, 11 de 11 aprobados)."),
]
for viejo, nuevo in reps:
    assert viejo in t, "TEMARIO: texto ausente: " + viejo[:60]
    t = t.replace(viejo, nuevo)
open(p, "w", encoding="utf-8").write(t)
print("TEMARIO.md (2DO) actualizado")

# --- registro_de_avances.md
p = BASE + "/docs/registro_de_avances.md"
r = open(p, encoding="utf-8").read()
reps = [
    ("| Pendiente | 43 |", "| Pendiente | 41 |"),
    ("| Completado | 22 |", "| Completado | 24 |"),
    ("| 2.º de secundaria | 07 | Oferta | Pendiente | separata.html, cuestionario.html, practica_A/B/C.html y apuntes_pizarra.html (por crear) | 2026-11-30 | Tema no elaborado: por instrucción del propietario (2026-12-02) se desarrollaron antes los temas 08, 09 y 10. El tema 08 incluye el repaso de la oferta necesario para usarse de forma autónoma. |",
     FILA_07),
    ("| 2.º de secundaria | 11 | Sistema financiero e intermediarios financieros | Pendiente | separata.html, cuestionario.html, practica_A/B/C.html y apuntes_pizarra.html (por crear) | 2026-11-30 | — |",
     FILA_11),
]
for viejo, nuevo in reps:
    assert viejo in r, "registro: texto ausente: " + viejo[:60]
    r = r.replace(viejo, nuevo)
open(p, "w", encoding="utf-8").write(r)
print("registro_de_avances.md actualizado")

# --- README.md
p = BASE + "/README.md"
m = open(p, encoding="utf-8").read()
viejo1 = ("**Estado general:** Infraestructura documental configurada. Temas desarrollados: 22 de 65 "
          "(1.º-01 a 1.º-13, de Introducción a la Economía a Economía de mi localidad y del Perú; "
          "2.º-01 a 2.º-06 y 2.º-08 a 2.º-10, de Evolución histórica del intercambio a Competencia y estructuras "
          "de mercado). El grado 1.º de secundaria está completo y 2.º de secundaria avanza por el bloque de "
          "microeconomía; el tema 2.º-07 (Oferta) queda pendiente por instrucción del propietario, que pidió "
          "elaborar antes los temas 08 a 10.")
nuevo1 = ("**Estado general:** Infraestructura documental configurada. Temas desarrollados: 24 de 65 "
          "(1.º-01 a 1.º-13, de Introducción a la Economía a Economía de mi localidad y del Perú; "
          "2.º-01 a 2.º-11, de Evolución histórica del intercambio al Sistema financiero e intermediarios "
          "financieros). El grado 1.º de secundaria está completo y 2.º de secundaria avanza por el bloque de "
          "microeconomía; el 2026-12-02 se desarrollaron los temas 2.º-07 (Oferta) y 2.º-11 (Sistema financiero "
          "e intermediarios financieros) por instrucción del propietario.")
assert viejo1 in m, "README: estado general ausente"
m = m.replace(viejo1, nuevo1)

ancla = ("Además, el 2026-12-01 se desarrollaron y verificaron los temas 2.º-01 (Evolución histórica del "
         "intercambio y las actividades económicas), 2.º-02 (Producción y factores productivos) y 2.º-03 "
         "(Empresa y empresario), con la misma estructura de seis archivos y verificación por verificar_tema_v2.py.")
assert ancla in m, "README: ancla ausente"
m = m.replace(ancla, ancla + " El 2026-12-02 se desarrollaron y verificaron además los temas 2.º-07 (Oferta) y "
                             "2.º-11 (Sistema financiero e intermediarios financieros), con la misma estructura de "
                             "seis archivos y verificación por verificar_tema_v2.py.")
open(p, "w", encoding="utf-8").write(m)
print("README.md actualizado")
