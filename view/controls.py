import json
import streamlit as st
from model.constants import ACTION_EFFECTS
from controller.dispatch import dispatch


def render():
    st.subheader("Event Controls")

    accel = st.slider(
        "Time Step Acceleration", 1, 10, 1,
        help="Multiplies metric increments on dispatch.",
    )
    st.session_state.time_accel = accel

    sel_agent = st.selectbox("Select Agent", list(st.session_state.agents.keys()))
    sel_action = st.selectbox("Player Action", list(ACTION_EFFECTS.keys()))

    if st.button("🚀 Dispatch WebSocket Event Payload", type="primary", use_container_width=True):
        dispatch(sel_action, sel_agent)
        st.success(f"Dispatched '{sel_action}' → {sel_agent}")

    st.markdown("---")
    st.markdown("#### 📡 RAG Query Log (Qdrant Vector DB)")
    st.caption("Semantic search payloads for NPC memory retrieval")
    rag_container = st.container(height=200, border=True)
    with rag_container:
        if st.session_state.rag_logs:
            for entry in reversed(st.session_state.rag_logs[-20:]):
                st.code(json.dumps(entry, indent=2), language="json")
        else:
            st.caption("No queries yet.")

    st.markdown("#### 🎮 Game State Outbox (Unity Netcode)")
    st.caption("Unity JsonUtility-compatible GameStateSync messages")
    ws_container = st.container(height=200, border=True)
    with ws_container:
        if st.session_state.ws_logs:
            for entry in reversed(st.session_state.ws_logs[-20:]):
                st.code(json.dumps(entry, indent=2), language="json")
        else:
            st.caption("No events yet.")
