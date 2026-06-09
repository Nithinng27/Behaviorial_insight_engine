import numpy as np
from src.config import Z_SCORE_THRESHOLD, SPIKE_THRESHOLD, MIN_DATA_POINTS

def detect_anomalies(series):
    """
    Detect anomalies using:
    1. Z-score (statistical outliers)
    2. Sudden percentage change (behavior spikes)
    """

    values = series.values

    if len(values) < MIN_DATA_POINTS:
        return []

    anomalies = []

    mean = np.mean(values)
    std = np.std(values) + 1e-6

    # -----------------------------
    # 1. Z-score based anomalies
    # -----------------------------
    for i, v in enumerate(values):
        z = (v - mean) / std

        if abs(z) > Z_SCORE_THRESHOLD:
            anomalies.append({
                "index": i,
                "value": float(v),
                "type": "z_score",
                "score": float(z)
            })

    # -----------------------------
    # 2. Sudden spike detection
    # -----------------------------
    for i in range(1, len(values)):
        prev = values[i - 1]

       # avoid division issues
        if prev == 0:
            continue

        change = abs(values[i] - prev) / prev

        if change > SPIKE_THRESHOLD:
            anomalies.append({
                "index": i,
                "value": float(values[i]),
                "type": "spike",
                "change_ratio": float(change)
            })

    return anomalies
