"""Interfaz de chat del chatbot de información oficial de la UPQ.

Uso, desde la raíz del repositorio:
    streamlit run app.py

Según la tarea, esta app NO entrena. Solo hace cinco cosas:

1. Carga el modelo ya entrenado de models/ (una sola vez, con @st.cache_resource).
2. Recibe la pregunta del usuario en un chat (st.chat_input / st.chat_message).
3. Limpia el texto con la MISMA función que se usó al entrenar (src/limpieza.py).
4. Aplica el fallback: si la confianza del modelo es menor que el umbral, no se arriesga
   a contestar algo equivocado y responde con un mensaje de ayuda.
5. Si la confianza alcanza el umbral, responde con la respuesta oficial de la intención.

La confianza es la probabilidad más alta que da predict_proba: el modelo reparte una
probabilidad entre todas las intenciones y nos quedamos con la mayor.
"""

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from src.limpieza import limpiar_texto

# ── Configuración ────────────────────────────────────────────────────────────

RAIZ = Path(__file__).resolve().parent
CARPETA_MODELOS = RAIZ / "models"
ARCHIVO_CORPUS = RAIZ / "data" / "corpus.csv"

# Umbral de confianza para el fallback. Valor provisional: Jenny lo define en la
# evaluación (issue #10) y aquí solo se cambia este número. Con 19 intenciones la
# probabilidad se reparte mucho: con el modelo provisional "hola" sale con ~0.38 y una
# pregunta fuera de tema ("capital de Francia") con ~0.18, por eso 0.5 era demasiado alto.
UMBRAL = 0.3

# Archivos del modelo, en orden de preferencia (formato pendiente, ver P8 en docs/decisiones.md):
#   a) modelo.pkl + vectorizador.pkl  -> clasificador y TF-IDF guardados por separado
#   b) modelo.pkl solo                -> un Pipeline de scikit-learn (TF-IDF + clasificador)
#   c) provisional.pkl                -> Pipeline de prueba de borrador_modelo.py (no se sube)
ARCHIVO_MODELO = CARPETA_MODELOS / "modelo.pkl"
ARCHIVO_VECTORIZADOR = CARPETA_MODELOS / "vectorizador.pkl"
ARCHIVO_PROVISIONAL = CARPETA_MODELOS / "provisional.pkl"

# Nombres legibles de las intenciones de información, para sugerir temas en el fallback.
TEMAS = {
    "admision": "admisión",
    "becas": "becas",
    "biblioteca_actividades": "biblioteca, deportes y cultura",
    "calendario_escolar": "calendario escolar",
    "contacto_horarios": "teléfonos y contacto",
    "costos_pagos": "costos y pagos",
    "estadias": "estadías",
    "ingles_idiomas": "inglés",
    "movilidad_intercambio": "movilidad e intercambio",
    "oferta_educativa": "carreras y posgrados",
    "orientacion_vocacional": "orientación vocacional",
    "reinscripcion": "reinscripción",
    "servicio_social": "servicio social",
    "servicios_escolares": "servicios escolares",
    "titulacion": "titulación",
    "ubicacion_transporte": "ubicación y transporte",
}

# Contacto oficial (directorio de upq.mx) para cuando el chatbot no entiende la pregunta.
CONTACTO = "el conmutador 442 101 9000 o el correo comunicacion@upq.mx"


# ── Carga (una sola vez por sesión del servidor) ─────────────────────────────

@st.cache_resource
def cargar_modelo():
    """Carga el modelo de models/. Regresa (modelo, vectorizador o None, nombre del archivo)."""
    if ARCHIVO_MODELO.exists() and ARCHIVO_VECTORIZADOR.exists():
        return joblib.load(ARCHIVO_MODELO), joblib.load(ARCHIVO_VECTORIZADOR), "modelo.pkl + vectorizador.pkl"
    if ARCHIVO_MODELO.exists():
        return joblib.load(ARCHIVO_MODELO), None, "modelo.pkl"
    if ARCHIVO_PROVISIONAL.exists():
        return joblib.load(ARCHIVO_PROVISIONAL), None, "provisional.pkl (de prueba)"
    return None, None, None


