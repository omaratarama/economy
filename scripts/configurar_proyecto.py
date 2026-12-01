#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CONFIGURACIÓN INICIAL DEL PROYECTO: ECONOMIA_SECUNDARIA
Tarea 1 del Prompt Maestro (Sección 18).

Crea:
  - Carpeta raíz del proyecto en download/
  - docs/ y recursos/ (bibliografia, imagenes, referencias)
  - Los 5 grados con sus 13 carpetas de temas cada uno (65 temas)
  - Un TEMARIO.md provisional por grado

No desarrolla contenidos de separatas (instrucción expresa del prompt maestro).
"""
from pathlib import Path
from datetime import datetime, timedelta, timezone

BASE = Path("/home/z/my-project/download/ECONOMIA_SECUNDARIA")

GRADOS = [
    ("1RO_SECUNDARIA", "1.º de secundaria", "FUNDAMENTOS DE ECONOMÍA", [
        ("01_INTRODUCCION_A_LA_ECONOMIA", "01", "Introducción a la Economía"),
        ("02_NECESIDADES_HUMANAS_Y_DESEOS", "02", "Necesidades humanas y deseos"),
        ("03_BIENES_Y_SERVICIOS", "03", "Bienes y servicios"),
        ("04_ESCASEZ_Y_COSTO_DE_OPORTUNIDAD", "04", "Escasez y costo de oportunidad"),
        ("05_FACTORES_DE_PRODUCCION", "05", "Factores de producción"),
        ("06_AGENTES_ECONOMICOS", "06", "Agentes económicos"),
        ("07_PROCESO_ECONOMICO", "07", "Proceso económico"),
        ("08_INTERCAMBIO_Y_COMERCIO", "08", "Intercambio y comercio"),
        ("09_DINERO", "09", "Dinero"),
        ("10_INGRESOS_Y_GASTOS", "10", "Ingresos y gastos"),
        ("11_PRESUPUESTO_Y_AHORRO", "11", "Presupuesto y ahorro"),
        ("12_CONSUMO_RESPONSABLE", "12", "Consumo responsable"),
        ("13_ECONOMIA_DE_MI_LOCALIDAD_Y_DEL_PERU", "13", "Economía de mi localidad y del Perú"),
    ]),
    ("2DO_SECUNDARIA", "2.º de secundaria", "MICROECONOMÍA Y MERCADOS", [
        ("01_EVOLUCION_HISTORICA_DEL_INTERCAMBIO_Y_LAS_ACTIVIDADES_ECONOMICAS", "01", "Evolución histórica del intercambio y las actividades económicas"),
        ("02_PRODUCCION_Y_FACTORES_PRODUCTIVOS", "02", "Producción y factores productivos"),
        ("03_EMPRESA_Y_EMPRESARIO", "03", "Empresa y empresario"),
        ("04_COSTOS_INGRESOS_Y_BENEFICIOS_EMPRESARIALES", "04", "Costos, ingresos y beneficios empresariales"),
        ("05_MERCADO_Y_SUS_ELEMENTOS", "05", "Mercado y sus elementos"),
        ("06_DEMANDA", "06", "Demanda"),
        ("07_OFERTA", "07", "Oferta"),
        ("08_EQUILIBRIO_DE_MERCADO", "08", "Equilibrio de mercado"),
        ("09_ELASTICIDAD_DE_OFERTA_Y_DEMANDA", "09", "Elasticidad de oferta y demanda"),
        ("10_COMPETENCIA_Y_ESTRUCTURAS_DE_MERCADO", "10", "Competencia y estructuras de mercado"),
        ("11_SISTEMA_FINANCIERO_E_INTERMEDIARIOS_FINANCIEROS", "11", "Sistema financiero e intermediarios financieros"),
        ("12_CREDITO_Y_TASAS_DE_INTERES", "12", "Crédito y tasas de interés"),
        ("13_CONSUMIDOR_E_INFORMALIDAD_ECONOMICA", "13", "Consumidor e informalidad económica"),
    ]),
    ("3RO_SECUNDARIA", "3.º de secundaria", "HISTORIA ECONÓMICA Y ECONOMÍA PERUANA", [
        ("01_ECONOMIA_DE_LAS_PRIMERAS_CIVILIZACIONES", "01", "Economía de las primeras civilizaciones"),
        ("02_ECONOMIA_DEL_TAHUANTINSUYO", "02", "Economía del Tahuantinsuyo"),
        ("03_ECONOMIA_DURANTE_EL_VIRREINATO", "03", "Economía durante el Virreinato"),
        ("04_ECONOMIA_PERUANA_DURANTE_LA_INDEPENDENCIA_Y_LA_REPUBLICA", "04", "Economía peruana durante la Independencia y la República"),
        ("05_REVOLUCION_INDUSTRIAL_Y_TRANSFORMACION_ECONOMICA_MUNDIAL", "05", "Revolución Industrial y transformación económica mundial"),
        ("06_AUGE_DEL_GUANO_Y_MODELO_EXPORTADOR", "06", "Auge del guano y modelo exportador"),
        ("07_ECONOMIA_PERUANA_DURANTE_EL_SIGLO_XX", "07", "Economía peruana durante el siglo XX"),
        ("08_SECTORES_ECONOMICOS_DEL_PERU", "08", "Sectores económicos del Perú"),
        ("09_RECURSOS_NATURALES_Y_ACTIVIDADES_PRODUCTIVAS_DEL_PERU", "09", "Recursos naturales y actividades productivas del Perú"),
        ("10_PBI_Y_CRECIMIENTO_ECONOMICO", "10", "PBI y crecimiento económico"),
        ("11_INFLACION_Y_DESEMPLEO_EN_EL_PERU", "11", "Inflación y desempleo en el Perú"),
        ("12_IMPUESTOS_Y_PRESUPUESTO_PUBLICO_PERUANO", "12", "Impuestos y presupuesto público peruano"),
        ("13_ECONOMIA_PERUANA_CONTEMPORANEA", "13", "Economía peruana contemporánea"),
    ]),
    ("4TO_SECUNDARIA", "4.º de secundaria", "MACROECONOMÍA Y ECONOMÍA INTERNACIONAL", [
        ("01_INTRODUCCION_A_LA_MACROECONOMIA", "01", "Introducción a la macroeconomía"),
        ("02_SISTEMAS_ECONOMICOS", "02", "Sistemas económicos"),
        ("03_CRECIMIENTO_Y_DESARROLLO_ECONOMICO", "03", "Crecimiento y desarrollo económico"),
        ("04_INFLACION_Y_ESTABILIDAD_DE_PRECIOS", "04", "Inflación y estabilidad de precios"),
        ("05_DESEMPLEO_Y_MERCADO_LABORAL", "05", "Desempleo y mercado laboral"),
        ("06_CICLOS_ECONOMICOS_Y_CRISIS", "06", "Ciclos económicos y crisis"),
        ("07_POLITICA_FISCAL", "07", "Política fiscal"),
        ("08_POLITICA_MONETARIA_Y_BCRP", "08", "Política monetaria y BCRP"),
        ("09_SISTEMA_FINANCIERO_REGULACION_ECONOMICA_Y_PROTECCION_DEL_CONSUMIDOR", "09", "Sistema financiero, regulación económica y protección del consumidor"),
        ("10_COMERCIO_INTERNACIONAL", "10", "Comercio internacional"),
        ("11_TIPO_DE_CAMBIO_Y_MERCADO_DE_DIVISAS", "11", "Tipo de cambio y mercado de divisas"),
        ("12_GLOBALIZACION_E_INTEGRACION_ECONOMICA", "12", "Globalización e integración económica"),
        ("13_CRISIS_ECONOMICAS_MUNDIALES_Y_DESAFIOS_GLOBALES", "13", "Crisis económicas mundiales y desafíos globales"),
    ]),
    ("5TO_SECUNDARIA", "5.º de secundaria", "ECONOMÍA APLICADA, POLÍTICA ECONÓMICA Y FINANZAS", [
        ("01_HISTORIA_DEL_PENSAMIENTO_ECONOMICO", "01", "Historia del pensamiento económico"),
        ("02_MODELOS_Y_SISTEMAS_ECONOMICOS_CONTEMPORANEOS", "02", "Modelos y sistemas económicos contemporáneos"),
        ("03_TEORIAS_DEL_CRECIMIENTO_Y_DESARROLLO_ECONOMICO", "03", "Teorías del crecimiento y desarrollo económico"),
        ("04_POBREZA_DESIGUALDAD_Y_DISTRIBUCION_DE_LA_RIQUEZA", "04", "Pobreza, desigualdad y distribución de la riqueza"),
        ("05_ESTADO_Y_POLITICAS_ECONOMICAS", "05", "Estado y políticas económicas"),
        ("06_FINANZAS_PUBLICAS_Y_SOSTENIBILIDAD_FISCAL", "06", "Finanzas públicas y sostenibilidad fiscal"),
        ("07_SISTEMA_MONETARIO_Y_FINANCIERO_INTERNACIONAL", "07", "Sistema monetario y financiero internacional"),
        ("08_MERCADOS_DE_CAPITALES_E_INVERSIONES", "08", "Mercados de capitales e inversiones"),
        ("09_ECONOMIA_LABORAL_Y_FUTURO_DEL_TRABAJO", "09", "Economía laboral y futuro del trabajo"),
        ("10_ECONOMIA_INTERNACIONAL_Y_ORGANISMOS_ECONOMICOS", "10", "Economía internacional y organismos económicos"),
        ("11_PLANIFICACION_FINANCIERA_PERSONAL_Y_PREVISIONAL", "11", "Planificación financiera personal y previsional"),
        ("12_ECONOMIA_DIGITAL_Y_NUEVOS_MODELOS_DE_NEGOCIO", "12", "Economía digital y nuevos modelos de negocio"),
        ("13_EMPRENDIMIENTO_Y_EVALUACION_DE_PROYECTOS_ECONOMICOS", "13", "Emprendimiento y evaluación de proyectos económicos"),
    ]),
]

PLANTILLA_TEMARIO = """# TEMARIO PROVISIONAL — {eje}

