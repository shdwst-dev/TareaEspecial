# Chatbot de información oficial de la UPQ

**Tarea Especial 2 · Fundamentos de Inteligencia Artificial · 3er parcial**

Sistema de recuperación y clasificación de texto con **aprendizaje supervisado** que responde
preguntas frecuentes sobre información general y oficial de la Universidad Politécnica de
Querétaro (UPQ). El texto se vectoriza con **TF-IDF**, se comparan al menos **dos clasificadores
supervisados** de scikit-learn y el modelo elegido se usa en una interfaz de chat hecha con
**Streamlit**, con *fallback* por umbral de confianza. Todo corre localmente, sin APIs
comerciales ni servicios en la nube.

> **Estado:** en construcción. Ya están el corpus (19 intenciones, 668 preguntas) y la
> limpieza de texto compartida. Faltan el notebook, los modelos entrenados y la interfaz;
> las secciones marcadas con _(pendiente)_ se completan conforme avance el código.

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

- Python 3.10 o superior _(versión exacta pendiente, ver [decisiones](docs/decisiones.md))_
- Git

## Instalación

```bash
git clone <URL-del-repositorio>
cd <carpeta-del-repositorio>

# Crear y activar el entorno virtual
python -m venv .venv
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

### 2. Entrenar el modelo _(pendiente)_

El entrenamiento genera los archivos del modelo en `models/`.
Instrucciones en cuanto exista el código; ver [models/README.md](models/README.md).

### 3. Levantar la interfaz _(pendiente)_

```bash
streamlit run app.py
```

## Estructura del repositorio

```
.
├── README.md               este archivo
├── CONTRIBUTING.md         cómo trabajar con ramas y Pull Requests
├── requirements.txt        dependencias para replicar el entorno
├── app.py                  (pendiente) interfaz de chat en Streamlit
├── data/
│   ├── README.md           formato del CSV, reglas y tablero de intenciones
│   ├── intenciones/        un CSV por intención (cada integrante edita los suyos)
│   └── corpus.csv          corpus final usado para entrenar (se genera)
├── src/
│   ├── limpieza.py         limpieza del texto (la misma al entrenar y en la app)
│   └── generar_corpus.py   une data/intenciones/ en data/corpus.csv y lo valida
├── notebooks/              (pendiente) notebook con el ciclo de vida del modelo
├── models/                 (pendiente) archivos del modelo entrenado (.pkl)
└── docs/
    ├── plan_de_trabajo.md  roles, calendario y checklist de entrega
    └── decisiones.md       decisiones técnicas tomadas y pendientes
```

## Cumplimiento de requisitos

| Requisito de la tarea | Dónde se cubre | Estado |
|---|---|---|
| Corpus CSV con 10–15 intenciones y ≥ 20 variantes por intención | `data/corpus.csv` (19 intenciones, 668 preguntas) | En revisión |
| Vectorización con TF-IDF | `notebooks/`, `src/` | Pendiente |
| Dos algoritmos supervisados con el mismo conjunto de datos y la misma evaluación | `notebooks/` | Pendiente |
| Comparación con F1-score y matriz de confusión, y justificación del modelo elegido | `notebooks/`, `docs/decisiones.md` | Pendiente |
| Interfaz de chat en Streamlit con *fallback* por umbral de confianza | `app.py` | Pendiente |
| `requirements.txt` y README con pasos para entrenar y levantar la interfaz | raíz del repositorio | En progreso |
| Notebook `.ipynb` documentado | `notebooks/` | Pendiente |
| Archivos del modelo entrenado (`modelo.pkl`, `vectorizador.pkl` o equivalente) | `models/` | Pendiente |

## Documentación

- [Plan de trabajo](docs/plan_de_trabajo.md): roles, calendario y checklist de entrega
- [Decisiones técnicas](docs/decisiones.md): qué se decidió, qué falta y por qué
- [Guía de contribución](CONTRIBUTING.md): flujo con ramas y Pull Requests
- [Formato del corpus](data/README.md)
