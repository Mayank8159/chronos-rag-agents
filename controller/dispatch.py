import datetime
import streamlit as st
from copy import deepcopy
from model.constants import ACTION_EFFECTS, QUERIES, UNITY_SCHEMA_VERSION
from model.agent import apply_effects, is_breached


def _build_rag_payload(action, agent_name):
    q = deepcopy(QUERIES[action])
    q["filter"]["agent_id"] = agent_name
    return {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "operation": "search",
        "collection": q.get("collection"),
        "query": q.get("query"),
        "filter": q.get("filter"),
        "top_k": q.get("top_k"),
        "threshold": q.get("threshold"),
        "metadata": {"source": "chronos-rag-agents", "version": "1.0.0"},
    }


def _build_ws_payload(action, agent_name, metrics):
    channel_id = agent_name.lower().replace(" ", "_").replace("(", "").replace(")", "")
    return {
        "messageType": "GameStateSync",
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "channel": f"agent.{channel_id}",
        "senderId": "chronos-server",
        "data": {
            "action": action,
            "agentName": agent_name,
            "metrics": dict(metrics),
            "breachDetected": is_breached(metrics),
            "clientEngine": "Unity",
            "schemaVersion": UNITY_SCHEMA_VERSION,
        },
    }


def dispatch(action, agent_name):
    agent = st.session_state.agents[agent_name]
    effects = ACTION_EFFECTS[action]
    accel = st.session_state.get("time_accel", 1)
    apply_effects(agent, effects, accel)

    rag = _build_rag_payload(action, agent_name)
    ws = _build_ws_payload(action, agent_name, {k: agent[k] for k in agent})
    st.session_state.rag_logs.append(rag)
    st.session_state.ws_logs.append(ws)
