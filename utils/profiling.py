import pandas as pd

def dataset_overview(df: pd.DataFrame):
    """
    High-level dataset metrics useful for data quality assessment
    """
    overview = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Total Missing Values": int(df.isnull().sum().sum()),
        "Missing Cells (%)": round(
            df.isnull().sum().sum() / (df.shape[0] * df.shape[1]) * 100, 2
        ),
        "Duplicate Rows": int(df.duplicated().sum()),
        "Memory Usage (MB)": round(df.memory_usage(deep=True).sum() / 1e6, 2),
    }
    return overview


def column_summary(df: pd.DataFrame):
    """
    Column-level summary for EDA
    """
    summary = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing (%)": (df.isnull().mean() * 100).round(2).values,
        "Unique Values": df.nunique().values
    })

    return summary
