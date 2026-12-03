from pathlib import Path

import streamlit as st

# Your details
EMAIL = "az0903343@gmail.com"
WHATSAPP = "923057187651"  # country code first, without + or leading 0

st.set_page_config(page_title="Noor Ul Quran - Admission Form", page_icon="📖", layout="centered")

# index.html must be in the same folder as app.py
html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
html = html.replace("__EMAIL__", EMAIL).replace("__WHATSAPP__", WHATSAPP)

st.iframe(html, height="content")
