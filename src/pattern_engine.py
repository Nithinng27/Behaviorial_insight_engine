import numpy as np
from src.config import TREND_THRESHOLD, MIN_DATA_POINTS

def detect_trend(series):
    """
    Detect behavioral trend using linear slope.
    Returns: (trend_label, strength)
    """

    if len(series) < MIN_DATA_POINTS:
        return "insufficient", 0.0

    y = series.values
    x = np.arange(len(y))

    # Linear trend (simple but effective)
    slope = np.polyfit(x, y, 1)[0]

    # Normalize strength
    mean_val = np.mean(y) + 1e-6
    strength = abs(slope) / mean_val

    # Decision logic
    if slope > TREND_THRESHOLD:
        return "increasing", min(0.95, strength + 0.5)

    elif slope < -TREND_THRESHOLD:
        return "decreasing", min(0.95, strength + 0.5)

    else:
        return "stable", min(0.7, strength)
