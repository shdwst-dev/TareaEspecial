# `src/` — código compartido

Aquí va el código que usan a la vez el notebook, el entrenamiento y la app, para no
copiar y pegar la misma lógica en varios lugares. Organización y nombres pendientes
(ver P9 en [docs/decisiones.md](../docs/decisiones.md)).

## Qué se espera aquí

| Responsabilidad | Usado por |
|---|---|
| Limpieza y normalización del texto: [`limpieza.py`](limpieza.py) | entrenamiento y `app.py` |
| Unión de `data/intenciones/` en `data/corpus.csv` y validación de reglas: [`generar_corpus.py`](generar_corpus.py) | quien edite el corpus |
| Construcción y entrenamiento del modelo (TF-IDF + clasificador) | entrenamiento y notebook |

## Limpieza del texto

`limpiar_texto()` pasa a minúsculas, quita acentos (conserva la ñ), quita signos de
puntuación y espacios de más. Los números se conservan. Para ver ejemplos de antes y después:

```bash
python -m src.limpieza
```

Desde el notebook (que está en `notebooks/`) hay que agregar la raíz del repositorio al
`sys.path` antes de importar:

```python
import sys
sys.path.append("..")
from src.limpieza import limpiar_texto
```

`app.py` está en la raíz, así que basta con `from src.limpieza import limpiar_texto`.

## Reglas importantes

- **La misma limpieza en entrenamiento y en la app.** Si el modelo se entrena con texto en
  minúsculas y sin acentos, la pregunta del usuario debe pasar exactamente por la misma
  función antes de predecir. Si no, el modelo recibe palabras que nunca vio.
- **`app.py` no entrena.** Según la tarea, la app solo carga el modelo, recibe el texto del
  usuario, aplica el *fallback* y devuelve la respuesta. Todo lo de entrenamiento vive aquí,
  en el notebook o en un script de entrenamiento.
- **Código simple y comentado.** En la defensa cualquier integrante debe poder explicarlo.
