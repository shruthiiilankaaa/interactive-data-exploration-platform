import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder

def fill_missing_values(df, strategy="mean"):
    df = df.copy()

    for col in df.columns:
        if df[col].isnull().any():
            if df[col].dtype in [np.float64, np.int64]:
                if strategy == "mean":
                    df[col].fillna(df[col].mean(), inplace=True)
                elif strategy == "median":
                    df[col].fillna(df[col].median(), inplace=True)
            else:
                df[col].fillna(df[col].mode()[0], inplace=True)

    return df


def handle_outliers_iqr(df):
    df = df.copy()

    for col in df.select_dtypes(include=np.number).columns:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df[col] = np.clip(df[col], lower, upper)

    return df


def encode_categorical(df):
    df = df.copy()
    le = LabelEncoder()

    for col in df.select_dtypes(exclude=np.number).columns:
        df[col] = le.fit_transform(df[col].astype(str))

    return df


def scale_features(df, method="standard"):
    df = df.copy()
    scaler = StandardScaler() if method == "standard" else MinMaxScaler()

    num_cols = df.select_dtypes(include=np.number).columns
    df[num_cols] = scaler.fit_transform(df[num_cols])

    return df
