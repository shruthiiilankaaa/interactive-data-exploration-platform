import pandas as pd

def load_data(uploaded_file):
    """
    Load CSV or Excel files into a pandas DataFrame
    """
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    elif uploaded_file.name.endswith((".xls", ".xlsx")):
        df = pd.read_excel(uploaded_file)
    else:
        raise ValueError("Unsupported file format")

    return df
