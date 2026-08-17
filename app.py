import streamlit as st
import importlib
import traceback

st.set_page_config(
    page_title="SCIS",
    layout="wide"
)

PAGES = {
    "Executive Dashboard": "dashboard.executive",
    "Claims Explorer": "dashboard.claims",
    "Fraud Detection": "dashboard.fraud",
    "Hospital Analytics": "dashboard.hospitals",
    "Leakage Analytics": "dashboard.leakage",
    "AI Investigation": "dashboard.ai_report",
}

page = st.sidebar.selectbox(
    "Navigation",
    list(PAGES.keys())
)

try:
    module = importlib.import_module(PAGES[page])
    module.show_page()

except Exception:
    st.error("❌ Error while loading page")
    st.code(traceback.format_exc())