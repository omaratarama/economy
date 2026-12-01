#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CONTROL DE CALIDAD DEL TEMA 01 (1.º de secundaria): Introducción a la Economía.
Verifica: validez estructural del HTML, cantidad de preguntas del cuestionario
(30-50), ponderación exacta de 20 puntos por práctica, 20 preguntas por práctica,
equivalencia de estructura entre versiones, distribución equilibrada de claves
OM (A-D), ausencia de marcadores de plantilla y presencia de todas las secciones.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ARCHIVO = Path("/home/z/my-project/download/ECONOMIA_SECUNDARIA/1RO_SECUNDARIA/01_INTRODUCCION_A_LA_ECONOMIA/index.html")

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pila = []
        self.errores = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.pila.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.pila:
            self.errores.append(f"cierre sin apertura </{tag}> línea {self.getpos()[0]}")
            return
        apertura, linea = self.pila.pop()
        if apertura != tag:
            self.errores.append(f"desbalance: <{apertura}> (línea {linea}) cerrado por </{tag}> (línea {self.getpos()[0]})")


def tabla_por_id(texto, tabla_id):
    m = re.search(r'<table[^>]*id="' + tabla_id + r'"[^>]*>(.*?)</table>', texto, flags=re.S)
    return m.group(1) if m else None


def filas_tabla(html_tabla):
    return re.findall(r"<tr>(.*?)</tr>", html_tabla, flags=re.S)


