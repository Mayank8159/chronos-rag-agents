import streamlit as st
from model.agent import create_agents


def init_session():
    if "agents" not in st.session_state:
        st.session_state.agents = create_agents()
    if "rag_logs" not in st.session_state:
        st.session_state.rag_logs = []
    if "ws_logs" not in st.session_state:
        st.session_state.ws_logs = []