**Curso:** Economía
**Grado:** {grado}
**Modalidad:** Educación secundaria con orientación preuniversitaria (Perú)

> **Carácter provisional.** Este temario es el índice de organización del grado y no constituye un sílabo institucional definitivo. Los nombres y el orden de los temas no se modifican sin autorización del propietario del proyecto. Las observaciones de secuencia se registran en `docs/registro_de_avances.md`.

## Estructura por tema

Cada tema dispone de una carpeta propia. El material del tema se divide en seis archivos, conforme a `docs/estandares_html.md` y a las plantillas de `docs/plantillas/`: `separata.html` (separata teórica), `cuestionario.html` (cuestionario de estudio con su solucionario en la zona docente), `practica_A.html`, `practica_B.html` y `practica_C.html` (cada una con su solucionario) y `apuntes_pizarra.html` (material de apoyo docente con mapas conceptuales, gráficos, tablas cortas y apuntes por checks). Cambio de estructura autorizado por el propietario el 2026-12-01. Los archivos se crean cuando el tema se desarrolla; la existencia previa de la carpeta no implica que el tema esté terminado.

## Temas del grado

| N.º | Tema | Carpeta | Archivo del tema |
|---:|---|---|---|
{filas}

## Observaciones del grado

- Sin observaciones específicas de este grado al {fecha}. Las observaciones generales sobre el temario están registradas en `docs/registro_de_avances.md` y requieren autorización del propietario antes de cualquier cambio.
"""


def fecha_lima():
    """Fecha local de Perú (America/Lima, UTC-5, sin horario de verano)."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("America/Lima")).strftime("%Y-%m-%d")
    except Exception:
        return datetime.now(timezone(timedelta(hours=-5))).strftime("%Y-%m-%d")


