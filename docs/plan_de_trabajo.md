# Plan de trabajo

> Equipo de 4. Roles y calendario acordados el 29 de noviembre de 2026. Cada tarea es un
> [Issue](https://github.com/shdwst-dev/TareaEspecial/issues) asignado a su responsable,
> con lo que hay que hacer, para cuándo y cuándo se considera terminada.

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

## Roles

Todos revisan el corpus y todos deben poder defender el proyecto completo; los roles
indican quién es responsable de que cada parte quede terminada.

| Rol | Responsable | Entregables | Criterio de la rúbrica | Issue |
|---|---|---|---|---|
| Coordinación y corpus | Karol Iván | Revisión y merge de PRs, corpus final, `requirements.txt` con versiones fijas, README final, prueba en limpio, entrega | Corpus 15 % · desempate | [#12](https://github.com/shdwst-dev/TareaEspecial/issues/12) |
| Modelos | Ricardo | Notebook: carga, limpieza, TF-IDF, dos algoritmos con la misma partición, `.pkl` | Modelo 35 % | [#9](https://github.com/shdwst-dev/TareaEspecial/issues/9) |
| Evaluación | Jenny | Notebook: métricas, matrices de confusión, análisis de errores, modelo elegido, umbral del *fallback* | Evaluación 20 % | [#10](https://github.com/shdwst-dev/TareaEspecial/issues/10) |
| Interfaz | Rodrigo | `app.py` en Streamlit con *fallback* por umbral | Interfaz 20 % | [#11](https://github.com/shdwst-dev/TareaEspecial/issues/11) |
| **Todos** | — | Revisar 4 intenciones cada quien ([#5](https://github.com/shdwst-dev/TareaEspecial/issues/5)–[#8](https://github.com/shdwst-dev/TareaEspecial/issues/8)), revisar PRs, preparar la defensa ([#13](https://github.com/shdwst-dev/TareaEspecial/issues/13)) | Defensa 10 % | |

## Calendario

| Cuándo | Hito | Quién |
|---|---|---|
| Dom 29 nov | Merge del corpus base y de la documentación. Acordar formato de los `.pkl` (P8). Arrancar notebook y `app.py` con un modelo provisional. | Karol · Ricardo · Rodrigo |
| **Lun 30 nov, 10:00** | Revisiones del corpus en PR (4 intenciones cada quien). | Todos |
| Lun 30 nov, 11:00 | Corpus final: merge de revisiones y `data/corpus.csv` regenerado. | Karol |
| Lun 30 nov, 14:00 | Notebook con los dos modelos entrenados con el corpus final y `.pkl` en `models/`. | Ricardo |
| Lun 30 nov, 17:00 | Umbral del *fallback* elegido y comunicado. | Jenny |
| Lun 30 nov, 18:00 | Evaluación completa en el notebook: métricas, matrices, interpretación, modelo elegido. | Jenny |
| Lun 30 nov, 19:00 | `app.py` con el modelo final y el umbral. | Rodrigo |
| Lun 30 nov, 22:00 | Versiones fijas en `requirements.txt`, README final, prueba en limpio y entrega en Classroom. | Karol |
| **Mar 1 dic, 11:00** | Límite de entrega (no dejarlo para esta mañana). | — |
| Mié 2 dic | Ensayo de la defensa. | Todos |
| Jue 3 / Vie 4 dic | Revisión presencial. | Todos |

## Checklist de entrega

- [x] Repositorio en GitHub con permiso de lectura para el profesor (público o con acceso).
- [x] `requirements.txt` con versiones fijadas que replican el entorno.
- [x] `README.md` con pasos para instalar, entrenar y levantar la interfaz, probado en limpio.
- [x] Notebook `.ipynb` documentado: carga del CSV, limpieza, TF-IDF y comparativa de dos
      algoritmos con matrices de confusión y F1-score.
- [x] Archivos del modelo entrenado en `models/` (ej. `modelo.pkl`, `vectorizador.pkl`).
- [x] `app.py` en Streamlit: solo carga el modelo, recibe el input, aplica el *fallback* y responde.
- [x] `data/corpus.csv` final con columnas de texto, intención y respuesta oficial.
- [ ] Sección "Equipo" del README con los 4 integrantes y sus nombres completos.
- [x] Liga entregada en Classroom mencionando a todos los integrantes.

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
