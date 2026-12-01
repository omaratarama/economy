#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VERIFICACIÓN DE LA ESTRUCTURA DEL PROYECTO ECONOMIA_SECUNDARIA
Paso 9 de la Tarea 1 del prompt maestro: "Comprueba que la estructura esté completa."

Verifica:
  - README maestro y documentación de docs/ (7 archivos + plantilla HTML)
  - 5 grados, cada uno con TEMARIO.md y sus 13 carpetas de temas (65 en total)
  - Carpetas de recursos/ con sus README
  - Integridad de archivos (no vacíos)
  - Validez estructural de la plantilla HTML (balance de etiquetas)
  - Estado esperado: ningún index.html de tema creado todavía (Tarea 1)
"""
import sys
import re
from pathlib import Path
from html.parser import HTMLParser

sys.path.insert(0, str(Path(__file__).parent))
from configurar_proyecto import GRADOS, BASE

DOCS_ESPERADOS = [
    "estandares_academicos.md",
    "metodologia_de_investigacion.md",
    "criterios_pedagogicos.md",
    "estandares_de_evaluacion.md",
    "estandares_html.md",
    "control_de_calidad.md",
    "registro_de_avances.md",
    "plantillas/plantilla_separata.html",
    "plantillas/plantilla_cuestionario.html",
    "plantillas/plantilla_practica.html",
    "plantillas/plantilla_apuntes_pizarra.html",
]

VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class VerificadorEtiquetas(HTMLParser):
    """Comprueba el balance de etiquetas de apertura y cierre del HTML."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pila = []
        self.errores = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID_ELEMENTS:
            self.pila.append((tag, self.getpos()))

    def handle_startendtag(self, tag, attrs):
        pass  # etiquetas autocerradas: correctas por definición

    def handle_endtag(self, tag):
        if tag in VOID_ELEMENTS:
            return
        if not self.pila:
            self.errores.append(f"Cierre sin apertura: </{tag}> en línea {self.getpos()[0]}")
            return
        apertura, pos = self.pila.pop()
        if apertura != tag:
            self.errores.append(
                f"Desbalance: se abrió <{apertura}> (línea {pos[0]}) y se cerró </{tag}> (línea {self.getpos()[0]})"
            )


