from src.insight_engine import generate_insight

def test_insight_generation():
    result = generate_insight(
        metric="steps",
        trend="increasing",
        strength=0.7,
        anomalies=[]
    )

    assert "insight" in result
    assert "confidence" in result
    assert "evidence" in result
    assert result["abstain"] == False


def test_abstain_logic():
    result = generate_insight(
        metric="steps",
        trend="insufficient",
        strength=0.0,
        anomalies=[]
    )

    assert result["abstain"] == True
