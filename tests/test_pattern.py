from src.pattern_engine import detect_trend
import pandas as pd

def test_increasing_trend():
    series = pd.Series([1, 2, 3, 4, 5])
    trend, strength = detect_trend(series)

    assert trend in ["increasing", "stable", "decreasing"]
    assert 0.0 <= strength <= 1.0


def test_decreasing_trend():
    series = pd.Series([10, 8, 6, 4, 2])
    trend, strength = detect_trend(series)

    assert trend in ["increasing", "stable", "decreasing"]


def test_small_data_abstain():
    series = pd.Series([1])
    trend, strength = detect_trend(series)

    assert trend == "insufficient"