def celdas(fila):
    return [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", fila, flags=re.S)]


def main():
    errores = []
    avisos = []
    texto = ARCHIVO.read_text(encoding="utf-8")

    print("=" * 70)
    print("CONTROL DE CALIDAD — Tema 1RO-01: Introducción a la Economía")
    print("=" * 70)

    # 1. Ubicación y tamaño
    if not ARCHIVO.is_file() or ARCHIVO.stat().st_size < 20000:
        errores.append("El index.html no existe o es demasiado pequeño.")
    print(f"[OK] Archivo: {ARCHIVO} ({ARCHIVO.stat().st_size} bytes)")

    # 2. Balance de etiquetas HTML
    b = Balance()
    b.feed(texto)
    for tag, linea in b.pila:
        b.errores.append(f"etiqueta sin cerrar <{tag}> (línea {linea})")
    if b.errores:
        errores.extend("HTML: " + e for e in b.errores)
    else:
        print("[OK] HTML válido: balance de etiquetas correcto.")

    # 3. Secciones obligatorias
    for seccion in ("PARTE I. SEPARATA TEÓRICA", "PARTE II. CUESTIONARIO DE ESTUDIO",
                    "PARTE III. PRÁCTICA CALIFICADA A", "PARTE IV. PRÁCTICA CALIFICADA B",
                    "PARTE V. PRÁCTICA CALIFICADA C", "MATERIAL EXCLUSIVO DEL DOCENTE",
                    "Bibliografía y fuentes consultadas", "Glosario"):
        if seccion not in texto:
            errores.append(f"Falta la sección: {seccion}")
    print("[OK] Secciones obligatorias presentes." if not any("Falta la sección" in e for e in errores) else "[REVISAR] Faltan secciones (ver errores).")

    # 4. Sin marcadores de plantilla ni símbolos prohibidos
    if "«" in texto or "»" in texto:
        errores.append("Quedan marcadores de plantilla «...» sin reemplazar.")
    else:
        print("[OK] Sin marcadores de plantilla «...».")
    if re.search(r"\bTODO\b", texto):
        avisos.append("Posible 'TODO' en el texto.")

    # 5. Cuestionario de estudio: cantidad y claves
    sol_cuest = tabla_por_id(texto, "sol-cuest")
    if not sol_cuest:
        errores.append("No se encontró la tabla del solucionario del cuestionario (id=sol-cuest).")
    else:
        ids = re.findall(r"<td>([A-F]-\d+)</td>", sol_cuest)
        om = re.findall(r"<td>(A-\d+)</td><td>([A-D])</td>", sol_cuest)
        conteo_bloques = {letra: len([i for i in ids if i.startswith(letra + "-")]) for letra in "ABCDEF"}
        fila_d = re.search(r"<tr><td>D</td><td>(.*?)</td>", sol_cuest, flags=re.S)
        d_items = len(re.findall(r"\d-[A-F]", fila_d.group(1))) if fila_d else 0
        print(f"[INFO] Cuestionario: A={conteo_bloques['A']} (OM={len(om)}), B={conteo_bloques['B']}, "
              f"C={conteo_bloques['C']}, D={d_items} (correspondencias), E={conteo_bloques['E']}, F={conteo_bloques['F']}")
        total_real = conteo_bloques["A"] + conteo_bloques["B"] + conteo_bloques["C"] + d_items + conteo_bloques["E"] + conteo_bloques["F"]
        if not (30 <= total_real <= 50):
            errores.append(f"El cuestionario tiene {total_real} preguntas (debe estar entre 30 y 50).")
        else:
            print(f"[OK] Cuestionario con {total_real} preguntas (rango 30-50).")
        letras = [l for _, l in om]
        dist = {k: letras.count(k) for k in "ABCD"}
        if max(dist.values()) - min(dist.values()) > 1:
            errores.append(f"Claves del cuestionario desbalanceadas: {dist}")
        else:
            print(f"[OK] Claves OM del cuestionario equilibradas: {dist}")
        # correspondencias del bloque D: 6 elementos
        if d_items != 6:
            errores.append(f"El bloque D debe tener 6 correspondencias; se registraron {d_items}.")

    # 6. Prácticas: 20 preguntas y suma exacta de 20 puntos
    estructura = {}
    for p in ("A", "B", "C"):
        pond = tabla_por_id(texto, f"pond-{p}")
        sol = tabla_por_id(texto, f"sol-{p}")
        if not pond:
            errores.append(f"Falta la tabla de ponderación de la práctica {p}.")
            continue
        filas = filas_tabla(pond)
        puntajes = []
        preguntas = 0
        for fila in filas:
            c = celdas(fila)
            if len(c) == 3 and c[0].isdigit():
                preguntas += 1
                try:
                    puntajes.append(float(c[2]))
                except ValueError:
                    errores.append(f"Práctica {p}: puntaje no numérico en pregunta {c[0]}.")
        suma = round(sum(puntajes), 2)
        estructura[p] = preguntas
        if preguntas != 20:
            errores.append(f"Práctica {p}: {preguntas} preguntas en la ponderación (deben ser ~20).")
        if suma != 20.0:
            errores.append(f"Práctica {p}: la suma de puntajes es {suma} (debe ser exactamente 20).")
        else:
            print(f"[OK] Práctica {p}: {preguntas} preguntas, suma de puntajes = {suma}.")
        # solucionario con 20 filas de preguntas
        if sol:
            claves = re.findall(r"<td>(\d+)</td><td>([A-D])</td>", sol)
            letras = [l for _, l in claves]
            dist = {k: letras.count(k) for k in "ABCD"}
            n_sol = len(re.findall(r"<td>\d+</td>", sol))
            if max(dist.values()) - min(dist.values()) > 1:
                errores.append(f"Práctica {p}: claves OM desbalanceadas {dist}")
            else:
                print(f"[OK] Práctica {p}: claves OM equilibradas {dist} (filas de solución: {n_sol}).")
        else:
            errores.append(f"Falta el solucionario de la práctica {p}.")

    # 7. Equivalencia entre versiones
    if len(set(estructura.values())) > 1:
        errores.append(f"Las prácticas no tienen la misma cantidad de preguntas: {estructura}")
    else:
        print(f"[OK] Las tres prácticas tienen la misma cantidad de preguntas: {estructura}")

    # 8. Gráficos con interpretación
    n_svg = len(re.findall(r"<svg", texto))
    n_interp = texto.count("<em>Interpretación:</em>") + texto.count("<em>Interpretacion:</em>")
    print(f"[INFO] Gráficos SVG: {n_svg}; interpretaciones explícitas: {n_interp}.")
    if n_svg == 0:
        avisos.append("No se encontraron gráficos SVG en la separata.")

    # 9. Resumen
    print("\n" + "=" * 70)
    if errores:
        print("RESULTADO: REQUIERE CORRECCIÓN")
        for e in errores:
            print("  [ERROR]", e)
        sys.exit(1)
    print("RESULTADO: CONTROL DE CALIDAD SUPERADO")
    for a in avisos:
        print("  [AVISO]", a)
    print("=" * 70)


if __name__ == "__main__":
    main()
