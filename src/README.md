# `src/` — código compartido

Aquí va el código que usan a la vez el notebook, el entrenamiento y la app, para no
copiar y pegar la misma lógica en varios lugares. Organización y nombres pendientes
(ver P9 en [docs/decisiones.md](../docs/decisiones.md)).

## Qué se espera aquí

| Responsabilidad | Usado por |
|---|---|
| Limpieza y normalización del texto | entrenamiento y `app.py` |
| Carga del corpus, unión de `data/intenciones/` y validación de mínimos | entrenamiento y notebook |
| Construcción y entrenamiento del modelo (TF-IDF + clasificador) | entrenamiento y notebook |

## Reglas importantes

- **La misma limpieza en entrenamiento y en la app.** Si el modelo se entrena con texto en
  minúsculas y sin acentos, la pregunta del usuario debe pasar exactamente por la misma
  función antes de predecir. Si no, el modelo recibe palabras que nunca vio.
- **`app.py` no entrena.** Según la tarea, la app solo carga el modelo, recibe el texto del
  usuario, aplica el *fallback* y devuelve la respuesta. Todo lo de entrenamiento vive aquí,
  en el notebook o en un script de entrenamiento.
- **Código simple y comentado.** En la defensa cualquier integrante debe poder explicarlo.
