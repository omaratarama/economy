#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Actualiza TEMARIO.md (1RO), docs/registro_de_avances.md y README.md
al estado de 10 temas completados (1.º-01 a 1.º-10)."""
import re

BASE = "/home/z/my-project/download/ECONOMIA_SECUNDARIA"

NUEVOS = [
    ("08", "Intercambio y comercio", "08_INTERCAMBIO_Y_COMERCIO",
     "Elaborado directamente en la estructura de seis archivos; superó el control de calidad y la verificación por script (aprobada). Separata con 11 apartados, 4 cuadros comparativos (trueque/dinero; comercio interno/exterior; exportación/importación; beneficios del intercambio), 2 figuras SVG (intercambio simple bien-dinero; comercio exterior del Perú) y 4 ejercicios resueltos. Cuestionario de 44 preguntas (claves 4/3/4/3); prácticas A/B/C de 20 preguntas y 20.0 puntos (claves 2/2/2/2). Aplicaciones a Piura (mercado de abastos, feria artesanal de Catacaos, mango por Paita, fosfatos de Sechura)."),
    ("09", "Dinero", "09_DINERO",
     "Elaborado directamente en la estructura de seis archivos; superó el control de calidad y la verificación por script (aprobada). Separata con 11 apartados, 4 cuadros comparativos (trueque/dinero; las cuatro funciones; formas del dinero; características del buen dinero), 2 figuras SVG (evolución del dinero; funciones alrededor del sol) y 4 ejercicios resueltos. Cuestionario de 44 preguntas (claves 4/3/4/3); prácticas A/B/C de 20 preguntas y 20.0 puntos (claves 2/2/2/2). Aplicaciones a Piura (pagos con QR en bodegas, fiado del quiosco, trueque en ferias rurales de la sierra)."),
    ("10", "Ingresos y gastos", "10_INGRESOS_Y_GASTOS",
     "Elaborado directamente en la estructura de seis archivos; superó el control de calidad y la verificación por script (aprobada). Separata con 11 apartados, 4 cuadros comparativos (tipos de ingresos; necesidad/deseo; fijos/variables; resultados del balance), 2 figuras SVG (flujo del dinero de la familia; presupuesto mensual de barras) y 4 ejercicios resueltos. Cuestionario de 44 preguntas (claves 4/3/4/3); prácticas A/B/C de 20 preguntas y 20.0 puntos (claves 2/2/2/2). Aplicaciones a Piura (luz del verano, fiado del barrio, presupuesto semanal de la propina)."),
]

# --- TEMARIO.md (1RO)
p = BASE + "/1RO_SECUNDARIA/TEMARIO.md"
t = open(p, encoding="utf-8").read()
for num, nombre, carpeta, _ in NUEVOS:
    viejo = f"| {num} | {nombre} | `{carpeta}` | seis archivos (por crear) |"
    nuevo = f"| {num} | {nombre} | `{carpeta}` | seis archivos creados y verificados (2026-12-01) |"
    assert viejo in t, "fila ausente en TEMARIO: " + num
    t = t.replace(viejo, nuevo)
open(p, "w", encoding="utf-8").write(t)
print("TEMARIO.md actualizado")

# --- registro_de_avances.md
p = BASE + "/docs/registro_de_avances.md"
r = open(p, encoding="utf-8").read()
r = r.replace("| Pendiente | 58 |", "| Pendiente | 55 |")
r = r.replace("| Completado | 7 |", "| Completado | 10 |")
arch = "1RO_SECUNDARIA/{carp}/ (separata.html, cuestionario.html, practica_A.html, practica_B.html, practica_C.html, apuntes_pizarra.html)"
filas = []
for num, nombre, carpeta, obs in NUEVOS:
    filas.append(
        f"| 1.º de secundaria | {num} | {nombre} | Completado | "
        + arch.format(carp=carpeta)
        + f" | 2026-12-01 | {obs} |"
    )
ancla = "| 1.º de secundaria | 07 | Proceso económico |"
i = r.find(ancla)
assert i != -1, "fila 07 ausente en registro"
fin = r.find("\n", i)
r = r[:fin + 1] + "\n".join(filas) + "\n" + r[fin + 1:]
# sección "Cambio de estructura": punto 4
r = r.replace(
    "Los temas 1.º-03 y 1.º-04 se elaboraron directamente en el nuevo formato.",
    "Los temas 1.º-03 a 1.º-10 se elaboraron directamente en el nuevo formato.",
)
open(p, "w", encoding="utf-8").write(r)
print("registro_de_avances.md actualizado")

# --- README.md
p = BASE + "/README.md"
m = open(p, encoding="utf-8").read()
m = m.replace(
    "**Estado general:** Infraestructura documental configurada. Temas desarrollados: 1 de 65 (1.º-01, Introducción a la Economía).",
    "**Estado general:** Infraestructura documental configurada. Temas desarrollados: 10 de 65 (1.º-01 a 1.º-10, de Introducción a la Economía a Ingresos y gastos).",
)
m = m.replace(
    "Temas desarrollados y completados: 1.º-01 (Introducción a la Economía), "
    "1.º-02 (Necesidades humanas y deseos), 1.º-03 (Bienes y servicios) y "
    "1.º-04 (Escasez y costo de oportunidad), todos superados el control de calidad y registrados como Completados.",
    "Temas desarrollados y completados: 1.º-01 (Introducción a la Economía), "
    "1.º-02 (Necesidades humanas y deseos), 1.º-03 (Bienes y servicios), "
    "1.º-04 (Escasez y costo de oportunidad), 1.º-05 (Factores de producción), "
    "1.º-06 (Agentes económicos), 1.º-07 (Proceso económico), 1.º-08 (Intercambio y comercio), "
    "1.º-09 (Dinero) y 1.º-10 (Ingresos y gastos), todos superados el control de calidad, "
    "la verificación por verificar_tema_v2.py y la auditoría integral del grado (2026-12-01).",
)
open(p, "w", encoding="utf-8").write(m)
print("README.md actualizado")
