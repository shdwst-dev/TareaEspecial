# Corpus de datos

El corpus es el conjunto de preguntas de ejemplo con las que se entrena el clasificador.
Cada pregunta tiene una **intención** (la categoría que el modelo debe predecir) y la
**respuesta oficial** que el chatbot devuelve cuando predice esa intención.

## Archivos

| Ruta | Qué es | Quién la edita |
|---|---|---|
| `intenciones/<intencion>.csv` | Variantes de pregunta de **una** intención | Solo su responsable |
| `corpus.csv` | Corpus final: unión de todos los archivos de `intenciones/` | Se genera, no se edita a mano _(script pendiente)_ |

`corpus.csv` es un entregable de la tarea, así que se sube al repositorio.

## Formato de cada CSV

- Codificación **UTF-8**, separado por **comas**, con fila de encabezados.
- Columnas, en este orden:

| Columna | Contenido | Ejemplo |
|---|---|---|
| `texto` | Una forma de hacer la pregunta, como la escribiría un usuario | `cuanto cuesta la inscripcion` |
| `intencion` | Nombre de la intención; igual al nombre del archivo | `costos` |
| `respuesta` | Respuesta oficial; la misma en todas las filas de la intención | _(texto tomado de la fuente oficial)_ |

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
   UPQ (sitio web, convocatoria, reglamento) y la fuente se anota en el tablero de abajo.
   No inventen datos como costos, fechas, teléfonos o requisitos.

## Tablero de intenciones

Mínimo 10–15 intenciones. Propuesta: 3 por integrante (15 en total).
Lista final pendiente: ver P1 en [docs/decisiones.md](../docs/decisiones.md).

| Intención | Responsable | Fuente oficial (URL o documento) | Variantes | Estado |
|---|---|---|---|---|
| | | | 0 | Por hacer |
| | | | 0 | Por hacer |
| | | | 0 | Por hacer |

Ideas de temas para elegir (verificar primero que haya información oficial de cada uno):
admisión, oferta educativa, costos y cuotas, becas, calendario escolar, ubicación y cómo
llegar, contacto, servicios escolares y trámites, reinscripción, titulación, servicio social,
estadías o prácticas, idiomas, biblioteca, actividades deportivas y culturales.
