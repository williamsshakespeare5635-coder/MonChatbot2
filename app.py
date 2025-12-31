import streamlit as st
from utils import load_text_chunks, get_most_relevant_chunk

chunks = load_text_chunks("pg28233.txt")

def chatbot(query):
    return get_most_relevant_chunk(query, chunks)

st.title("Mon Chatbot 📚")
st.write("Posez une question sur le texte du fichier pg28233.txt")

user_input = st.text_input("Votre question:")
if user_input:
    answer = chatbot(user_input)
    st.write("Réponse:", answer)
