# Behavioral Insight Engine (Chronis Task A)

## Overview
This project analyzes synthetic behavioral data to extract meaningful patterns, detect anomalies, and generate explainable insights with confidence scoring.

## Features
- Trend detection using statistical slope analysis
- Anomaly detection using Z-score + spike analysis
- Explainable insight generation with evidence support
- Abstention mechanism for insufficient data
- Multi-user behavioral analysis pipeline

## Architecture
1. Data Loader → Cleans and structures input data
2. Pattern Engine → Detects behavioral trends
3. Anomaly Engine → Identifies unusual deviations
4. Insight Engine → Generates human-readable insights
5. Main Pipeline → Orchestrates full workflow

## How to Run

```bash
pip install -r requirements.txt
python -m src.main

#Run all Tests using
pytest tests/
