from src.config import METRIC_LABELS, CONFIDENCE_BASE, CONFIDENCE_MAX

def generate_insight(metric, trend, strength, anomalies):
    """
    Convert analytics into human-readable insights with evidence + confidence
    """

    # ---------------------------
    # 1. Abstention logic
    # ---------------------------
    if trend == "insufficient":
        return {
            "insight": f"Not enough evidence to analyze {metric}.",
            "confidence": 0.0,
            "evidence": "Insufficient data points",
            "abstain": True
        }

    # ---------------------------
    # 2. Base insight mapping
    # ---------------------------
    label = METRIC_LABELS.get(metric, metric)

    direction_map = {
        "increasing": "is increasing over time",
        "decreasing": "is decreasing over time",
        "stable": "remains stable"
    }

    insight_text = f"{label} {direction_map[trend]}."

    # ---------------------------
    # 3. Evidence construction
    # ---------------------------
    evidence = f"Trend detected: {trend} with strength {round(strength, 3)}"

    if anomalies:
        evidence += f". {len(anomalies)} anomaly point(s) detected."

    # ---------------------------
    # 4. Confidence scoring
    # ---------------------------
    confidence = CONFIDENCE_BASE + strength * 0.5

    # boost confidence if no anomalies
    if len(anomalies) == 0:
        confidence += 0.1
    else:
        confidence -= 0.1

    confidence = max(0.0, min(CONFIDENCE_MAX, confidence))

    # ---------------------------
    # 5. Final output
    # ---------------------------
    return {
        "insight": insight_text,
        "confidence": round(confidence, 2),
        "evidence": evidence,
        "abstain": False
    }
