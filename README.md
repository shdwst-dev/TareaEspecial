# Chatbot de información oficial de la UPQ

**Tarea Especial 2 · Fundamentos de Inteligencia Artificial · 3er parcial**

Sistema de recuperación y clasificación de texto con **aprendizaje supervisado** que responde
preguntas frecuentes sobre información general y oficial de la Universidad Politécnica de
Querétaro (UPQ). El texto se vectoriza con **TF-IDF**, se comparan **dos clasificadores
supervisados** de scikit-learn y el modelo elegido se usa en una interfaz de chat hecha con
**Streamlit**, con *fallback* por umbral de confianza. Todo corre localmente, sin APIs
comerciales ni servicios en la nube.

## Cómo funciona

```
pregunta → limpieza (src/limpieza.py) → TF-IDF de caracteres → Regresión Logística → intención
                                                                                       │
              confianza ≥ 0.6 y es un tema de la UPQ  →  respuesta oficial de esa intención
              confianza baja o pregunta ajena         →  mensaje de fallback
```

El corpus tiene **803 preguntas en 20 intenciones**: 16 de información de la UPQ, 3 de
conversación (saludo, despedida, agradecimiento) y `fuera_de_tema`, con preguntas ajenas a la
universidad.

## Resultados

Los dos modelos usan el mismo corpus, la misma limpieza, el mismo TF-IDF (pedazos de 2 a 5
caracteres) y la misma partición 80/20 estratificada, además de validación cruzada de 5
particiones.

| Modelo | Accuracy | Precisión (macro) | Recall (macro) | F1 (macro) | F1 en validación cruzada |
|---|---|---|---|---|---|
| **Regresión Logística** | **0.863** | **0.874** | **0.862** | **0.862** | **0.844 ± 0.026** |
| Naive Bayes multinomial | 0.826 | 0.835 | 0.838 | 0.824 | 0.808 ± 0.032 |

Se eligió la **Regresión Logística**: gana en las cuatro métricas y en la validación cruzada, y
sus probabilidades sirven mejor para el *fallback* (Naive Bayes da confianzas altas aunque se
equivoque). Con el umbral 0.6 rechaza el 97 % de 34 preguntas ajenas que no están en el corpus,
a cambio de mandar al *fallback* parte de las preguntas válidas (responde el 60 % de las del
conjunto de prueba): se priorizó no dar una respuesta equivocada. Las matrices de confusión, el
análisis de errores y la tabla de umbrales están en el
[notebook](notebooks/chatbot_upq.ipynb); las decisiones y sus motivos, en
[docs/decisiones.md](docs/decisiones.md).

## Equipo

