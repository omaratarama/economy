# ESTÁNDARES HTML

Documento complementario del README maestro. **Forma parte de las reglas del proyecto.** Define la estructura, el diseño y los requisitos técnicos de los archivos HTML de cada tema.

---

## 1. Naturaleza del documento

El HTML es un **formato documental** para facilitar la lectura, la edición, la impresión y la posterior copia del contenido a Word.

**No se está construyendo una página web, una plataforma educativa ni un sistema de evaluación en línea.** Por tanto:

- No se desarrollan sistemas de usuarios.
- No se crean bases de datos.
- No se implementa autenticación.
- No se construyen plataformas.
- No se incorporan funcionalidades innecesarias.
- No se depende de servicios externos para visualizar el material.
- No se necesita JavaScript: no se corrigen respuestas ni se calculan notas en el documento. Las prácticas son documentos que el docente utilizará y editará.

## 2. Regla fundamental (estructura de seis archivos por tema)

Cada tema se organiza en **seis archivos HTML** dentro de su carpeta, según la modificación de estructura autorizada por el propietario el **2026-12-01** (que reemplaza al único archivo `index.html` de la configuración inicial):

| Archivo | Contenido | Destinatario |
|---|---|---|
| `separata.html` | Separata teórica condensada en nueve apartados: introducción, propósito, desarrollo del tema (con un esquema y dos cuadros comparativos), aplicaciones al Perú y a Piura, ejercicios resueltos, síntesis, glosario y bibliografía. Formato reducido del 2026-12-04. | Estudiante |
| `cuestionario.html` | Cuestionario de estudio (22 preguntas: 10 de marcar, 6 de V o F y 6 de completar; formato reducido del 2026-12-04) + zona docente con su solucionario, el registro global de distribución de claves y observaciones para el docente. | Estudiante + docente |
| `practica_A.html` | Práctica calificada A (20 preguntas: 10 de marcar, 6 de V o F y 4 de completar; 1 punto cada una, ponderación exacta de 20 puntos) + zona docente con su solucionario. Formato reducido del 2026-12-04. | Estudiante + docente |
| `practica_B.html` | Práctica calificada B (equivalente a A, preguntas distintas; mismo formato reducido). | Estudiante + docente |
| `practica_C.html` | Práctica calificada C (equivalente a A y B, preguntas distintas; mismo formato reducido). | Estudiante + docente |
| `apuntes_pizarra.html` | Apuntes de pizarra: secuencia de la clase con apuntes por checks, mapa conceptual, gráficos esenciales para dibujar, tablas cortas o comparativas, errores frecuentes y lista de cotejo de cierre. | Docente |

Reglas de la estructura:

- **No se conserva ningún `index.html`:** la división en seis archivos reemplaza al documento integral anterior.
- Cada zona docente se ubica en el archivo de la prueba correspondiente: el solucionario del cuestionario y el registro global de claves van en `cuestionario.html`; el solucionario de cada práctica va en su propio archivo.
- Los solucionarios no se presentan como una lista de letras: incluyen explicaciones que permiten comprobar por qué cada respuesta es correcta (reglas de `docs/estandares_de_evaluacion.md`).
- La existencia de la carpeta del tema no implica que el tema esté terminado.

## 3. Estructura interna de cada archivo

Cada archivo repite el mismo encabezado de curso (portada con grado, tema, docente, fecha) y la misma hoja de estilos, y contiene:

| Sección | Contenido |
|---|---|
| Encabezado | Curso, grado y tema (más docente, fecha y duración si corresponde). En `apuntes_pizarra.html`, la fila «Dirigido a: Docente del curso». |
| Cuerpo | El contenido propio del archivo (separata, cuestionario, práctica o apuntes). |
| Zona docente | Solo en `cuestionario.html`, `practica_A.html`, `practica_B.html` y `practica_C.html`: banner «MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE» + solucionarios correspondientes. |
| Pie | Identificación del proyecto, del tema y del documento. |

La estructura de la separata se adapta a cada tema; el resto de archivos mantiene el orden establecido.

## 4. Requisitos técnicos

Cada archivo del tema debe:

