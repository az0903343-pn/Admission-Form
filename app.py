from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Noor Ul Quran - Admission Form", page_icon="📖", layout="centered")

# Admission form (index.html must be in the same folder as app.py)
st.iframe(Path(__file__).parent / "index.html", height="content")
