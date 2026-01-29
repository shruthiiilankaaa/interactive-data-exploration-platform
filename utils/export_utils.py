import pandas as pd

def generate_insight_report(df, insights):
    report = []
    report.append("DATA EXPLORATION INSIGHT REPORT\n")
    report.append(f"Rows: {df.shape[0]}")
    report.append(f"Columns: {df.shape[1]}")
    report.append("\nKey Insights:")

    for insight in insights:
        report.append(f"- {insight}")

    return "\n".join(report)


def dataframe_to_csv(df):
    return df.to_csv(index=False).encode("utf-8")
