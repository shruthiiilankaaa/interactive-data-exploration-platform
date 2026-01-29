import pandas as pd
import numpy as np

def detect_id_columns(df):
    id_cols = []
    for col in df.columns:
        if df[col].nunique() == len(df):
            id_cols.append(col)
    return id_cols


def missing_value_report(df, threshold=0.2):
    report = {}
    for col in df.columns:
        missing_pct = df[col].isnull().mean()
        if missing_pct > threshold:
            report[col] = round(missing_pct * 100, 2)
    return report


def high_correlation_pairs(df, threshold=0.85):
    numeric_df = df.select_dtypes(include=np.number)
    corr = numeric_df.corr().abs()

    pairs = []
    for i in range(len(corr.columns)):
        for j in range(i):
            if corr.iloc[i, j] > threshold:
                pairs.append(
                    (corr.columns[i], corr.columns[j], round(corr.iloc[i, j], 2))
                )
    return pairs


def detect_target_leakage(df, target):
    leakage_features = []
    numeric_df = df.select_dtypes(include=np.number)

    if target not in numeric_df.columns:
        return leakage_features

    correlations = numeric_df.corr()[target].abs().sort_values(ascending=False)

    for feature, corr_value in correlations.items():
        if feature != target and corr_value > 0.95:
            leakage_features.append((feature, round(corr_value, 2)))

    return leakage_features


def ml_readiness_check(df):
    checklist = {
        "Missing Values": df.isnull().sum().sum() == 0,
        "Duplicate Rows": df.duplicated().sum() == 0,
        "Numeric Features Present": len(df.select_dtypes(include=np.number).columns) > 0
    }
    return checklist
