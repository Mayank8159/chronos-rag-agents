import streamlit as st
from model.agent import is_breached


def render():
    st.subheader("Agent States")
    METRIC_META = [
        ("Hunger", "hunger", "🟠"),
        ("Fatigue", "fatigue", "🔵"),
        ("Stress", "stress", "🔴"),
    ]
    for name, metrics in st.session_state.agents.items():
        with st.expander(f"**{name}**", expanded=True):
            if is_breached(metrics):
                st.error("⚠️ Utility Threshold Breached: Triggering Async LLM Process")
            for label, key, icon in METRIC_META:
                val = metrics[key]
                st.markdown(f"{icon} **{label}** — {val}/100")
                st.progress(val / 100)