| Integrante | Usuario de GitHub | Rol |
|---|---|---|
| Karol Iván | [shdwst-dev](https://github.com/shdwst-dev) | Coordinación y corpus |
| Ricardo | [richConducted11](https://github.com/richConducted11) | Modelos: TF-IDF y clasificadores |
| Jenny | [Jennyfer-PM](https://github.com/Jennyfer-PM) | Evaluación y métricas |
| Rodrigo | [Rodrigo-Abed-Cruz-Diaz](https://github.com/Rodrigo-Abed-Cruz-Diaz) | Interfaz y *fallback* |

Las tareas de cada quien están en los
[Issues del repositorio](https://github.com/shdwst-dev/TareaEspecial/issues); el reparto
completo y el calendario, en el [plan de trabajo](docs/plan_de_trabajo.md).

## Requisitos

- Python 3.11 o superior (probado con 3.14.6)
- Git

## Instalación

```bash
git clone https://github.com/shdwst-dev/TareaEspecial.git
cd TareaEspecial

# Crear y activar el entorno virtual
python -m venv .venv             # en algunos Linux / macOS: python3
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows (PowerShell o CMD)

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

### 1. Generar el corpus

El corpus final `data/corpus.csv` se arma uniendo los archivos de `data/intenciones/` (uno
por intención). Ya viene generado en el repositorio; solo hace falta volver a correrlo si
se edita algún archivo de `data/intenciones/`:

```bash
python -m src.generar_corpus
```

Formato, reglas y origen de los datos en [data/README.md](data/README.md).

### 2. Entrenar y evaluar el modelo

Todo el ciclo está en el notebook [`notebooks/chatbot_upq.ipynb`](notebooks/chatbot_upq.ipynb):
carga del corpus, limpieza, TF-IDF, partición entrenamiento/prueba, comparación de dos
algoritmos (Regresión Logística y Naive Bayes) con F1-score y matrices de confusión, análisis
de errores, elección del umbral del *fallback* y guardado del modelo. Para correrlo:

```bash
jupyter notebook notebooks/chatbot_upq.ipynb
```

y en Jupyter: *Kernel → Restart & Run All*. Al terminar se guarda el modelo entrenado en
`models/modelo.pkl` (un `Pipeline` de scikit-learn con TF-IDF y clasificador). Lanza Jupyter
desde la raíz del repositorio y con el entorno virtual activado (las rutas del notebook ya
son relativas a `notebooks/`). Ya viene un
`modelo.pkl` entrenado en el repositorio; solo hace falta volver a entrenar si cambia el corpus.

### 3. Levantar la interfaz

Desde la raíz del repositorio:

```bash
streamlit run app.py
```

Se abre el chat en el navegador (normalmente `http://localhost:8501`). La app **no entrena**:
carga `models/modelo.pkl`, limpia la pregunta con la misma función del entrenamiento
(`src/limpieza.py`), predice la intención y responde con la respuesta oficial de esa intención
(tomada de `data/corpus.csv`). Si la confianza del modelo es menor que el umbral (`UMBRAL` en
`app.py`, 0.6), responde con un mensaje de *fallback* que sugiere los temas disponibles y el
contacto oficial. La barra lateral permite mover el umbral para ver cómo cambia el
comportamiento, y muestra la intención que predijo el modelo y su confianza en la última pregunta.

Ejemplos para probar: "cuánto cuesta la reinscripción", "hola", "cuándo son las
vacaciones" y una pregunta ajena como "cuál es la capital de Francia" (cae en el *fallback*).

## Limitaciones

- El modelo compara letras y palabras, no entiende el significado. Una pregunta ajena que use las
  mismas palabras que la UPQ ("cuánto cuesta la inscripción al Tec") todavía puede recibir una
  respuesta de la universidad.
- No tiene memoria: cada pregunta se responde sola, así que "¿y si no quiero?" no se entiende.
- Las respuestas son textos fijos tomados de las fuentes anotadas en la columna `fuente` del
  corpus. Fechas y costos cambian cada periodo y habría que actualizarlos.
- El conjunto de prueba es pequeño (161 preguntas) y hay preguntas parecidas entre sí, lo que
  hace un poco optimistas las métricas.

## Estructura del repositorio

```
.
├── README.md               este archivo
├── CONTRIBUTING.md         cómo trabajar con ramas y Pull Requests
├── requirements.txt        dependencias para replicar el entorno
├── app.py                  interfaz de chat en Streamlit con fallback
├── data/
│   ├── README.md           formato del CSV, reglas y tablero de intenciones
│   ├── intenciones/        un CSV por intención (cada integrante edita los suyos)
│   └── corpus.csv          corpus final usado para entrenar (se genera)
├── src/
│   ├── limpieza.py         limpieza del texto (la misma al entrenar y en la app)
│   └── generar_corpus.py   une data/intenciones/ en data/corpus.csv y lo valida
├── notebooks/
│   └── chatbot_upq.ipynb   ciclo de vida del modelo: entrenamiento, evaluación y guardado
├── models/
│   └── modelo.pkl          modelo entrenado (Pipeline TF-IDF + Regresión Logística)
└── docs/
    ├── plan_de_trabajo.md  roles, calendario y checklist de entrega
    └── decisiones.md       decisiones técnicas tomadas y pendientes
```

## Cumplimiento de requisitos

| Requisito de la tarea | Dónde se cubre | Estado |
|---|---|---|
| Corpus CSV con 10–15 intenciones y ≥ 20 variantes por intención | `data/corpus.csv` (20 intenciones, 803 preguntas) | Listo |
| Vectorización con TF-IDF | `notebooks/chatbot_upq.ipynb` | Listo |
| Dos algoritmos supervisados con el mismo conjunto de datos y la misma evaluación | `notebooks/chatbot_upq.ipynb` | Listo |
| Comparación con F1-score y matriz de confusión, y justificación del modelo elegido | `notebooks/chatbot_upq.ipynb`, `docs/decisiones.md` (D13) | Listo |
| Interfaz de chat en Streamlit con *fallback* por umbral de confianza | `app.py`, `docs/decisiones.md` (D14) | Listo |
| `requirements.txt` y README con pasos para entrenar y levantar la interfaz | raíz del repositorio | Listo, versiones fijas |
| Notebook `.ipynb` documentado | `notebooks/chatbot_upq.ipynb` | Listo |
| Archivos del modelo entrenado (`modelo.pkl`, `vectorizador.pkl` o equivalente) | `models/modelo.pkl` (D12) | Listo |

## Documentación

- [Plan de trabajo](docs/plan_de_trabajo.md): roles, calendario y checklist de entrega
- [Decisiones técnicas](docs/decisiones.md): qué se decidió, qué falta y por qué
- [Guía de contribución](CONTRIBUTING.md): flujo con ramas y Pull Requests
- [Formato del corpus](data/README.md)
