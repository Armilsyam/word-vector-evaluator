import streamlit as st
import numpy as np
import pandas as pd
# import gensim.downloader as api  # Gunakan ini di produksi untuk mengunduh model asli
# from gensim.models import FastText, KeyedVectors

st.set_page_config(page_title="Word Vector Interface", layout="wide")

# --- PROFESSOR'S NOTES: MOCK MODELS ---
# Untuk demonstrasi antarmuka, kita menggunakan mock function.
# Di lingkungan produksi (production), muat model asli menggunakan Gensim:
# glove_model = api.load("glove-wiki-gigaword-100")
# fasttext_model = api.load("fasttext-wiki-news-subwords-300")

def get_mock_similar_words(word, model_type):
    """Fungsi simulasi untuk mengembalikan kata terdekat berdasarkan Cosine Similarity"""
    if word.lower() == "":
        return []
        
    if model_type == "GloVe":
        return [
            {"Kata": f"{word}_sinonim_1", "Similarity": 0.89},
            {"Kata": f"{word}_sinonim_2", "Similarity": 0.75},
            {"Kata": "konteks_global", "Similarity": 0.65}
        ]
    elif model_type == "FastText":
        return [
            {"Kata": f"{word}nya", "Similarity": 0.92}, # FastText menangkap subword/imbuhan
            {"Kata": f"me{word}", "Similarity": 0.88},
            {"Kata": f"{word}_mirip", "Similarity": 0.70}
        ]

# --- UI LAYOUT ---
st.title("🧠 Antarmuka Evaluasi Word Vector")
st.markdown("### Komparasi Langsung: GloVe vs FastText")
st.write("Dibangun khusus untuk analisis semantik dan penanganan Out-of-Vocabulary (OOV).")

st.divider()

# Input Interaktif
col1, col2 = st.columns(2)
with col1:
    target_word = st.text_input("Masukkan Kata Target (Contoh: 'makan', 'teknologi', atau kata daerah):", value="komputasi")
with col2:
    top_n = st.slider("Jumlah Kata Serupa (Top-N):", min_value=1, max_value=10, value=3)

st.divider()

# Hasil Analisis Komparatif
col_glove, col_fasttext = st.columns(2)

with col_glove:
    st.subheader("🌐 Hasil GloVe")
    st.info("Fokus pada statistik kemunculan kata bersama (co-occurrence) di seluruh korpus teks.")
    if target_word:
        results_glove = get_mock_similar_words(target_word, "GloVe")[:top_n]
        df_glove = pd.DataFrame(results_glove)
        st.dataframe(df_glove, use_container_width=True)

with col_fasttext:
    st.subheader("⚡ Hasil FastText")
    st.success("Fokus pada n-grams (potongan huruf). Sangat handal untuk kata yang tidak dikenal (OOV) dan bahasa berimbuhan.")
    if target_word:
        results_fasttext = get_mock_similar_words(target_word, "FastText")[:top_n]
        df_fasttext = pd.DataFrame(results_fasttext)
        st.dataframe(df_fasttext, use_container_width=True)

# Math / Theory Section
st.divider()
with st.expander("🔬 Metrik Evaluasi: Cosine Similarity"):
    st.markdown("""
    Kedekatan antar kata dihitung menggunakan *Cosine Similarity*, yaitu mengukur sudut kosinus antara dua vektor di ruang multidimensi. Semakin mendekati 1, semakin mirip makna kedua kata tersebut.
    """)
    st.latex(r"\text{similarity} = \cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}")
