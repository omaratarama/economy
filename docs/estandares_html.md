# ESTÁNDARES HTML

Documento complementario del README maestro. **Forma parte de las reglas del proyecto.** Define la estructura, el diseño y los requisitos técnicos del HTML integral de cada tema.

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
- No se generan archivos separados por sección.
- No se necesita JavaScript: no se corrigen respuestas ni se calculan notas en el documento. Las prácticas son documentos que el docente utilizará y editará.

## 2. Regla fundamental

**Un único archivo `index.html` por tema**, que contiene todas las partes del material organizadas en secciones claramente diferenciadas.

## 3. Estructura obligatoria del documento

| Parte | Contenido | Extensión |
|---|---|---|
| Encabezado | Curso, grado y tema (más docente, fecha y duración si corresponde). | Breve |
| PARTE I | Separata teórica completa (introducción, propósito, desarrollo teórico, clasificaciones, cuadros, gráficos, ejemplos, aplicaciones al Perú y a Piura, ejercicios resueltos, síntesis, glosario y bibliografía). | Según complejidad del tema |
| PARTE II | Cuestionario de estudio (30–50 preguntas, formatos variados, niveles cognitivos). | 30–50 preguntas |
| PARTE III | Práctica calificada A (≈20 preguntas, ponderación sobre 20). | ≈20 preguntas |
| PARTE IV | Práctica calificada B (≈20 preguntas, equivalente a A). | ≈20 preguntas |
| PARTE V | Práctica calificada C (≈20 preguntas, equivalente a A y B). | ≈20 preguntas |
| Material docente | MATERIAL EXCLUSIVO DEL DOCENTE — NO ENTREGAR AL ESTUDIANTE: solucionarios, claves, procedimientos, rúbricas y tablas de ponderación. | Completo |

La estructura de la separata se adapta a cada tema; el resto de partes mantiene el orden establecido.

## 4. Requisitos técnicos

Cada `index.html` debe:

- Ser un documento HTML completo y válido (HTML5, `lang="es"`, codificación UTF-8).
- Tener estructura semántica (section, article, table, figure, caption, etc.).
- Incorporar estilos CSS propios dentro del documento (una única etiqueta `<style>` en el `<head>`).
- Poder abrirse localmente en un navegador, sin conexión a Internet.
- No cargar recursos externos (fuentes, imágenes remotas, librerías): todo el material es autónomo.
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
- Estilos de impresión apropiados (ver sección 7).

Evitar decoraciones excesivas, colores innecesarios y diseños que dificulten copiar el texto. **El contenido académico siempre tiene prioridad sobre la apariencia.**

## 6. Uso de la plantilla estándar

Todos los temas parten de la plantilla `docs/plantilla_index.html`. Procedimiento:

1. Copiar la plantilla a la carpeta del tema como `index.html`.
2. Completar el encabezado (curso, grado, tema).
3. Desarrollar cada sección sustituyendo los marcadores entre comillas angulares («...»).
4. Eliminar el aviso de plantilla cuando el documento esté completo.
5. No inventar contenidos para llenar secciones: si un apartado no corresponde al tema, se omite por decisión documentada, no se rellena con texto vacío.

## 7. Impresión

- Hoja A4 con márgenes adecuados.
- Cada PARTE comienza en página nueva (`page-break-before`).
- Las cajas de conceptos, ejercicios y preguntas evitan cortes de página intermedios (`page-break-inside: avoid`).
- La zona del material docente también inicia en página nueva, para separar físicamente lo que no se entrega al estudiante.

## 8. Gráficos y esquemas

- Se construyen con SVG en línea o con CSS; nunca con imágenes remotas.
- Todo gráfico tiene: título; elementos identificados; etiquetas legibles; leyenda cuando sea necesaria; explicación de su significado; e interpretación económica.
- Las tablas estadísticas indican fuente y periodo.
- Solo se incluyen gráficos que ayudan a comprender; no gráficos decorativos.

## 9. Verificación técnica obligatoria

Antes de considerar terminado un tema:

- El archivo abre correctamente en el navegador sin conexión.
- No hay etiquetas sin cerrar ni estructura rota.
- Los enlaces internos (si los hay) funcionan.
- Las tablas se ven completas y alineadas.
- La impresión genera páginas ordenadas, sin cortes indebidos.
- La copia de un fragmento a Word conserva el texto legible y en orden de lectura.
