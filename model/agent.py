from model.constants import INITIAL_METRICS, THRESHOLD_BREACH, AGENT_NAMES


def create_agents():
    return {name: dict(INITIAL_METRICS) for name in AGENT_NAMES}


def apply_effects(metrics, effects, time_accel=1):
    for k, v in effects.items():
        metrics[k] = max(0, min(100, metrics[k] + v))
    if time_accel > 1:
        boost = int(time_accel * 2)
        for k in metrics:
            metrics[k] = max(0, min(100, metrics[k] + boost))
    return metrics


def is_breached(metrics):
    return any(v > THRESHOLD_BREACH for v in metrics.values())