- Ser un documento HTML completo y válido (HTML5, `lang="es"`, codificación UTF-8).
- Tener estructura semántica (section, article, table, figure, caption, etc.).
- Incorporar estilos CSS propios dentro del documento (una única etiqueta `<style>` en el `<head>`).
- Poder abrirse localmente en un navegador, sin conexión a Internet.
- No cargar recursos externos (fuentes, imágenes remotas, librerías): todo el material es autónomo.
- No contener JavaScript.
- Mantener una presentación ordenada y profesional.
- Ser legible en pantalla y al imprimir.
- Facilitar la selección y copia de texto hacia Word.
- Utilizar tablas cuando aporten claridad.
- Presentar fórmulas, símbolos y gráficos correctamente.

## 5. Diseño visual

Diseño educativo profesional y sobrio:

- Encabezados jerarquizados y tipografía legible (familias del sistema; no fuentes remotas).
- Espaciado adecuado; párrafos justificados solo donde favorezcan la lectura.
- Tablas bien organizadas (bordes, encabezados distinguibles).
- Cuadros de conceptos importantes (definiciones destacadas).
- Diferenciación visual entre teoría, ejemplos y ejercicios (cajas rotuladas).
- Separación clara entre material del estudiante y material docente (zona delimitada con rótulo visible).
- En `apuntes_pizarra.html`, casillas de verificación (☐) para los apuntes por checks y tablas de guion con columna «Marca al cerrar».

Evitar decoraciones excesivas, colores innecesarios y diseños que dificulten copiar el texto. **El contenido académico siempre tiene prioridad sobre la apariencia.**

## 6. Uso de las plantillas estándar

Todos los temas parten de las plantillas de `docs/plantillas/` (generadas a partir de la cabecera validada del proyecto):

| Plantilla | Base para |
|---|---|
| `plantilla_separata.html` | `separata.html` |
| `plantilla_cuestionario.html` | `cuestionario.html` |
| `plantilla_practica.html` | `practica_A.html`, `practica_B.html`, `practica_C.html` |
| `plantilla_apuntes_pizarra.html` | `apuntes_pizarra.html` |

Procedimiento:

1. Copiar la plantilla correspondiente a la carpeta del tema con el nombre de destino.
2. Completar el encabezado (curso, grado, tema).
3. Desarrollar cada sección sustituyendo los marcadores entre comillas angulares («...»).
4. Eliminar el aviso de plantilla cuando el documento esté completo.
5. No inventar contenidos para llenar secciones: si un apartado no corresponde al tema, se omite por decisión documentada, no se rellena con texto vacío.

## 7. Impresión

- Hoja A4 con márgenes adecuados.
- Los archivos se imprimen uno por uno: la separata, el cuestionario y cada práctica salen como documento independiente (lo que reemplaza el salto de página entre partes del antiguo documento integral).
- Las cajas de conceptos, ejercicios y preguntas evitan cortes de página intermedios (`page-break-inside: avoid`).
- La zona del material docente inicia en página nueva, para separar físicamente lo que no se entrega al estudiante.

## 8. Gráficos y esquemas

- Se construyen con SVG en línea o con CSS; nunca con imágenes remotas.
- Todo gráfico tiene: título; elementos identificados; etiquetas legibles; leyenda cuando sea necesaria; explicación de su significado; e interpretación económica.
- Las tablas estadísticas indican fuente y periodo; los datos hipotéticos se rotulan como ilustrativos.
- Solo se incluyen gráficos que ayudan a comprender; no gráficos decorativos.
- En `apuntes_pizarra.html`, el mapa conceptual y los gráficos incluyen además la guía de cómo dibujarlos paso a paso en la pizarra.

## 9. Verificación técnica obligatoria

Antes de considerar terminado un tema:

- Los seis archivos abren correctamente en el navegador sin conexión.
- No hay etiquetas sin cerrar ni estructura rota (lo comprueba `scripts/verificar_tema.py`).
- Las tablas se ven completas y alineadas.
- La impresión genera páginas ordenadas, sin cortes indebidos.
- La copia de un fragmento a Word conserva el texto legible y en orden de lectura.
- La verificación evaluativa (30–50 preguntas en el cuestionario; ≈20 en cada práctica; ponderación exacta de 20; distribución de claves) se ejecuta con `scripts/verificar_tema.py ruta_del_tema`.
