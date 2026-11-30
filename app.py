"""Interfaz de chat del chatbot de información oficial de la UPQ.

Uso, desde la raíz del repositorio:
    streamlit run app.py

Según la tarea, esta app NO entrena. Solo hace cinco cosas:

1. Carga el modelo ya entrenado de models/ (una sola vez, con @st.cache_resource).
2. Recibe la pregunta del usuario en un chat (st.chat_input) y guarda el historial en
   st.session_state.
3. Limpia el texto con la MISMA función que se usó al entrenar (src/limpieza.py).
4. Aplica el fallback: si la confianza del modelo es menor que el umbral, no se arriesga
   a contestar algo equivocado y responde con un mensaje de ayuda.
5. Si la confianza alcanza el umbral, responde con la respuesta oficial de la intención.

La confianza es la probabilidad más alta que da predict_proba: el modelo reparte una
probabilidad entre todas las intenciones y nos quedamos con la mayor.
"""

import html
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
# evaluación (issue #10) y aquí solo se cambia este número. Es el valor con el que arranca
# el slider de la barra lateral, que permite moverlo en vivo durante la defensa. Con 19 intenciones la
# probabilidad se reparte mucho: con el modelo provisional "hola" sale con ~0.38 y una
# pregunta fuera de tema ("capital de Francia") con ~0.18, por eso 0.5 era demasiado alto.
UMBRAL = 0.4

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


def responder(pregunta, modelo, vectorizador, respuestas, umbral):
    """Regresa la respuesta oficial de la intención predicha, o el fallback si la confianza es baja."""
    limpia = limpiar_texto(pregunta)
    if not limpia:
        # Solo signos o espacios: no hay nada que clasificar.
        return mensaje_fallback()

    intencion, confianza = predecir(modelo, vectorizador, limpia)
    if confianza < umbral or intencion not in respuestas:
        return mensaje_fallback()
    return respuestas[intencion]


# ── Interfaz ─────────────────────────────────────────────────────────────────

BIENVENIDA = (
    "¡Hola! Te doy la bienvenida.\n\n"
    "Soy el Asistente Virtual UPQ. Puedo orientarte sobre admisión, carreras, becas, "
    "costos, transporte, inglés, titulación y otros trámites. ¿Qué te gustaría saber?"
)

# Estilo sencillo: cada mensaje es un recuadro gris, sin íconos ni barra superior.
ESTILO = """
<style>
/* Tipografía del sistema (parecida a Inter del diseño); no se descarga nada de internet. */
html, body, [class*="st-"], .mensaje, h1 {
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
}
[data-testid="stHeading"] h1, [data-testid="stHeading"] h1 * {
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif !important;
    color: #000; font-weight: 700; letter-spacing: -0.01em;
}
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stSliderThumbValue"], [data-testid="stSliderTickBar"] { display: none; }
.mensaje {
    background: #f0f2f6;
    border-radius: 4px;
    padding: 0.9rem 1.3rem;
    margin-bottom: 1.2rem;
    color: #31333f;
    line-height: 1.6;
}
</style>
"""


def mostrar_mensaje(texto):
    """Dibuja un mensaje como recuadro gris. Se escapa el texto para que el HTML del usuario no se ejecute."""
    parrafos = html.escape(texto).replace("\n", "<br>")
    st.markdown(f'<div class="mensaje">{parrafos}</div>', unsafe_allow_html=True)


st.set_page_config(page_title="Asistente Virtual UPQ", page_icon="🎓")
st.markdown(ESTILO, unsafe_allow_html=True)
st.title("Asistente Virtual UPQ")

modelo, vectorizador, _ = cargar_modelo()
if modelo is None:
    st.error(
        "No encontré un modelo en `models/`. Entrena el modelo (notebook) o crea uno "
        "provisional con `python borrador_modelo.py`."
    )
    st.stop()
respuestas = cargar_respuestas()

# Barra lateral: solo el umbral. Moverlo permite mostrar en la defensa qué pasa si sube o baja.
with st.sidebar:
    valor_actual = st.session_state.get("umbral", UMBRAL)
    umbral = st.slider(f"Umbral de confianza ({valor_actual:.2f})", 0.0, 1.0, UMBRAL, 0.01, key="umbral")

# El historial vive en st.session_state para no perderse cuando Streamlit vuelve a correr el script.
if "historial" not in st.session_state:
    st.session_state.historial = [BIENVENIDA]

pregunta = st.chat_input("Escribe tu pregunta sobre la UPQ...")
if pregunta:
    st.session_state.historial.append(pregunta)
    st.session_state.historial.append(responder(pregunta, modelo, vectorizador, respuestas, umbral))

for mensaje in st.session_state.historial:
    mostrar_mensaje(mensaje)
