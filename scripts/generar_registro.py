#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera docs/registro_de_avances.md con los 65 temas del temario provisional,
importando la misma lista usada para crear las carpetas (consistencia garantizada).
Todos los temas se registran como PENDIENTE, conforme a la Tarea 1 del prompt maestro.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from configurar_proyecto import GRADOS, BASE

FECHA = "2026-11-30"

ENCABEZADO = """# REGISTRO DE AVANCES

Documento complementario del README maestro. **Forma parte de las reglas del proyecto.** Registra el estado de los 65 temas del temario provisional y las observaciones pendientes de autorización.

---

## 1. Reglas de uso de este registro

- Estados posibles: **Pendiente, En investigación, En elaboración, En revisión, Completado, Requiere corrección** (definiciones en `docs/control_de_calidad.md`).
- Para cada tema se registra: grado, número, nombre, estado, archivo HTML correspondiente, fecha de última actualización (formato AAAA-MM-DD) y observaciones relevantes.
- **No se marca un tema como Completado simplemente porque exista su archivo HTML:** debe haber superado el control de calidad (`docs/control_de_calidad.md`).
- Toda actualización conserva el historial de observaciones relevantes; no se borran registros, se añaden.

## 2. Resumen de estados

| Estado | Cantidad de temas |
|---|---:|
| Pendiente | 65 |
| En investigación | 0 |
| En elaboración | 0 |
| En revisión | 0 |
| Completado | 0 |
| Requiere corrección | 0 |
| **Total** | **65** |

Fecha de registro inicial: {fecha} (configuración de la infraestructura del proyecto).

## 3. Registro por grados
"""

PIE = """
## 4. Observaciones generales sobre el temario (requieren autorización del propietario)

Conforme al prompt maestro, si se identifican duplicidades, problemas de secuencia o posibilidades de mejora se registran como observaciones y **se solicita autorización antes de cambiar el temario**. Estas observaciones no modifican nombres ni orden; solo delimitan el enfoque de cada tema para evitar repeticiones superficiales entre grados.

| N.º | Observación | Temas implicados | Estado |
|---:|---|---|---|
| 1 | Los temas sobre PBI, crecimiento, desarrollo y sus teorías se abordarán con profundidad creciente: 3.º se centra en la medición del PBI y el crecimiento del Perú; 4.º en la distinción crecimiento-desarrollo y sus indicadores; 5.º en las teorías del crecimiento y desarrollo. No se repite el mismo contenido cambiando la redacción. | 3-10, 4-03, 5-03 | Registrada — sin cambio de temario |
| 2 | El tema 2-01 (evolución histórica del intercambio y las actividades económicas) y los temas históricos de 3.º comparten fondo histórico. Delimitación propuesta: 2-01 se centra en el intercambio y la evolución de las actividades económicas como antecedente de la microeconomía; 3.º se centra en la historia económica mundial y peruana. | 2-01, 3-01 a 3-07 | Registrada — sin cambio de temario |
| 3 | Los temas monetarios y financieros se escalonarán en profundidad: 1-09 (dinero como concepto), 2-11 y 2-12 (sistema financiero y crédito), 4-08 y 4-09 (política monetaria y regulación), 5-07 (sistema monetario y financiero internacional). | 1-09, 2-11, 2-12, 4-08, 4-09, 5-07 | Registrada — sin cambio de temario |

**Cualquier cambio de nombres u orden de estos temas requiere autorización expresa del propietario.**

## 5. Limitaciones registradas de la configuración inicial

1. La separata de referencia «Estructuras de mercado» proporcionada por el propietario no está disponible en el entorno actual. Se aplican las características pedagógicas descritas en el prompt maestro (`docs/criterios_pedagogicos.md`, sección 8). Si el propietario la comparte, se incorporará y se actualizará esta nota.
2. Los documentos oficiales de la institución educativa aún no han sido proporcionados. Se trabaja con el temario provisional y los estándares del prompt maestro. No se elabora un sílabo institucional formal.
3. Los archivos HTML de cada tema (separata.html, cuestionario.html, practica_A/B/C.html y apuntes_pizarra.html) se crean al desarrollar cada tema solicitado por el propietario, conforme a la estructura de seis archivos autorizada el 2026-12-01.
"""


def main():
    secciones = []
    for dir_grado, grado_display, eje, temas in GRADOS:
        filas = "\n".join(
            f"| {grado_display} | {num} | {titulo} | Pendiente | separata.html, cuestionario.html, practica_A/B/C.html y apuntes_pizarra.html (por crear) | {FECHA} | — |"
            for carpeta, num, titulo in temas
        )
        secciones.append(
            f"### {grado_display} — {eje}\n\n"
            f"| Grado | N.º | Tema | Estado | Archivo HTML | Última actualización | Observaciones |\n"
            f"|---|---:|---|---|---|---|---|\n"
            f"{filas}\n"
        )

    contenido = ENCABEZADO.format(fecha=FECHA) + "\n".join(secciones) + PIE
    destino = BASE / "docs" / "registro_de_avances.md"
    destino.write_text(contenido, encoding="utf-8")

    total = sum(len(temas) for _, _, _, temas in GRADOS)
    print(f"Registro escrito en: {destino}")
    print(f"Filas de temas registradas: {total} (todas como Pendiente)")


if __name__ == "__main__":
    main()
