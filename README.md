# chronos-rag-agents

A Streamlit-based architecture sandbox that simulates a multi-agent RAG (Retrieval-Augmented Generation) system with WebSocket event dispatch, Qdrant vector DB logging, and real-time metric tracking for game-like NPC agents.

---

## How It Works

Two NPC agents — **Eldrin (Blacksmith)** and **Lyra (Alchemist)** — each track three live metrics: _Hunger_, _Fatigue_, and _Stress_ (0–100). A user dispatches player actions (`Greet Agent`, `Steal Item`, `Brandish Weapon`) which apply positive/negative effects to these metrics. If any metric exceeds 80, an LLM process alert fires.

Each dispatch generates two structured JSON payloads:

1. **Vector DB Memory Log** — a mock Qdrant semantic search query matching the action context.
2. **API Gateway / AWS Lambda Outbox** — a WebSocket payload that would be sent to a game client (Unity/Three.js).

A _Time Step Acceleration_ slider amplifies metric changes, simulating variable simulation speed.

---

## MVC Architecture

```
chronos-rag-agents/
├── app.py                  # Entry point — assembles layout from view modules
├── requirements.txt        # streamlit
├── model/
│   ├── __init__.py
│   ├── constants.py        # Action effects tables, Qdrant query templates, thresholds
│   ├── agent.py            # Agent factory, metric mutation, breach detection
│   └── session.py          # st.session_state initializer
├── controller/
│   ├── __init__.py
│   └── dispatch.py         # Orchestrates metric updates, builds RAG & WS payloads
└── view/
    ├── __init__.py
    ├── header.py            # Title + 4 metric cards (WebSocket, Routes, RAG Index, Lambda)
    ├── agent_panel.py       # Left column — agent expanders with progress bars + breach alerts
    └── controls.py          # Right column — slider, selectboxes, dispatch button, terminals
```

---

## Workflow

```mermaid
flowchart TD
    A[User selects Agent & Action] --> B[Adjust Time Step Acceleration]
    B --> C["Click 'Dispatch WebSocket Event Payload'"]
    C --> D[controller/dispatch.py]
    D --> E[model/agent.py: apply_effects]
    E --> F{Any metric > 80?}
    F -->|Yes| G[view/agent_panel.py: Show breach alert]
    F -->|No| H[Continue]
    D --> I[Build RAG query payload]
    D --> J[Build WebSocket payload]
    I --> K[Append to Vector DB Memory Log]
    J --> L[Append to API Gateway / Lambda Outbox]
    G --> M[Re-render Streamlit UI]
    H --> M
    K --> M
    L --> M
```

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
    Model-->>Controller: Updated metrics
    Controller->>Controller: build_rag_payload()
    Controller->>Controller: build_ws_payload()
    Controller->>Log: Append RAG log entry
    Controller->>Log: Append WS log entry
    Log-->>View: Re-render with new logs & metrics
    View-->>User: Updated progress bars, terminals, breach alert
```

---

## Running Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Opens at `http://localhost:8501`.

---

## Deploy to Render

1. Push repo to GitHub.
2. On [Render Dashboard](https://dashboard.render.com), create a **New Web Service**.
3. Connect your repo.
4. Set:
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.headless true`
5. Deploy.

---

## Actions Reference

| Action            | Hunger | Fatigue | Stress |
| ----------------- | ------ | ------- | ------ |
| **Greet Agent**   | 0      | +5      | -10    |
| **Steal Item**    | +5     | 0       | +35    |
| **Brandish Weapon**| +5    | +10     | +20    |

When Time Step Acceleration > 1, each metric receives an additional `accel × 2` boost per dispatch.
