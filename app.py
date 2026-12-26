import joblib
import pandas as pd
import streamlit as st

from fitur import ekstrak_fitur

st.set_page_config(page_title="Detektor URL Phishing")


@st.cache_resource
def muat_model():
    return joblib.load("model.pkl")


model = muat_model()

st.title("Detektor URL Phishing")
st.caption("Random Forest dengan 12 fitur leksikal. Hanya alat bantu, bukan keputusan akhir.")

url = st.text_input("Tempel URL")

if st.button("Cek") and url.strip():
    x = pd.DataFrame([ekstrak_fitur(url)])
    proba = dict(zip(model.classes_, model.predict_proba(x)[0]))
    if proba[1] >= proba[0]:
        st.success("Sah")
    else:
        st.error("Phishing")
    st.write(f"Phishing: {proba[0]:.1%} | Sah: {proba[1]:.1%}")