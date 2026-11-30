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
| D5 | Lista de intenciones (antes P1) | **19**: 16 de información de la UPQ + 3 de conversación. Lista en [data/README.md](../data/README.md) | 2026-11-29 | Son las del dataset base que reunió el equipo; cada una tiene respuesta oficial con fuente. La tarea pide "al menos 10–15". |
| D6 | Intenciones de conversación (antes P12) | **Sí**: `saludo`, `despedida`, `agradecimiento` | 2026-11-29 | El chat se siente natural ("hola", "gracias") y esos mensajes no caen en el *fallback*. Su fuente es `interno` porque no son información oficial. |
| D7 | Columna `fuente` (antes P13) | **Sí**, como cuarta columna del corpus | 2026-11-29 | Hace evidente que cada respuesta sale de información real de la UPQ (corpus = 15 % de la rúbrica). |
| D8 | Origen del corpus | Dataset base (respuestas y fuentes) + **solo preguntas** del dataset grande, revisadas a mano | 2026-11-29 | Con 20 variantes por intención el modelo generaliza poco: entrenado con la base y probado con preguntas del dataset grande acertó 62 %. Con las preguntas agregadas, el F1 macro en validación cruzada (5 particiones, LinearSVC) subió de 0.73 a 0.79. Las respuestas del dataset grande no se usaron: hay decenas por intención, muchas evasivas y sin fuente. Detalle en [data/README.md](../data/README.md). |
| D9 | Configuración de TF-IDF (antes P3) | Pedazos de **2 a 5 caracteres** dentro de cada palabra (`analyzer="char_wb"`, `ngram_range=(2, 5)`, `sublinear_tf=True`) | 2026-11-29 | Aguantan faltas de ortografía y abreviaturas ("ke dia", "meca"). En el notebook, con Regresión Logística y la misma partición, el F1 macro fue 0.69 con palabras y 0.79 con caracteres. |
| D10 | Algoritmos a comparar (antes P4) | **Regresión Logística** (`C=10`) y **Naive Bayes multinomial** (`alpha=0.1`) | 2026-11-29 | Los dos son estándar para texto y tienen `predict_proba`, que necesita el *fallback*. Con `C=1` la Regresión Logística daba probabilidades muy bajas aunque acertara. |
| D11 | Procedimiento de evaluación (antes P5) | Una sola partición **80/20 estratificada** con `random_state=42`, la misma para los dos modelos; se compara con F1 macro | 2026-11-29 | Es simple y justa para ambos. Con ~7 preguntas por intención en prueba el resultado varía según la partición; la validación cruzada queda como mejora. |
| D12 | Archivos del modelo (antes P8) | Un solo `Pipeline` (TF-IDF + clasificador) en `models/modelo.pkl`, guardado con `joblib`. La app toma las respuestas de `data/corpus.csv` | 2026-11-29 | Un solo archivo evita que el vectorizador y el modelo queden desfasados, y `app.py` ya lo carga así. Resultado en prueba: Regresión Logística F1 macro 0.881, Naive Bayes 0.825; se guardó Regresión Logística. Entrenado con scikit-learn 1.9.1. |
| D13 | Criterio para elegir el modelo (antes P6) | **Mayor F1 macro en el conjunto de prueba**; la Regresión Logística, 0.881 contra 0.825 de Naive Bayes | 2026-11-30 | La Regresión Logística también gana en accuracy, precisión macro y recall macro. Naive Bayes da probabilidades demasiado altas incluso cuando se equivoca o la pregunta es de otro tema, así que sirve peor para el *fallback*. Evaluación en el notebook, secciones 6 y 7. |
| D14 | Fallback (antes P7) | Confianza = **probabilidad máxima** de `predict_proba`; **umbral 0.4** (constante `UMBRAL` en `app.py`) | 2026-11-30 | Con 0.4 la Regresión Logística responde 80.6 % de las preguntas de prueba (acierta 92.3 % de las que responde) y rechaza 87.5 % de 8 preguntas fuera de tema. Con 0.3 rechazaba solo 50 %; con 0.5 responde 71 %. Son pocas preguntas fuera de tema (cada una vale 12.5 puntos), así que hay que repetir la medición con el corpus final. Mensaje de *fallback*: sugiere los temas y da el conmutador y el correo oficiales. |

## Pendientes

### P2 · Preprocesamiento del texto
Opciones a combinar: minúsculas · quitar acentos · quitar signos de puntuación · quitar
*stopwords* en español · *stemming* o lematización · normalizar números.
- scikit-learn no trae *stopwords* en español; habría que escribir la lista o usar otra
  librería (por ejemplo NLTK), y agregarla a `requirements.txt`.
- Quitar *stopwords* puede borrar palabras que sí distinguen intenciones ("cuándo", "dónde").
  Conviene probar con y sin.

### P9 · Dónde vive el código de entrenamiento
Solo en el notebook, en un script de entrenamiento, o en `src/` usado por ambos. Lo
importante: la limpieza de texto debe ser la misma función en entrenamiento y en `app.py`.

### P10 · Versión de Python y dependencias
Acordar una versión de Python para todos y fijar versiones exactas en `requirements.txt`
antes de entregar (los `.pkl` dependen de la versión de scikit-learn).

### P11 · Idioma de los nombres en el código
Español o inglés para variables y funciones. La documentación y los commits van en español.

### P14 · Formato de la defensa
La rúbrica habla de "presentación o reporte". Definir si llevan diapositivas, demo en vivo o ambos.
