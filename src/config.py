# =========================
# Behavioral Insight Engine Config
# =========================

# Minimum data required to make a claim
MIN_DATA_POINTS = 3

# Trend detection threshold
TREND_THRESHOLD = 0.1

# Anomaly detection (Z-score)
Z_SCORE_THRESHOLD = 2.5

# Sudden change threshold (percentage)
SPIKE_THRESHOLD = 0.5  # 50% sudden change

# Confidence scoring weights
CONFIDENCE_BASE = 0.5
CONFIDENCE_MAX = 0.95

# Evidence rules
MIN_STD_FOR_ANALYSIS = 0.01

# Metrics we care about
METRICS = [
    "steps",
    "sleep_hours",
    "screen_time_hours",
    "deep_work_hours",
    "exercise_minutes"
]

# Insight labels mapping (for readability)
METRIC_LABELS = {
    "steps": "Physical activity (steps)",
    "sleep_hours": "Sleep duration",
    "screen_time_hours": "Screen usage",
    "deep_work_hours": "Focused work",
    "exercise_minutes": "Exercise activity"
}
