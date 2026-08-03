import streamlit as st

st.title("🐍 Prueba RAG Python Mentor")

st.write("Si puedes ver este mensaje, Streamlit funciona correctamente.")

nombre = st.text_input("Escribe algo:")

if nombre:
    st.success(f"Hola, {nombre}")