import spacy
import streamlit as st

st.title("spaCy Entity Finder")

@st.cache_resource
def load_model():
    return spacy.load("en_core_web_sm")

nlp = load_model()

text = st.text_input("Enter text:")

if text:
    doc = nlp(text)
    if doc.ents:
        for ent in doc.ents:
            st.write(f"**{ent.text}** — {ent.label_}")
    else:
        st.info("No named entities found in this text.")