import streamlit as st
from model.session import init_session
from view import header, agent_panel, controls

st.set_page_config(page_title="Chronos RAG Agents", layout="wide")

init_session()

header.render()

col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    agent_panel.render()

with col_right:
    controls.render()
