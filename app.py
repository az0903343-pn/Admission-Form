from pathlib import Path

import streamlit as st

# Your details
# Paste the Access Key from the Web3Forms email between the quotes
ACCESS_KEY = "fa3f24be-1e08-4a5e-92b2-21cf6521dfbb"
WHATSAPP = "923057187651"  # country code first, without + or leading 0

st.set_page_config(page_title="Noor Ul Quran - Admission Form", page_icon="📖", layout="centered")

# index.html must be in the same folder as app.py
html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
html = html.replace("__ACCESS_KEY__", ACCESS_KEY).replace("__WHATSAPP__", WHATSAPP)

st.iframe(html, height="content")
