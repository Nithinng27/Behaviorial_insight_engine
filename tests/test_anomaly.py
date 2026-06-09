from src.anomaly_engine import detect_anomalies
import pandas as pd

def test_no_anomaly_constant_data():
    series = pd.Series([10, 10, 10, 10])
    anomalies = detect_anomalies(series)

    assert isinstance(anomalies, list)


def test_anomaly_detection():
    series = pd.Series([10, 10, 10, 100])  # spike
    anomalies = detect_anomalies(series)

    assert len(anomalies) >= 1
    assert "type" in anomalies[0]