@st.cache_resource
def cargar_respuestas():
    """Diccionario intención -> respuesta oficial, tomado del corpus (una respuesta por intención)."""
    corpus = pd.read_csv(ARCHIVO_CORPUS, encoding="utf-8", dtype=str)
    return corpus.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()


# ── Lógica de respuesta ──────────────────────────────────────────────────────

def predecir(modelo, vectorizador, texto_limpio):
    """Regresa (intención más probable, confianza entre 0 y 1)."""
    entrada = [texto_limpio]
    if vectorizador is not None:
        # Modelo y vectorizador separados: primero se convierte el texto a TF-IDF.
        entrada = vectorizador.transform(entrada)
    probabilidades = modelo.predict_proba(entrada)[0]
    indice = probabilidades.argmax()
    return modelo.classes_[indice], float(probabilidades[indice])


def mensaje_fallback():
    temas = ", ".join(TEMAS.values())
    return (
        "Perdón, no entendí tu pregunta o no tengo información oficial sobre eso. "
        f"Puedo ayudarte con: {temas}. Intenta escribirla de otra forma, "
        f"o comunícate a la UPQ por {CONTACTO}."
    )


def responder(pregunta, modelo, vectorizador, respuestas):
    """Regresa un diccionario con la respuesta y los datos para la barra lateral."""
    limpia = limpiar_texto(pregunta)
    if not limpia:
        # Solo signos o espacios: no hay nada que clasificar.
        return {"respuesta": mensaje_fallback(), "intencion": None, "confianza": 0.0, "fallback": True}

    intencion, confianza = predecir(modelo, vectorizador, limpia)
    if confianza < UMBRAL or intencion not in respuestas:
        return {"respuesta": mensaje_fallback(), "intencion": intencion, "confianza": confianza, "fallback": True}
    return {"respuesta": respuestas[intencion], "intencion": intencion, "confianza": confianza, "fallback": False}


# ── Interfaz ─────────────────────────────────────────────────────────────────

st.set_page_config(page_title="Chatbot UPQ", page_icon="🎓")
st.title("Chatbot de información de la UPQ")
st.caption("Pregunta sobre admisión, becas, transporte, inglés, titulación y más.")

modelo, vectorizador, nombre_modelo = cargar_modelo()
if modelo is None:
    st.error(
        "No encontré un modelo en `models/`. Entrena el modelo (notebook) o crea uno "
        "provisional con `python borrador_modelo.py`."
    )
    st.stop()
respuestas = cargar_respuestas()

# El historial vive en st.session_state para no perderse cuando Streamlit vuelve a correr el script.
if "historial" not in st.session_state:
    st.session_state.historial = [
        {"rol": "assistant", "texto": "¡Hola! Soy el chatbot de la UPQ. ¿En qué te puedo ayudar?"}
    ]

pregunta = st.chat_input("Escribe tu pregunta")
if pregunta:
    resultado = responder(pregunta, modelo, vectorizador, respuestas)
    st.session_state.historial.append({"rol": "user", "texto": pregunta})
    st.session_state.historial.append({"rol": "assistant", "texto": resultado["respuesta"]})
    st.session_state.ultimo = resultado

for mensaje in st.session_state.historial:
    with st.chat_message(mensaje["rol"]):
        st.write(mensaje["texto"])

# Barra lateral: ayuda a explicar en la defensa qué decidió el modelo y por qué.
with st.sidebar:
    st.header("¿Qué entendió el modelo?")
    ultimo = st.session_state.get("ultimo")
    if ultimo is None:
        st.write("Escribe una pregunta para ver la intención predicha y la confianza.")
    else:
        st.markdown(f"**Intención predicha:** `{ultimo['intencion'] or '—'}`")
        st.metric("Confianza", f"{ultimo['confianza']:.0%}")
        st.progress(ultimo["confianza"])
        if ultimo["fallback"]:
            st.warning(f"Confianza menor que el umbral ({UMBRAL:.0%}): se usó el fallback.")
        else:
            st.success(f"Confianza mayor o igual que el umbral ({UMBRAL:.0%}): se dio la respuesta oficial.")
    st.divider()
    st.caption(f"Umbral de confianza: {UMBRAL:.0%}")
    st.caption(f"Modelo: {nombre_modelo}")
