import streamlit as st
from sumy.nlp.stemmers import Stemmer
from sumy.nlp.tokenizers import Tokenizer
from sumy.parsers.plaintext import PlaintextParser
from sumy.summarizers.lex_rank import LexRankSummarizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.summarizers.luhn import LuhnSummarizer
from sumy.summarizers.text_rank import TextRankSummarizer


SAMPLE_TEXT = (
    "Taha Hussein (Arabic: طه حسين; November 14, 1889 – October 28, 1973) "
    "was an Egyptian writer and intellectual. He was born in Izbet el Kilo, "
    "a village in the Minya Governorate in central Upper Egypt. He was the "
    "seventh of thirteen children of lower middle-class parents. When the "
    "secular Cairo University was founded in 1908, he was keen to be admitted, "
    "and despite being poor and blind, he won a place. In 1914, he received "
    "a PhD before continuing his studies in France."
)

SUMMARIZERS = {
    "LSA": LsaSummarizer,
    "Luhn": LuhnSummarizer,
    "LexRank": LexRankSummarizer,
    "TextRank": TextRankSummarizer,
}

st.title("Text Summarizer (sumy)")

with st.sidebar:
    algorithm = st.selectbox("Algorithm", list(SUMMARIZERS.keys()))
    language = st.text_input("Language", value="english")
    sentences_count = st.slider("Sentences in summary", min_value=1, max_value=8, value=2)
    use_sample = st.button("Load Taha Hussein sample")

if "text_input" not in st.session_state:
    st.session_state.text_input = ""

if use_sample:
    st.session_state.text_input = SAMPLE_TEXT

text = st.text_area("Enter text to summarize:", key="text_input", height=180)

if st.button("Summarize"):
    cleaned = text.strip()
    if not cleaned:
        st.warning("Please enter some text first.")
    else:
        try:
            parser = PlaintextParser.from_string(cleaned, Tokenizer(language))
            stemmer = Stemmer(language)
            summarizer = SUMMARIZERS[algorithm](stemmer)
            if algorithm != "LSA":
                summarizer.stop_words = get_stop_words(language)

            summary_sentences = summarizer(parser.document, sentences_count)

            st.subheader(f"Summary ({algorithm})")
            for i, sentence in enumerate(summary_sentences, start=1):
                st.write(f"{i}. {sentence}")
        except Exception as exc:
            st.error(f"Could not summarize text: {exc}")