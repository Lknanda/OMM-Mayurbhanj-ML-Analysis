"""Descriptive statistics starter.

Complete the input path and column mapping after data preparation.
"""
from pathlib import Path
import pandas as pd
from omm_analysis.statistics import gini_coefficient

PROCESSED = Path("data/processed/beneficiary_analysis.csv")
if not PROCESSED.exists():
    raise FileNotFoundError("Run and complete 01_data_preparation.py first.")
df = pd.read_csv(PROCESSED)
print(df.describe(include="all").T)
print("TODO: map the verified cultivated-area column and calculate Gini.")
