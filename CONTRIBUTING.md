# Guía de contribución

Trabajamos con **ramas y Pull Requests (PR)** en GitHub. Nadie sube cambios directo a `main`.
Así cada cambio pasa por al menos una revisión y el historial queda limpio (en caso de empate,
el profesor desempata por la limpieza y la documentación del repositorio).

## Configuración inicial (una sola vez)

**Quien crea el repositorio:**

1. Crear el repositorio en GitHub y subir este contenido a la rama `main`.
2. Invitar a los otros 3 integrantes: *Settings → Collaborators → Add people*.
3. Proteger `main` (ya está hecho: regla "Proteger main" en *Settings → Rules → Rulesets*):
   - Todo cambio entra por PR con 1 aprobación; nadie hace push directo ni force-push a `main`.
   - Excepción: el administrador del repositorio puede hacer *merge* de sus propios PRs sin
     aprobación (GitHub no deja que el autor apruebe su propio PR).
4. Antes de entregar: dejar el repositorio **público**, o dar acceso de lectura al profesor.

**Cada integrante:**

```bash
git clone <URL-del-repositorio>
cd <carpeta-del-repositorio>
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Flujo de trabajo

Tu tarea está en los [Issues que tienes asignados](https://github.com/shdwst-dev/TareaEspecial/issues/assigned/@me):
cada uno dice qué hacer, para cuándo y cuándo está terminado. Al abrir tu PR escribe
`Closes #<número del Issue>` en la descripción para que se cierre solo al hacer merge.

```bash
# 1. Partir siempre de main actualizado
git switch main
git pull

# 2. Crear una rama para tu cambio
git switch -c corpus/becas

# 3. Trabajar y hacer commits pequeños
git add data/intenciones/becas.csv
git commit -m "corpus: agrega 20 variantes de becas"

# 4. Subir la rama y abrir el Pull Request en GitHub
git push -u origin corpus/becas
```

5. En GitHub, abrir el PR hacia `main` y llenar la plantilla. GitHub agrega automáticamente
   como revisor a @shdwst-dev (archivo `.github/CODEOWNERS`); puedes pedir revisión a alguien
   más del equipo si quieres.
6. Cuando tenga 1 aprobación, hacer *merge* y borrar la rama.

Si `main` avanzó mientras trabajabas, actualiza tu rama antes del merge:

```bash
git switch main && git pull
git switch corpus/becas
git merge main
```

## Nombres de ramas

`<tipo>/<descripcion-corta>`, en minúsculas y con guiones:

| Tipo | Para qué | Ejemplo |
|---|---|---|
| `corpus/` | Agregar o corregir intenciones del corpus | `corpus/becas` |
| `feat/` | Funcionalidad nueva | `feat/app-fallback` |
| `fix/` | Corrección de errores | `fix/limpieza-acentos` |
| `docs/` | Documentación | `docs/readme-instalacion` |
| `modelo/` | Reentrenar y actualizar los `.pkl` | `modelo/entrenamiento-final` |

## Mensajes de commit

En español, en presente y cortos, con el área al inicio:

```
corpus: agrega 20 variantes de becas
app: muestra la confianza de la predicción
docs: explica cómo levantar la interfaz
```

## Reglas del equipo

- **Corpus:** cada quien edita solo los archivos de sus intenciones en `data/intenciones/`.
  Formato y reglas en [data/README.md](data/README.md).
- **Notebook:** los `.ipynb` se mezclan mal en git. Avisa en el grupo antes de editarlo y
  no trabajen dos personas en el mismo notebook a la vez. Antes de hacer commit, ejecuta
  *Restart & Run All* para que las salidas correspondan al código.
- **Modelos (`.pkl`):** se regeneran solo en una rama `modelo/` dedicada, después de que el
  corpus y el código de entrenamiento estén en `main`. No los subas desde otras ramas.
- **Dependencias:** si instalas una librería nueva, agrégala a `requirements.txt` en el mismo PR.
- **Decisiones técnicas:** si tu cambio decide algo (umbral, algoritmo, preprocesamiento),
  regístralo en [docs/decisiones.md](docs/decisiones.md). Sirve para la defensa.
- **No subir:** `.venv/`, credenciales ni datos personales.

## Qué revisar en un Pull Request

- ¿Hace lo que dice la descripción y nada más?
- Corpus: ¿respeta el formato, tiene ≥ 20 variantes y la respuesta viene de una fuente oficial?
- Código: ¿se entiende y está comentado? Todo el equipo debe poder explicarlo en la defensa.
- ¿El notebook o la app siguen corriendo después del cambio?
