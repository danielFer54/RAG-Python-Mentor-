import time

import streamlit as st

from config import LLM_MODEL
from src.rag import ask_question


# ==========================================
# CONFIGURACIÓN
# ==========================================

st.set_page_config(
    page_title="RAG Python Mentor",
    page_icon="🐍",
    layout="wide"
)


# ==========================================
# BARRA LATERAL
# ==========================================

with st.sidebar:

    st.header("ℹ️ Información")

    st.success("Sistema RAG activo")

    st.markdown(
        f"""
**Modelo LLM**

`{LLM_MODEL}`

**Tecnologías**

- 📚 ChromaDB
- 🔎 LangChain
- 🤖 OpenRouter
- 🐍 Streamlit
- 📄 PyPDF
"""
    )

    st.divider()

    st.markdown(
        """
### Ejemplos de preguntas

- ¿Qué es una lista?
- ¿Qué diferencia hay entre una lista y una tupla?
- ¿Cómo funciona un diccionario?
- ¿Cómo crear una función?
"""
    )


# ==========================================
# ENCABEZADO
# ==========================================

st.title("🐍 RAG Python Mentor")

st.write(
    """
Asistente inteligente para aprender Python mediante
Retrieval-Augmented Generation (RAG).
"""
)

st.divider()


# ==========================================
# PREGUNTA
# ==========================================

question = st.text_area(
    "💬 ",
     placeholder="Escribe tu pregunta",
    height=120
)


# ==========================================
# CONSULTAR
# ==========================================

if st.button(
    "🔎 Consultar",
    type="primary",
    use_container_width=True
):

    if not question.strip():

        st.warning("Por favor, escribe una pregunta.")

    else:

        start = time.perf_counter()

        try:

            with st.spinner(
                "📚 Recuperando información de la base documental..."
            ):

                result = ask_question(question)

            elapsed = time.perf_counter() - start

        except Exception as e:

            st.error(
                "❌ Ocurrió un error al consultar el modelo."
            )

            st.exception(e)

            st.stop()

        # ==================================
        # MÉTRICAS
        # ==================================

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📄 Fragmentos",
            len(result["context"])
        )

        col2.metric(
            "📚 Fuentes",
            len(result["sources"])
        )

        col3.metric(
            "⏱️ Tiempo",
            f"{elapsed:.2f} s"
        )

        st.divider()

        # ==================================
        # RESPUESTA
        # ==================================

        st.subheader("🤖 Respuesta")

        st.markdown(result["answer"])

        # ==================================
        # FUENTES
        # ==================================

        if result["sources"]:

            st.divider()

            st.subheader("📚 Fuentes consultadas")

            for source in result["sources"]:

                st.markdown(
                    f"- **{source['source']}** "
                                    )

        # ==================================
        # CONTEXTO RECUPERADO
        # ==================================

        st.divider()

        st.subheader("🔎 Fragmentos recuperados")

        st.caption(
            "Estos fragmentos fueron recuperados por Chroma antes de enviarse al modelo."
        )

        if result["context"]:

            for i, chunk in enumerate(result["context"], start=1):

                with st.expander(
                    f"📄 Fragmento {i} — {chunk['source']}"
                ):

                    st.write(
                        f"**Página:** {chunk['page']}"
                    )

                    st.write(
                        f"**Distancia:** {chunk['score']:.4f}"
                    )

                    st.markdown(
                        "**Contenido recuperado:**"
                    )

                    st.code(
                        chunk["content"],
                        language="text"
                    )

        else:

            st.info(
                "No se recuperaron fragmentos."
            )