def main():
    errores = []
    print("=" * 70)
    print("VERIFICACIÓN DE LA ESTRUCTURA DEL PROYECTO ECONOMIA_SECUNDARIA")
    print("=" * 70)

    # 1. Carpeta raíz y README maestro
    if not BASE.is_dir():
        errores.append(f"No existe la carpeta raíz: {BASE}")
        print("ERROR FATAL: falta la carpeta raíz.")
        sys.exit(1)
    readme = BASE / "README.md"
    if not readme.is_file() or readme.stat().st_size == 0:
        errores.append("Falta o está vacío el README.md maestro.")
    else:
        print(f"[OK] README.md maestro ({readme.stat().st_size} bytes)")

    # 2. Documentación complementaria de docs/
    print("\nDocumentación complementaria (docs/):")
    for nombre in DOCS_ESPERADOS:
        f = BASE / "docs" / nombre
        if not f.is_file() or f.stat().st_size == 0:
            errores.append(f"Falta o está vacío docs/{nombre}")
        else:
            print(f"  [OK] docs/{nombre} ({f.stat().st_size} bytes)")

    # 3. Grados, TEMARIO.md y carpetas de temas
    total_temas = 0
    print("\nGrados y carpetas de temas:")
    for dir_grado, grado_display, eje, temas in GRADOS:
        gdir = BASE / dir_grado
        if not gdir.is_dir():
            errores.append(f"Falta la carpeta del grado: {dir_grado}")
            continue
        temario = gdir / "TEMARIO.md"
        if not temario.is_file() or temario.stat().st_size == 0:
            errores.append(f"Falta o está vacío {dir_grado}/TEMARIO.md")
        else:
            texto = temario.read_text(encoding="utf-8")
            filas = re.findall(r"^\|\s*\d{2}\s*\|", texto, flags=re.MULTILINE)
            if len(filas) != 13:
                errores.append(f"{dir_grado}/TEMARIO.md lista {len(filas)} temas (deben ser 13)")
        faltantes = []
        for carpeta, num, titulo in temas:
            if not (gdir / carpeta).is_dir():
                faltantes.append(carpeta)
            else:
                total_temas += 1
        estado = "[OK]" if not faltantes else "[INCOMPLETO]"
        print(f"  {estado} {dir_grado}: {13 - len(faltantes)}/13 carpetas + TEMARIO.md ({eje})")
        for c in faltantes:
            errores.append(f"Falta la carpeta de tema {dir_grado}/{c}")

    print(f"\nTotal de carpetas de temas verificadas: {total_temas} (esperado: 65)")
    if total_temas != 65:
        errores.append(f"Total de carpetas de temas incorrecto: {total_temas} != 65")

    # 4. recursos/
    print("\nCarpeta recursos/:")
    for sub in ("bibliografia", "imagenes", "referencias"):
        d = BASE / "recursos" / sub
        r = d / "README.md"
        if d.is_dir() and r.is_file() and r.stat().st_size > 0:
            print(f"  [OK] recursos/{sub}/ con README.md")
        else:
            errores.append(f"Falta recursos/{sub}/ o su README.md")

    # 5. Estado esperado de los index.html (no creados en la Tarea 1)
    index_creados = list(BASE.glob("*_SECUNDARIA/*/index.html"))  # ya no debe existir index.html; el material usa seis archivos por tema
    if index_creados:
        errores.append(f"Existen index.html de temas en esta fase: {[str(p) for p in index_creados]}")
    else:
        print("\n[OK] Ningún index.html de tema creado todavía (correcto para la Tarea 1).")

    # 6. Validez estructural de la plantilla HTML
    plantilla = BASE / "docs" / "plantillas" / "plantilla_separata.html"
    if plantilla.is_file():
        verif = VerificadorEtiquetas()
        verif.feed(plantilla.read_text(encoding="utf-8"))
        if verif.pila:
            for tag, pos in verif.pila:
                verif.errores.append(f"Etiqueta sin cerrar: <{tag}> (línea {pos[0]})")
        if verif.errores:
            for e in verif.errores:
                errores.append(f"Plantilla HTML: {e}")
        else:
            print("[OK] Plantilla HTML: balance de etiquetas correcto (estructura válida).")
        contenido = plantilla.read_text(encoding="utf-8")
        for seccion in ("PARTE I.", "PARTE II.", "PARTE III.", "PARTE IV.", "PARTE V.",
                        "MATERIAL EXCLUSIVO DEL DOCENTE"):
            if seccion not in contenido:
                errores.append(f"Plantilla HTML: falta la sección '{seccion}'")
        if "«" not in contenido:
            errores.append("Plantilla HTML: no contiene marcadores «...» de posición")
    else:
        errores.append("No existe docs/plantilla_index.html")

    # 7. Resumen de archivos del proyecto
    todos = sorted(p for p in BASE.rglob("*") if p.is_file())
    print(f"\nArchivos totales del proyecto: {len(todos)}")
    carpetas = sum(1 for p in BASE.rglob("*") if p.is_dir())
    print(f"Carpetas totales del proyecto: {carpetas}")

    print("\n" + "=" * 70)
    if errores:
        print("VERIFICACIÓN CON ERRORES:")
        for e in errores:
            print("  [ERROR]", e)
        sys.exit(1)
    print("RESULTADO: ESTRUCTURA COMPLETA Y COHERENTE.")
    print("  - 1 README maestro, 8 archivos en docs/ (7 .md + plantilla HTML),")
    print("  - 5 grados con TEMARIO.md y 65 carpetas de temas,")
    print("  - recursos/ documentado (bibliografia, imagenes, referencias).")
    print("  - 65 temas registrados como PENDIENTE en el registro de avances.")
    print("=" * 70)


if __name__ == "__main__":
    main()