def main():
    fecha = fecha_lima()
    print(f"Fecha de referencia (America/Lima): {fecha}")

    (BASE / "docs").mkdir(parents=True, exist_ok=True)
    for sub in ("bibliografia", "imagenes", "referencias"):
        (BASE / "recursos" / sub).mkdir(parents=True, exist_ok=True)

    total_temas = 0
    carpetas = 1 + 1 + 1 + 3  # raíz + docs + recursos + 3 subcarpetas

    for dir_grado, grado_display, eje, temas in GRADOS:
        gdir = BASE / dir_grado
        gdir.mkdir(parents=True, exist_ok=True)
        carpetas += 1

        filas = "\n".join(
            f"| {num} | {titulo} | `{carpeta}` | separata.html, cuestionario.html, practica_A/B/C.html y apuntes_pizarra.html (por crear) |"
            for carpeta, num, titulo in temas
        )
        (gdir / "TEMARIO.md").write_text(
            PLANTILLA_TEMARIO.format(eje=eje, grado=grado_display, filas=filas, fecha=fecha),
            encoding="utf-8",
        )

        for carpeta, num, titulo in temas:
            (gdir / carpeta).mkdir(parents=True, exist_ok=True)
            total_temas += 1
            carpetas += 1

    print(f"Carpetas de temas creadas: {total_temas}")
    print(f"Total de carpetas del proyecto: {carpetas}")
    print(f"Archivos TEMARIO.md escritos: {len(GRADOS)}")
    print("Estructura base creada correctamente en:", BASE)


if __name__ == "__main__":
    main()
