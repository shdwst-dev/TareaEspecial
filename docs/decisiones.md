# Decisiones técnicas

Registro de lo que el equipo decide y por qué. Sirve para que todos trabajen con las mismas
reglas y para preparar la defensa (10 % de la rúbrica es explicar por qué se eligió cada cosa).

Cuando se tome una decisión pendiente, muévanla a "Decididas" con la fecha y el motivo.

## Decididas

| # | Decisión | Elección | Fecha | Motivo |
|---|---|---|---|---|
| D1 | Interfaz | **Streamlit** | 2026-11-19 | Tiene componentes de chat (`st.chat_message`, `st.chat_input`) y una barra lateral donde se puede mostrar la intención predicha, la confianza y el umbral, lo que ayuda a explicar el modelo en la defensa. |
| D2 | Organización del corpus | **Un CSV por intención** en `data/intenciones/`, unidos en `data/corpus.csv` | 2026-11-19 | Cada quien edita solo sus archivos: no hay conflictos de merge y queda claro quién es responsable de cada intención. |
| D3 | Repositorio y flujo | **GitHub con ramas y Pull Requests**, 1 revisión para hacer merge a `main` | 2026-11-19 | Evita pisarse cambios y deja un historial limpio, que es el criterio de desempate. |
| D4 | Formato del corpus | Columnas `texto`, `intencion`, `respuesta`; UTF-8, separado por comas | 2026-11-19 | Son las columnas que pide la tarea (texto, intención y respuesta oficial). Detalle en [data/README.md](../data/README.md). |

## Pendientes

### P1 · Lista de intenciones
Entre 10 y 15, con responsable y fuente oficial cada una. Se registran en el tablero de
[data/README.md](../data/README.md). Propuesta: 3 por integrante.

### P2 · Preprocesamiento del texto
Opciones a combinar: minúsculas · quitar acentos · quitar signos de puntuación · quitar
*stopwords* en español · *stemming* o lematización · normalizar números.
- scikit-learn no trae *stopwords* en español; habría que escribir la lista o usar otra
  librería (por ejemplo NLTK), y agregarla a `requirements.txt`.
- Quitar *stopwords* puede borrar palabras que sí distinguen intenciones ("cuándo", "dónde").
  Conviene probar con y sin.

### P3 · Configuración de TF-IDF
- Unidades: palabras sueltas, pares de palabras (`ngram_range=(1, 2)`) o n-gramas de
  caracteres (aguantan mejor las faltas de ortografía).
- Otros parámetros a considerar: `min_df`, `max_df`, `sublinear_tf`.

### P4 · Algoritmos a comparar (mínimo 2)
Candidatos: SVM lineal, Regresión Logística, Naive Bayes multinomial o complementario, KNN.
- Para el *fallback* se necesita una medida de confianza. Regresión Logística y Naive Bayes
  dan probabilidades (`predict_proba`). `LinearSVC` no; habría que usar `decision_function`
  o calibrarlo con `CalibratedClassifierCV`. KNN da probabilidades poco finas con pocos vecinos.

### P5 · Procedimiento de evaluación
Tiene que ser el mismo para los dos algoritmos.
- Separación entrenamiento/prueba estratificada (proporción por definir, ej. 80/20) con semilla fija.
- ¿Además validación cruzada? Con ~20 ejemplos por intención el conjunto de prueba es chico
  (~4 por intención con 80/20) y los resultados varían mucho según la partición.
- El vectorizador se ajusta solo con entrenamiento (un `Pipeline` lo garantiza).
- Métricas: F1 por intención y promedio *macro*, precisión, recall, matriz de confusión.
- Ojo con variantes casi idénticas repartidas entre entrenamiento y prueba: inflan el resultado.

### P6 · Criterio para elegir el modelo final
Ej.: mayor F1 *macro* en prueba; en empate, el que dé mejor confianza para el *fallback* o el
más fácil de explicar.

### P7 · Fallback
- Medida de confianza: probabilidad máxima, margen entre las dos mejores, etc. (depende de P4).
- Cómo elegir el umbral: probar con preguntas fuera de tema y con preguntas válidas que el
  modelo no vio, y buscar el valor que separe mejor ambos grupos.
- Texto del mensaje de *fallback* (ej. sugerir temas disponibles o un contacto oficial).

### P8 · Archivos del modelo
- `modelo.pkl` + `vectorizador.pkl` por separado (como sugiere la tarea) o un solo `Pipeline`.
- `joblib` o `pickle`.

### P9 · Dónde vive el código de entrenamiento
Solo en el notebook, en un script de entrenamiento, o en `src/` usado por ambos. Lo
importante: la limpieza de texto debe ser la misma función en entrenamiento y en `app.py`.

### P10 · Versión de Python y dependencias
Acordar una versión de Python para todos y fijar versiones exactas en `requirements.txt`
antes de entregar (los `.pkl` dependen de la versión de scikit-learn).

### P11 · Idioma de los nombres en el código
Español o inglés para variables y funciones. La documentación y los commits van en español.

### P12 · Intenciones de conversación
¿Agregar `saludo`, `despedida` o `agradecimiento` además de las de información oficial?
Hacen el chat más natural, pero no cuentan como información de la universidad.

### P13 · Columna de fuente en el CSV
¿Agregar una columna `fuente` al corpus? Haría evidente que la información es real; la
tarea solo pide texto, intención y respuesta.

### P14 · Formato de la defensa
La rúbrica habla de "presentación o reporte". Definir si llevan diapositivas, demo en vivo o ambos.
