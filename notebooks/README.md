# `notebooks/` — ciclo de vida del modelo

Aquí va el notebook `.ipynb` documentado que pide la tarea (`chatbot_upq.ipynb`).

## Qué debe mostrar el notebook

Según la tarea, el notebook debe evidenciar, en este orden:

1. **Carga del CSV** (`data/corpus.csv`): tamaño, intenciones y variantes por intención.
2. **Limpieza del texto**: qué se hace (minúsculas, acentos, signos, etc.) con ejemplos de
   antes y después.
3. **Vectorización TF-IDF**: configuración usada y tamaño del vocabulario.
4. **Separación entrenamiento / prueba**: misma partición para ambos modelos.
5. **Comparativa de dos algoritmos supervisados**, con el mismo conjunto de datos y el mismo
   procedimiento de evaluación:
   - F1-score (y precisión / recall) por intención y promedio
   - Matriz de confusión de cada modelo
   - Interpretación: qué intenciones se confunden y por qué
6. **Selección y justificación** del modelo final.
7. **Umbral de confianza** para el *fallback*: cómo se eligió.
8. **Guardado** de los archivos del modelo en `models/`.

Cada sección lleva una celda de texto (Markdown) que explique qué se hace y qué significan
los resultados. La rúbrica premia interpretar, no solo mostrar números.

## Reglas

- Una sola persona edita el notebook a la vez (avisen en el grupo); git no mezcla bien los `.ipynb`.
- Antes de hacer commit: *Restart & Run All*. Las salidas se suben porque son la evidencia.
- Rutas relativas a la raíz del repositorio (`data/corpus.csv`), nunca rutas de tu computadora.
- Semilla fija (`random_state`) para que los resultados se puedan reproducir.
