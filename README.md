# ⏳ chronos-rag-agents

<div align="center">

[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.36-FF4B4B.svg)](https://streamlit.io/)
[![MVC Architecture](https://img.shields.io/badge/architecture-MVC-00ADD8.svg)]()
[![RAG Pipeline](https://img.shields.io/badge/pipeline-RAG-FF6F00.svg)]()
[![Qdrant Vector DB](https://img.shields.io/badge/vector%20db-Qdrant-4049D0.svg)]()
[![Unity Compatible](https://img.shields.io/badge/Unity-Netcode%20Ready-000000.svg)]()

**Multi-Agent NPC Simulation · RAG Query Pipeline · Unity-Integrated WebSocket Events · LLM Threshold Alerts**

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [What This Demonstrates](#what-this-demonstrates)
- [Architecture](#architecture)
- [Unity Integration](#unity-integration)
- [RAG Pipeline](#rag-pipeline)
- [Data Flow](#data-flow)
- [Quick Start](#quick-start)
- [Deployment](#deployment)
- [Project Structure](#project-structure)
- [Skills Highlighted](#skills-highlighted)

---

## Overview

A real-time **Streamlit** architecture sandbox that simulates a **multi-agent RAG (Retrieval-Augmented Generation) system** with **Unity-compatible WebSocket dispatch**, **Qdrant vector DB logging**, and **LLM-threshold alerting** for game NPC agents.

Two fantasy NPC agents — **Eldrin (Blacksmith)** and **Lyra (Alchemist)** — each track three live metrics (_Hunger_, _Fatigue_, _Stress_) on a 0–100 scale. A user dispatches player actions (`Greet Agent`, `Steal Item`, `Brandish Weapon`) that apply differentiated positive/negative effects. When any metric exceeds 80, an **LLM process alert** fires — simulating a production game backend that escalates anomalous NPC states to an LLM for dynamic intervention.

Each dispatch generates **two structured, production-mock payloads**:

| Payload | Destination | Purpose |
|---------|-------------|---------|
| **Vector DB Memory Log** | Mock Qdrant | Semantic search query matching action context against NPC memory vectors |
| **WebSocket Event** | Unity Game Client | Real-time `GameStateSync` message over Netcode-compatible channel |

A **Time Step Acceleration** slider (1×–10×) amplifies metric changes, simulating variable server tick rates for rapid testing.

---

## What This Demonstrates

| Layer | What It Proves |
|-------|---------------|
| **AI / ML Engineering** | RAG pipeline design, vector DB query construction, LLM orchestration triggers |
| **Backend Architecture** | Clean MVC separation, event-driven dispatch, session state management |
| **Game Integration** | Unity Netcode-ready WebSocket messages, `JsonUtility`-compatible serialization |
| **Cloud / DevOps** | AWS Lambda outbox pattern, API Gateway routing, Render deployment |
| **UI / UX** | Real-time dashboard, metric visualization, interactive controls with Streamlit |
---

## Architecture

### MVC Layer Breakdown

The project follows strict MVC separation with three layers:

| Layer | Directory | Responsibility |
|-------|-----------|----------------|
| **Model** | `model/` | Business logic, data structures, state initialization |
| **View** | `view/` | All UI rendering via Streamlit components |
| **Controller** | `controller/` | Orchestration of data flow between model and view |



```
┌─────────────────────────────────────────────────────┐
│                     app.py                          │
│            Entry Point · Layout Assembly            │
├─────────────────────────────────────────────────────┤
│   ┌──────────┐    ┌──────────┐    ┌──────────┐     │
│   │  VIEW/   │───▶│CONTROLLER│───▶│  MODEL/  │     │
│   │ Streamlit│    │dispatch  │    │agent.py  │     │
│   │ UI       │    │.py       │    │constants │     │
│   └──────────┘    └──────────┘    │.py       │     │
│         ▲                        │session.py│     │
│         │                        └──────────┘     │
│         └──────────────────────────────────────────┘
│            Streamlit re-render on state change        │
└─────────────────────────────────────────────────────┘
```

### System Diagram

```mermaid
flowchart TD
    A[User selects Agent & Action] --> B[Adjust Time Step Acceleration]
    B --> C["Click 'Dispatch WebSocket Event Payload'"]
    C --> D[controller/dispatch.py]
    D --> E[model/agent.py: apply_effects]
    E --> F{Any metric > 80?}
    F -->|Yes| G[view/agent_panel.py: Show breach alert<br>Simulated LLM process trigger]
    F -->|No| H[Continue]
    D --> I[Build RAG query payload → Qdrant Vector DB]
    D --> J[Build Unity WebSocket payload → Game Client]
    I --> K[Append to Session Log]
    J --> L[Append to Session Log]
    G --> M[Re-render Streamlit UI]
    H --> M
    K --> M
    L --> M
```

### Sequence Flow

```mermaid
sequenceDiagram
    participant User
    participant View as Streamlit UI (view/)
    participant Controller as controller/dispatch.py
    participant Model as model/agent.py
    participant Log as Session Logs

    User->>View: Select Agent, Action, Acceleration
    User->>View: Click Dispatch
    View->>Controller: dispatch(action, agent_name)
    Controller->>Model: apply_effects(metrics, effects, accel)
    Model-->>Controller: Updated metrics + breach check
    Controller->>Controller: build_rag_payload() → Qdrant semantic query
    Controller->>Controller: build_ws_payload() → Unity GameStateSync message
    Controller->>Log: Append RAG & WS payloads
    Log-->>View: Re-render with new logs & metrics
    View-->>User: Updated progress bars, terminals, Unity-ready payloads
```

---

## Unity Integration

The WebSocket event payload follows **Unity Netcode for GameObjects** conventions and is fully compatible with `UnityEngine.JsonUtility`:

### C# Deserialization Classes

```csharp
[System.Serializable]
public class GameStateMessage {
    public string messageType;
    public string timestamp;
    public string channel;
    public string senderId;
    public GameStateData data;
}

[System.Serializable]
public class GameStateData {
    public string action;
    public string agentName;
    public AgentMetrics metrics;
    public bool breachDetected;
    public string clientEngine;
    public string schemaVersion;
}

[System.Serializable]
public class AgentMetrics {
    public int hunger;
    public int fatigue;
    public int stress;
}
```

### Sample Generated Payload

```json
{
  "messageType": "GameStateSync",
  "timestamp": "2026-07-10T12:00:00Z",
  "channel": "agent.eldrin_blacksmith",
  "senderId": "chronos-server",
  "data": {
    "action": "Greet Agent",
    "agentName": "Eldrin (Blacksmith)",
    "metrics": { "hunger": 20, "fatigue": 25, "stress": 10 },
    "breachDetected": false,
    "clientEngine": "Unity",
    "schemaVersion": "1.0"
  }
}
```

> 🎮 Paste this JSON into a Unity project with the `[System.Serializable]` classes above and call `JsonUtility.FromJson<GameStateMessage>(json)` — it deserializes immediately.

---

## RAG Pipeline

Each action dispatch constructs a **semantic search query** modeled after **Qdrant vector DB** conventions:

| Action | Query Type | Filter | Top-K | Threshold |
|--------|-----------|--------|-------|-----------|
| **Greet Agent** | `semantic_search(agent_trust_history)` | `interaction_type: greeting` | 5 | 0.72 |
| **Steal Item** | `semantic_search(theft_pattern_analysis)` | `risk_score > 0.8` | 12 | 0.65 |
| **Brandish Weapon** | `semantic_search(hostile_gesture_detection)` | `combat_log: true` | 8 | 0.70 |

Each query includes agent-specific filtering (`agent_id`) and would retrieve relevant NPC memory vectors from Qdrant to provide context for: dialogue generation, behavioral decisions, or LLM-based intervention.

---

## Quick Start

```bash
# 1. Clone & enter
git clone https://github.com/your-username/chronos-rag-agents.git
cd chronos-rag-agents

# 2. Install dependencies (Streamlit only)
pip install -r requirements.txt

# 3. Launch
streamlit run app.py
```

Opens at **`http://localhost:8501`**.

---

## Deployment

### Render (One-Click)

| Setting | Value |
|---------|-------|
| **Runtime** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `streamlit run app.py --server.port $PORT --server.headless true` |

1. Push repo to GitHub.
2. On [Render Dashboard](https://dashboard.render.com), create a **New Web Service**.
3. Connect your repo and apply the settings above.
4. Deploy.

### Docker (Alternative)

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port", "8501", "--server.headless", "true"]
```

---

## Project Structure

```
chronos-rag-agents/
├── app.py                  # Entry point — Streamlit page config & layout assembly
├── requirements.txt        # Dependency: streamlit==1.36.0
├── README.md
│
├── model/                  # ⚙️ DATA & BUSINESS LOGIC
│   ├── constants.py        # Action effects, Qdrant query templates, Unity schema
│   ├── agent.py            # Agent factory, metric mutation, breach detection
│   └── session.py          # Streamlit session state initializer
│
├── controller/             # 🧠 ORCHESTRATION
│   └── dispatch.py         # Event dispatch, RAG payload builder, Unity WS builder
│
└── view/                   # 🎨 PRESENTATION
    ├── header.py           # Dashboard header with infrastructure metrics
    ├── agent_panel.py      # Agent state expanders with progress bars & alerts
    └── controls.py         # Time slider, selectors, dispatch button, payload logs
```

---

## Skills Highlighted

| Skill | Evidence |
|-------|----------|
| **Python** | Clean MVC OOP design, type-consistent logic, Streamlit integration |
| **AI / ML Engineering** | RAG pipeline design, vector DB query construction, LLM threshold orchestration |
| **Game Backend** | Unity-compatible WebSocket messaging, NPC state simulation, event-driven architecture |
| **Cloud Architecture** | AWS Lambda outbox pattern, API Gateway routing, mock infrastructure metrics |
| **UI Development** | Interactive Streamlit dashboard, real-time visualization, responsive layout |
| **Software Design** | Strict MVC separation, clean abstractions, testable pure functions |

---

<div align="center">
  <sub>Built with Python, Streamlit, RAG & Unity Netcode patterns</sub>
</div>
