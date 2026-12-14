"""Attention X-Ray on Streamlit.

The app itself is a single HTML page (index.html). The three transformer models
run inside the visitor's own browser with Transformers.js, so this Streamlit
server only hands out the page and needs no GPU.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Attention X-Ray",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's own header, menu and padding so the page fills the window.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer, #MainMenu,
      div[data-testid="stToolbar"], div[data-testid="stDecoration"] {display: none !important;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      div[data-testid="stMainBlockContainer"] {padding: 0 !important;}
      .stApp {background: #120d0b;}
      iframe {position: fixed; inset: 0; width: 100vw !important; height: 100vh !important; border: 0; z-index: 10;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=True)
