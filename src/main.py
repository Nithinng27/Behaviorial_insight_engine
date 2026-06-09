import json

from src.data_load import load_data, get_user_data
from src.pattern_engine import detect_trend
from src.anomaly_engine import detect_anomalies
from src.insight_engine import generate_insight
from src.config import METRICS
def run_pipeline(file_path):
    """
    Main execution pipeline
    """

    df = load_data(file_path)

    all_results = []

    # Process each user separately
    for user_id in df["user_id"].unique():

        user_data = get_user_data(df, user_id)

        user_result = {
            "user_id": user_id,
            "insights": [],
            "anomalies": []
        }

        for metric in METRICS:

            if metric not in user_data.columns:
                continue

            series = user_data[metric]

            # 1. Trend detection
            trend, strength = detect_trend(series)

            # 2. Anomaly detection
            anomalies = detect_anomalies(series)

            # 3. Insight generation
            insight = generate_insight(metric, trend, strength, anomalies)

            # Store insight
            user_result["insights"].append({
                "metric": metric,
                "result": insight
            })

            # Store anomalies (only if found)
            if anomalies:
                user_result["anomalies"].append({
                    "metric": metric,
                    "events": anomalies
                })

        all_results.append(user_result)

    return all_results


if __name__ == "__main__":

    file_path = "data/sample.csv"

    results = run_pipeline(file_path)

    # Pretty output
    print(json.dumps(results, indent=2))
