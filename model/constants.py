ACTION_EFFECTS = {
    "Greet Agent": {"hunger": 0, "fatigue": 5, "stress": -10},
    "Steal Item": {"hunger": 5, "fatigue": 0, "stress": 35},
    "Brandish Weapon": {"hunger": 5, "fatigue": 10, "stress": 20},
}

QUERIES = {
    "Greet Agent": {
        "collection": "memory_vectors",
        "query": "semantic_search(agent_trust_history)",
        "filter": {"agent_id": "{agent_id}", "interaction_type": "greeting"},
        "top_k": 5,
        "threshold": 0.72,
    },
    "Steal Item": {
        "collection": "memory_vectors",
        "query": "semantic_search(theft_pattern_analysis)",
        "filter": {"agent_id": "{agent_id}", "risk_score": {"$gt": 0.8}},
        "top_k": 12,
        "threshold": 0.65,
    },
    "Brandish Weapon": {
        "collection": "memory_vectors",
        "query": "semantic_search(hostile_gesture_detection)",
        "filter": {"agent_id": "{agent_id}", "combat_log": True},
        "top_k": 8,
        "threshold": 0.70,
    },
}

INITIAL_METRICS = {"hunger": 20, "fatigue": 20, "stress": 20}

AGENT_NAMES = ["Eldrin (Blacksmith)", "Lyra (Alchemist)"]

THRESHOLD_BREACH = 80

# Unity Netcode-compatible schema version for WebSocket message serialization
# Corresponds to [System.Serializable] classes: GameStateMessage → GameStateData → AgentMetrics
UNITY_SCHEMA_VERSION = "1.0"
