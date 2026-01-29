import pandas as pd
import numpy as np

def get_numeric_columns(df):
    return df.select_dtypes(include=np.number).columns.tolist()

def get_categorical_columns(df):
    return df.select_dtypes(exclude=np.number).columns.tolist()

def compute_skewness(df):
    numeric_cols = get_numeric_columns(df)
    skewness = df[numeric_cols].skew().round(2)
    return skewness

def detect_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[column] < lower) | (df[column] > upper)]
    return len(outliers)

def generate_insights(df):
    insights = []

    numeric_cols = get_numeric_columns(df)

    # Skewness insights
    skewness = compute_skewness(df)
    for col, value in skewness.items():
        if abs(value) > 1:
            insights.append(
                f"⚠ `{col}` is highly skewed (skew = {value}). Consider log or power transformation."
            )

    # ID-like column detection
    for col in df.columns:
        if df[col].nunique() == len(df):
            insights.append(
                f"🆔 `{col}` has unique values for all rows — likely an ID column."
            )

    # Outlier insights
    for col in numeric_cols:
        outlier_count = detect_outliers_iqr(df, col)
        if outlier_count > 0:
            insights.append(
                f"📊 `{col}` contains {outlier_count} potential outliers (IQR method)."
            )

    if not insights:
        insights.append("✅ No major statistical issues detected.")

    return insights
