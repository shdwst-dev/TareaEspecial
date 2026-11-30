"""Limpieza del texto antes de vectorizarlo con TF-IDF.

Esta función se usa en DOS lugares y tiene que ser exactamente la misma en ambos:

1. Al entrenar (notebook): se limpia cada pregunta del corpus.
2. Al responder (app.py): se limpia la pregunta que escribe el usuario.

¿Por qué importa? TF-IDF aprende un vocabulario con las palabras del entrenamiento.
Si al entrenar "inscripción" se guardó como "inscripcion" pero la app no quitara el
acento, la palabra del usuario no existiría en el vocabulario y el modelo la ignoraría.

Uso:
    from src.limpieza import limpiar_texto
    limpiar_texto("¿Cuándo es la REINSCRIPCIÓN?")   # -> "cuando es la reinscripcion"
"""

import re
import unicodedata


def quitar_acentos(texto):
    """Quita acentos y diéresis (á -> a, ü -> u), pero conserva la ñ.

    La ñ se conserva porque cambia el significado de la palabra ("año" no es "ano").
    """
    # NFC junta las letras con su acento ("n" + "~" -> "ñ"). Sin esto, un texto que llega descompuesto
    # (por ejemplo, copiado de un PDF o escrito en macOS) perdería la ñ.
    texto = unicodedata.normalize("NFC", texto)
    letras = []
    for letra in texto:
        if letra == "ñ":
            letras.append(letra)
            continue
        # NFD separa la letra de su acento: "á" se vuelve "a" + "´" (acento suelto).
        # Los acentos sueltos son de la categoría Unicode "Mn"; esos se descartan.
        descompuesta = unicodedata.normalize("NFD", letra)
        letras.append("".join(c for c in descompuesta if unicodedata.category(c) != "Mn"))
    return "".join(letras)


def limpiar_texto(texto):
    """Normaliza una pregunta para que el modelo la compare con el corpus.

    Pasos:
    1. Minúsculas: "UPQ", "Upq" y "upq" deben ser la misma palabra.
    2. Sin acentos: los usuarios escriben "inscripcion" o "inscripción" indistintamente.
    3. Sin signos (¿?¡!.,;:"'()…): no ayudan a distinguir intenciones y TF-IDF los
       trataría como ruido. Se reemplazan por espacio para no pegar palabras.
    4. Espacios repetidos se reducen a uno y se quitan los de las orillas.

    Los números se conservan (ej. "2027", "480 horas") porque sí aportan información.
    """
    texto = str(texto).lower()
    texto = quitar_acentos(texto)
    texto = re.sub(r"[^a-z0-9ñ ]", " ", texto)  # todo lo que no sea letra, número o espacio
    texto = " ".join(texto.split())
    return texto


if __name__ == "__main__":
    # Ejemplos para ver el antes y después: python -m src.limpieza
    ejemplos = [
        "¿Cuándo es la REINSCRIPCIÓN?",
        "hola!!! q tal",
        "¿Cuánto cuesta el examen de admisión 2027?",
        "Año escolar, pingüino y   espacios   de más",
    ]
    for ejemplo in ejemplos:
        print(f"{ejemplo!r:50} -> {limpiar_texto(ejemplo)!r}")
