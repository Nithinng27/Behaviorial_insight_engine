import pandas as pd
from src.config import METRICS

def load_data(file_path):
    """
    Load and clean behavioral dataset
    """

    df = pd.read_csv(file_path)

    # Convert date column
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values(by=["user_id", "date"])

    # Handle missing values (simple + safe approach)
    for col in METRICS:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())

    return df


def get_user_data(df, user_id):
    """
    Filter data for a single user
    """
    return df[df["user_id"] == user_id].reset_index(drop=True)
