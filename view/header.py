import streamlit as st


def render():
    st.markdown(
        "<h1 style='margin-bottom:0'>⏳ chronos-rag-agents</h1>"
        "<p style='margin-top:0;color:#888'>Multi-Agent NPC Simulation · RAG Pipeline · Unity Netcode WebSocket</p>",
        unsafe_allow_html=True,
    )
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("WebSocket Status", "🟢 Connected", "Unity Netcode Ready")
    m2.metric("Active Gateway Routes", "14", "+2 since last hour")
    m3.metric("RAG Index Size", "2.4k vectors", "Qdrant schema")
    m4.metric("Avg Lambda Duration", "312ms", "-18ms")
