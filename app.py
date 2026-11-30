"""Interfaz de chat del chatbot de información oficial de la UPQ.

Uso, desde la raíz del repositorio:
    streamlit run app.py

Según la tarea, esta app NO entrena. Solo hace cinco cosas:

1. Carga el modelo ya entrenado de models/modelo.pkl (una sola vez, con @st.cache_resource).
2. Recibe la pregunta del usuario en un chat (st.chat_input) y guarda el historial en
   st.session_state.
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
ARCHIVO_MODELO = RAIZ / "models" / "modelo.pkl"  # Pipeline de scikit-learn: TF-IDF + clasificador
ARCHIVO_CORPUS = RAIZ / "data" / "corpus.csv"    # de aquí salen las respuestas oficiales

# Umbral de confianza del fallback. Se eligió en la evaluación del notebook y con pruebas de preguntas
# ajenas (ver D14 en docs/decisiones.md): con 0.6 el modelo no respondió ninguna de 18 preguntas que no son
# de la UPQ, a cambio de mandar al fallback ~12 % de las preguntas válidas. Con 0.4 respondía 6 de las 18.
# Es el valor con el que arranca el slider de la barra lateral, que permite moverlo en vivo.
UMBRAL = 0.6

# Temas de ejemplo que se sugieren en el fallback (una lista corta: la completa sería un muro de texto).
TEMAS = "admisión, becas, costos, reinscripción, servicio social, titulación, estadías, inglés, calendario, ubicación y contacto"

INTENCION_AJENA = "fuera_de_tema"  # intención del corpus para preguntas que no son de la UPQ

# Contacto oficial (directorio de upq.mx) para cuando el chatbot no entiende la pregunta.
CONTACTO = "el conmutador 442 101 9000 o el correo comunicacion@upq.mx"


# ── Carga (una sola vez por sesión del servidor) ─────────────────────────────

# st.cache_resource guarda lo cargado en memoria para no leer el archivo en cada mensaje. Para que
# se vuelva a cargar cuando se reentrena el modelo o cambia el corpus, se le pasa la fecha de
# modificación del archivo: si cambia, Streamlit lo trata como una carga nueva.

@st.cache_resource
def _cargar_modelo(fecha_archivo):
    return joblib.load(ARCHIVO_MODELO)


def cargar_modelo():
    """Carga models/modelo.pkl. Regresa None si el archivo no existe."""
    if not ARCHIVO_MODELO.exists():
        return None
    return _cargar_modelo(ARCHIVO_MODELO.stat().st_mtime)


@st.cache_resource
def _cargar_respuestas(fecha_archivo):
    corpus = pd.read_csv(ARCHIVO_CORPUS, encoding="utf-8", dtype=str)
    return corpus.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()


def cargar_respuestas():
    """Diccionario intención -> respuesta oficial, tomado del corpus. Regresa None si falta data/corpus.csv."""
    if not ARCHIVO_CORPUS.exists():
        return None
    return _cargar_respuestas(ARCHIVO_CORPUS.stat().st_mtime)


# ── Lógica de respuesta ──────────────────────────────────────────────────────

def predecir(modelo, texto_limpio):
    """Regresa (intención más probable, confianza entre 0 y 1)."""
    probabilidades = modelo.predict_proba([texto_limpio])[0]
    indice = probabilidades.argmax()
    return modelo.classes_[indice], float(probabilidades[indice])


def mensaje_fallback():
    return (
        "Perdón, no entendí tu pregunta o no tengo información oficial sobre eso. "
        f"Puedo ayudarte con temas como {TEMAS}. "
        "Escribe la pregunta completa (no recuerdo los mensajes anteriores) "
        f"o comunícate a la UPQ por {CONTACTO}."
    )


def responder(pregunta, modelo, respuestas, umbral):
    """Regresa (respuesta, intención predicha, confianza).

    La respuesta es la oficial de la intención predicha, o el fallback si la confianza es
    menor que el umbral. La intención y la confianza se devuelven para mostrarlas en la
    barra lateral.
    """
    limpia = limpiar_texto(pregunta)
    if not limpia:
        # Solo signos o espacios: no hay nada que clasificar.
        return mensaje_fallback(), None, 0.0

    intencion, confianza = predecir(modelo, limpia)
    # Una pregunta clasificada como fuera de tema recibe siempre el mismo mensaje que el fallback.
    if confianza < umbral or intencion == INTENCION_AJENA or intencion not in respuestas:
        return mensaje_fallback(), intencion, confianza
    return respuestas[intencion], intencion, confianza


# ── Interfaz ─────────────────────────────────────────────────────────────────

BIENVENIDA = (
    "¡Hola! Te doy la bienvenida. Soy el Asistente Virtual UPQ. "
    "Puedo orientarte sobre admisión, carreras, becas, costos, transporte, inglés, "
    "titulación y otros trámites. ¿Qué te gustaría saber?"
)

# Preguntas de ejemplo: botones de la barra lateral que mandan la pregunta al chat con un clic.
EJEMPLOS = [
    "¿Cuánto cuesta la reinscripción?",
    "¿Cómo solicito una beca?",
    "¿Dónde está la UPQ?",
    "¿Cuántas horas es el servicio social?",
    "¿Cuál es la capital de Francia?",
]


def mostrar_mensaje(rol, texto):
    """Dibuja un mensaje con los componentes de chat de Streamlit (se adaptan al tema claro u oscuro).

    El signo $ se escapa porque Streamlit lo tomaría como fórmula matemática (los costos
    llevan $). Streamlit no ejecuta HTML en estos textos, así que lo que escriba el usuario
    no puede romper la página.
    """
    avatar = "🎓" if rol == "bot" else None
    with st.chat_message("assistant" if rol == "bot" else "user", avatar=avatar):
        st.markdown(texto.replace("$", "\\$"))


st.set_page_config(page_title="Asistente Virtual UPQ", page_icon="🎓")
st.title("🎓 Asistente Virtual UPQ")
st.caption("Preguntas frecuentes sobre la Universidad Politécnica de Querétaro, con información oficial.")

modelo = cargar_modelo()
if modelo is None:
    st.error(
        "No encontré `models/modelo.pkl`. Entrena el modelo corriendo el notebook "
        "`notebooks/chatbot_upq.ipynb` (ver el README)."
    )
    st.stop()
respuestas = cargar_respuestas()
if respuestas is None:
    st.error("No encontré `data/corpus.csv`. Genéralo con `python -m src.generar_corpus` (ver el README).")
    st.stop()

# El historial vive en st.session_state para no perderse cuando Streamlit vuelve a correr el script.
if "historial" not in st.session_state:
    st.session_state.historial = [{"rol": "bot", "texto": BIENVENIDA}]

# Barra lateral: umbral y ejemplos. Mover el umbral permite mostrar en la defensa qué pasa si
# sube o baja.
pregunta_ejemplo = None
with st.sidebar:
    st.subheader("Umbral de confianza")
    umbral = st.slider("Si la confianza del modelo es menor, responde con el fallback", 0.0, 1.0, UMBRAL, 0.01)
    st.subheader("Prueba preguntar")
    for ejemplo in EJEMPLOS:
        if st.button(ejemplo, use_container_width=True):
            pregunta_ejemplo = ejemplo

pregunta = st.chat_input("Escribe tu pregunta sobre la UPQ...", max_chars=300) or pregunta_ejemplo
if pregunta and pregunta.strip():
    respuesta, intencion, confianza = responder(pregunta, modelo, respuestas, umbral)
    st.session_state.historial.append({"rol": "usuario", "texto": pregunta})
    st.session_state.historial.append({"rol": "bot", "texto": respuesta})
    st.session_state.ultima = (intencion, confianza)

# Barra lateral: qué predijo el modelo para la última pregunta (útil para explicar el umbral).
with st.sidebar:
    if "ultima" in st.session_state:
        intencion, confianza = st.session_state.ultima
        st.subheader("Última pregunta")
        st.write(f"Intención predicha: `{intencion}`" if intencion else "Sin texto que clasificar")
        st.write(f"Confianza: {confianza:.2f}")
        # Se decide con el umbral actual, así que al mover el deslizador este mensaje se actualiza.
        if intencion == INTENCION_AJENA:
            st.write("Clasificada como fuera de tema: respondió con el fallback.")
        elif confianza >= umbral:
            st.write("Respondería con la respuesta oficial.")
        else:
            st.write("Caería en el fallback (confianza menor al umbral).")

for mensaje in st.session_state.historial:
    mostrar_mensaje(mensaje["rol"], mensaje["texto"])
