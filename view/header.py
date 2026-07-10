import streamlit as st


def render():
    st.markdown(
        "<h1 style='margin-bottom:0'>⏳ chronos-rag-agents: Architecture Sandbox</h1>",
        unsafe_allow_html=True,
    )
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("WebSocket Status", "🟢 Connected", "1.2.3.4:8765")
    m2.metric("Active Gateway Routes", "14", "+2 since last hour")
    m3.metric("RAG Index Size", "2.4k vectors", "stable")
    m4.metric("Avg Lambda Duration", "312ms", "-18ms")
