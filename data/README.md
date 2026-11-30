# Corpus de datos

El corpus es el conjunto de preguntas de ejemplo con las que se entrena el clasificador.
Cada pregunta tiene una **intención** (la categoría que el modelo debe predecir) y la
**respuesta oficial** que el chatbot devuelve cuando predice esa intención.

## Archivos

| Ruta | Qué es | Quién la edita |
|---|---|---|
| `intenciones/<intencion>.csv` | Variantes de pregunta de **una** intención | Solo su responsable |
| `corpus.csv` | Corpus final: unión de todos los archivos de `intenciones/` | Se genera, no se edita a mano |

`corpus.csv` es un entregable de la tarea, así que se sube al repositorio.

## Generar `corpus.csv`

Después de editar cualquier archivo de `intenciones/`, desde la raíz del repositorio:

```bash
python -m src.generar_corpus
```

El script junta los archivos y revisa las reglas de abajo (columnas, mínimo de variantes, una
sola respuesta por intención, sin preguntas repetidas). Si algo falla, dice qué archivo y qué
fila corregir, y **no** genera el corpus.

## Formato de cada CSV

- Codificación **UTF-8**, separado por **comas**, con fila de encabezados.
- Columnas, en este orden:

| Columna | Contenido | Ejemplo |
|---|---|---|
| `texto` | Una forma de hacer la pregunta, como la escribiría un usuario | `cuanto cuesta la inscripcion` |
| `intencion` | Nombre de la intención; igual al nombre del archivo | `costos` |
| `respuesta` | Respuesta oficial; la misma en todas las filas de la intención | _(texto tomado de la fuente oficial)_ |
| `fuente` | De dónde sale la respuesta (URL y documento); la misma en todas las filas. `interno` en las intenciones de conversación | `https://www.upq.mx/ServiciosEstudiantiles#/ \| Trámites` |

- Si un campo tiene comas o saltos de línea, va entre comillas dobles: `"Sí, la UPQ ..."`.
- Nombre de la intención: minúsculas, sin acentos ni espacios, palabras unidas con guion
  bajo (`servicio_social`, `calendario_escolar`). El archivo se llama igual: `servicio_social.csv`.

> Excel a veces guarda los CSV con otra codificación o con punto y coma. Usa
> *Guardar como → CSV UTF-8 (delimitado por comas)*, o edita en LibreOffice, Google Sheets
> (*Archivo → Descargar → CSV*) o directamente en el editor de código.

## Reglas de calidad

Estas reglas salen de la rúbrica (corpus = 15 %: "intenciones claras", "suficientes variantes",
"basadas en información real de la universidad").

1. **Mínimo 20 variantes por intención.** Más es mejor si son realmente distintas.
2. **Variantes variadas:** sinónimos, distinto orden, preguntas cortas y largas, formales e
   informales, con y sin signos o acentos, alguna con faltas de ortografía comunes.
   No repitas la misma frase cambiando una sola palabra.
3. **Sin duplicados**, ni dentro de una intención ni entre intenciones.
4. **Intenciones que no se pisen.** Si una pregunta podría ser de dos intenciones, redefinan
   los límites entre ellas o fusiónenlas. Avisen en el grupo.
5. **Respuestas reales.** La respuesta oficial se copia o resume de una fuente oficial de la
   UPQ (sitio web, convocatoria, reglamento) y la fuente se anota en la columna `fuente`.
   No inventen datos como costos, fechas, teléfonos o requisitos.

## Origen de los datos

El corpus se armó el 29 de noviembre de 2026 a partir de dos archivos que reunió el equipo
(ver D8 en [docs/decisiones.md](../docs/decisiones.md)):

1. **Base:** un CSV con 19 intenciones (todas menos `fuera_de_tema`), una respuesta oficial y su fuente por intención.
   De ahí salen **todas las respuestas**. Se quitaron 25 preguntas que la respuesta de su
   intención no contesta (factura, NC, estacionamiento, historia de la universidad…) y se
   movieron 16 a la intención cuya respuesta sí las contesta (por ejemplo, "de qué trata la
   carrera de Mecatrónica" pasó a `orientacion_vocacional`, que describe cada carrera).
2. **Variantes extra:** de un segundo archivo con ~4,500 preguntas se tomaron **solo
   preguntas**, nunca respuestas. Se quitaron las muletillas de plantilla ("Hola,",
   "¿Podrías decirme si…") y los duplicados, y se revisó a mano cada pregunta para aceptar
   solo las que la respuesta oficial sí contesta.
3. **12 variantes escritas a mano** en `costos_pagos` y `reinscripcion`, que quedaban cerca
   del mínimo de 20.

Las intenciones de la UPQ tienen como máximo 57 preguntas, para que ninguna domine el entrenamiento; `fuera_de_tema` tiene más porque las preguntas ajenas son más variadas.

## Tablero de intenciones

20 intenciones: 16 de información de la UPQ, 3 de conversación (`saludo`, `despedida`,
`agradecimiento`) y 1 de preguntas ajenas (`fuera_de_tema`). La fuente de cada una está en la columna `fuente` de su CSV.
**Estado "Revisar"**: el responsable confirma que los datos de la respuesta (costos, fechas,
extensiones) coinciden con la fuente y que sus preguntas están bien etiquetadas.

| Intención | Responsable | Variantes | Estado |
|---|---|---|---|
| `admision` | @shdwst-dev | 45 | Revisar |
| `becas` | @Jennyfer-PM | 45 | Revisar |
| `biblioteca_actividades` | @Rodrigo-Abed-Cruz-Diaz | 50 | Revisar |
| `calendario_escolar` | @richConducted11 | 52 | Revisar |
| `contacto_horarios` | @Rodrigo-Abed-Cruz-Diaz | 33 | Revisar |
| `costos_pagos` | @shdwst-dev | 41 | Revisar |
| `estadias` | @Jennyfer-PM | 34 | Revisar |
| `ingles_idiomas` | @Rodrigo-Abed-Cruz-Diaz | 32 | Revisar |
| `movilidad_intercambio` | @Jennyfer-PM | 32 | Revisar |
| `oferta_educativa` | @richConducted11 | 45 | Revisar |
| `orientacion_vocacional` | @richConducted11 | 45 | Revisar |
| `reinscripcion` | @shdwst-dev | 24 | Revisar |
| `servicio_social` | @Jennyfer-PM | 33 | Revisar |
| `servicios_escolares` | @shdwst-dev | 38 | Revisar |
| `titulacion` | @richConducted11 | 45 | Revisar |
| `ubicacion_transporte` | @Rodrigo-Abed-Cruz-Diaz | 57 | Revisar |
| `saludo` | — | 27 | Listo |
| `despedida` | — | 26 | Listo |
| `agradecimiento` | — | 26 | Listo |
| `fuera_de_tema` | — | 73 | Listo |

## Intención `fuera_de_tema`

Son 73 preguntas que **no** son de la UPQ (clima, recetas, cultura general, trámites de otras instituciones, insultos…), varias con palabras de la universidad a propósito ("cuánto cuesta un celular", "a qué hora cierra el oxxo"). Sirven para que el modelo aprenda a no meter cualquier pregunta ajena en un tema de la UPQ. Su respuesta es un mensaje genérico que dice de qué temas sí puede hablar. Las preguntas con las que se **evalúa** el *fallback* (34, en el notebook) son otras y no están en el corpus.
