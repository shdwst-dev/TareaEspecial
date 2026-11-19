# Plan de trabajo

> Propuesta inicial. Ajusten roles y fechas en la primera reunión y actualicen este archivo.

## Fechas clave

| Fecha | Qué |
|---|---|
| **Martes 1 de diciembre de 2026, 11:00 a.m.** | Fecha límite de entrega: un integrante sube a Classroom solo la liga del repositorio y menciona a todo el equipo |
| **Jueves 3 y viernes 4 de diciembre de 2026** | Revisión presencial en clase |

Premio según la rúbrica: 1er lugar exento del examen del 3er parcial, 2do lugar +2.0 puntos,
3er lugar +1.0 punto. Los empates se deciden por la limpieza y documentación del repositorio.

## Rúbrica

| Criterio | Peso | Qué piden para "Excelente" |
|---|---|---|
| Corpus de datos | 15 % | CSV bien estructurado, 10–15 intenciones claras, suficientes variantes, información real; preprocesamiento evidente y correcto |
| Modelo supervisado | 35 % | Dos algoritmos con librerías estándar, separación entrenamiento/prueba, TF-IDF correcto |
| Evaluación y métricas | 20 % | Matriz de confusión, precisión, recall o F1, **e interpretación** de los resultados |
| Interfaz y lógica de respuesta | 20 % | Chat fluido, intención predicha → respuesta oficial correcta, *fallback* adecuado |
| Explicación y defensa | 10 % | Dominio total: por qué ese algoritmo y cómo se aplicaron los conceptos del curso |

## Roles (propuesta)

Todos trabajan en el corpus y todos deben poder defender el proyecto completo; los roles
indican quién es responsable de que cada parte quede terminada.

| Rol | Responsable | Entregables | Criterio de la rúbrica |
|---|---|---|---|
| Coordinación e integración | _(nombre)_ | Repo en GitHub, revisión de PRs, unión y validación del corpus, README final, checklist de entrega | Desempate |
| Corpus y preprocesamiento | _(nombre)_ | Calidad del corpus completo, limpieza del texto | Corpus 15 % |
| Vectorización y modelos | _(nombre)_ | TF-IDF, entrenamiento de los dos algoritmos, archivos `.pkl` | Modelo 35 % |
| Evaluación y notebook | _(nombre)_ | Métricas, matrices de confusión, análisis de errores, notebook documentado | Evaluación 20 % |
| Interfaz y *fallback* | _(nombre)_ | `app.py` en Streamlit, lógica y umbral de *fallback* | Interfaz 20 % |
| **Todos** | — | 3 intenciones cada quien (≥ 20 variantes + respuesta oficial con fuente), revisar PRs, preparar la defensa | Defensa 10 % |

## Calendario (propuesta)

| Fechas | Hito |
|---|---|
| Jue 19 – Vie 20 nov | Repositorio en GitHub con los 5 integrantes. Roles asignados. Lista de intenciones con responsable y fuente (P1). |
| Sáb 21 – Mar 24 nov | Corpus: cada quien termina sus 3 intenciones. Decidir preprocesamiento, algoritmos y evaluación (P2–P5). |
| Mié 25 nov | Corpus v1 congelado: `data/corpus.csv` generado y validado. |
| Mié 25 – Vie 27 nov | Limpieza, TF-IDF, dos modelos y métricas. App funcionando con un modelo provisional. |
| Sáb 28 – Dom 29 nov | Modelo final elegido y justificado. `.pkl` finales. Umbral de *fallback* ajustado. Notebook y README completos. |
| Lun 30 nov | Prueba de entrega: clonar el repo en una computadora limpia y seguir el README paso a paso. Fijar versiones en `requirements.txt`. |
| **Mar 1 dic, antes de las 11:00** | Entrega en Classroom. |
| Mié 2 dic | Ensayo de la defensa. |
| Jue 3 / Vie 4 dic | Revisión presencial. |

## Checklist de entrega

- [ ] Repositorio en GitHub con permiso de lectura para el profesor (público o con acceso).
- [ ] `requirements.txt` con versiones fijadas que replican el entorno.
- [ ] `README.md` con pasos para instalar, entrenar y levantar la interfaz, probado en limpio.
- [ ] Notebook `.ipynb` documentado: carga del CSV, limpieza, TF-IDF y comparativa de dos
      algoritmos con matrices de confusión y F1-score.
- [ ] Archivos del modelo entrenado en `models/` (ej. `modelo.pkl`, `vectorizador.pkl`).
- [ ] `app.py` en Streamlit: solo carga el modelo, recibe el input, aplica el *fallback* y responde.
- [ ] `data/corpus.csv` final con columnas de texto, intención y respuesta oficial.
- [ ] Sección "Equipo" del README con los 5 integrantes.
- [ ] Liga entregada en Classroom mencionando a todos los integrantes.

## Preparación para la defensa

Preguntas que conviene que todos sepan contestar:

- ¿Qué hace TF-IDF y por qué sirve para clasificar texto? ¿Qué aporta el IDF?
- ¿Qué limpieza le hicieron al texto y por qué?
- ¿Por qué el vectorizador se ajusta solo con los datos de entrenamiento?
- ¿Cómo funcionan los dos algoritmos que compararon? ¿Por qué eligieron el final?
- ¿Qué es el F1-score? ¿Por qué no basta con el *accuracy*?
- ¿Cómo se lee la matriz de confusión? ¿Qué intenciones se confunden más y por qué?
- ¿Cómo eligieron el umbral de confianza? ¿Qué pasa si se sube o se baja?
- ¿Qué responde el chatbot ante una pregunta que no tiene nada que ver con la UPQ?
