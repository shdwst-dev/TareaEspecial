"""Une los CSV de data/intenciones/ en data/corpus.csv y revisa que cumplan las reglas.

Cada integrante edita solo los archivos de sus intenciones. Este script los junta en el
corpus final (el que se usa para entrenar y que se entrega) y se detiene si encuentra un
error, para que nunca se entrene con un corpus mal formado.

Uso, desde la raíz del repositorio:
    python -m src.generar_corpus
"""

import sys
from pathlib import Path

import pandas as pd

from src.limpieza import limpiar_texto

RAIZ = Path(__file__).resolve().parent.parent
CARPETA_INTENCIONES = RAIZ / "data" / "intenciones"
ARCHIVO_CORPUS = RAIZ / "data" / "corpus.csv"

COLUMNAS = ["texto", "intencion", "respuesta", "fuente"]
MIN_VARIANTES = 20  # lo pide la tarea: al menos 20 variantes de pregunta por intención


def cargar_intenciones():
    """Lee todos los CSV de data/intenciones/ y los junta en una sola tabla."""
    tablas = []
    for archivo in sorted(CARPETA_INTENCIONES.glob("*.csv")):
        tabla = pd.read_csv(archivo, encoding="utf-8", dtype=str)
        tabla["archivo"] = archivo.stem  # nombre sin ".csv", para revisar que coincida
        tablas.append(tabla)
    if not tablas:
        sys.exit(f"No hay archivos CSV en {CARPETA_INTENCIONES}")
    return pd.concat(tablas, ignore_index=True)


def validar(corpus):
    """Regresa una lista de errores en texto. Si la lista está vacía, el corpus es válido."""
    errores = []

    # 1. Columnas correctas
    faltantes = [c for c in COLUMNAS if c not in corpus.columns]
    if faltantes:
        return [f"Faltan columnas: {faltantes}. Deben ser: {COLUMNAS}"]

    # 2. Ninguna celda vacía
    for columna in COLUMNAS:
        vacias = corpus[corpus[columna].fillna("").str.strip() == ""]
        for _, fila in vacias.iterrows():
            errores.append(f"{fila['archivo']}.csv: '{columna}' vacía en la pregunta '{fila['texto']}'")

    # 3. La intención de cada fila es igual al nombre de su archivo
    distintas = corpus[corpus["intencion"] != corpus["archivo"]]
    for _, fila in distintas.iterrows():
        errores.append(f"{fila['archivo']}.csv: la fila '{fila['texto']}' dice intención '{fila['intencion']}'")

    for intencion, grupo in corpus.groupby("archivo"):
        # 4. Mínimo de variantes
        if len(grupo) < MIN_VARIANTES:
            errores.append(f"{intencion}.csv: tiene {len(grupo)} variantes, mínimo {MIN_VARIANTES}")
        # 5. Una sola respuesta y una sola fuente por intención
        #    (el chatbot devuelve LA respuesta oficial de la intención que predice)
        if grupo["respuesta"].nunique() > 1:
            errores.append(f"{intencion}.csv: tiene {grupo['respuesta'].nunique()} respuestas distintas, debe ser 1")
        if grupo["fuente"].nunique() > 1:
            errores.append(f"{intencion}.csv: tiene {grupo['fuente'].nunique()} fuentes distintas, debe ser 1")

    # 6. Sin preguntas repetidas. Se comparan ya limpias: "¿Hay becas?" y "hay becas" son la misma.
    #    Una pregunta repetida en dos intenciones confunde al modelo; dentro de una sola, infla
    #    la evaluación (la misma pregunta puede caer en entrenamiento y en prueba).
    corpus = corpus.assign(limpia=corpus["texto"].fillna("").map(limpiar_texto))
    repetidas = corpus[corpus.duplicated("limpia", keep=False)].sort_values("limpia")
    for limpia, grupo in repetidas.groupby("limpia"):
        lugares = ", ".join(f"{f['archivo']}: '{f['texto']}'" for _, f in grupo.iterrows())
        errores.append(f"Pregunta repetida ({limpia}) -> {lugares}")

    return errores


def main():
    corpus = cargar_intenciones()
    errores = validar(corpus)
    if errores:
        print(f"El corpus tiene {len(errores)} error(es); no se generó {ARCHIVO_CORPUS.name}:\n")
        for error in errores:
            print("  -", error)
        sys.exit(1)

    corpus[COLUMNAS].to_csv(ARCHIVO_CORPUS, index=False, encoding="utf-8")

    conteo = corpus["intencion"].value_counts().sort_index()
    print(f"Corpus generado: {ARCHIVO_CORPUS.relative_to(RAIZ)}")
    print(f"{len(corpus)} preguntas en {len(conteo)} intenciones\n")
    print(conteo.to_string())


if __name__ == "__main__":
    main()
