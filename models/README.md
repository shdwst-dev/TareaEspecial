# `models/` — modelo entrenado

Aquí se guardan los archivos que produce el entrenamiento y que carga `app.py`.
La tarea los pide como entregables (por ejemplo `modelo.pkl` y `vectorizador.pkl`),
así que **sí se suben al repositorio**.

Es un solo archivo, `modelo.pkl`: un `Pipeline` de scikit-learn (TF-IDF + clasificador) guardado
con `joblib` (ver D12 en [docs/decisiones.md](../docs/decisiones.md)).

## Reglas

- **No se editan a mano.** Se regeneran corriendo el entrenamiento.
- **Se regeneran cuando cambia el corpus o el preprocesamiento**, en una rama `modelo/`
  dedicada (ver [CONTRIBUTING.md](../CONTRIBUTING.md)).
- **Misma versión de scikit-learn** para entrenar y para cargar. Un `.pkl` entrenado con otra
  versión puede fallar o dar advertencias; por eso hay que fijar la versión en
  `requirements.txt` antes de entregar.
