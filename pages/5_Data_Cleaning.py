import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

from analysis.cleaning import (
    fill_missing_values,
    handle_outliers_iqr,
    encode_categorical,
    scale_features
)

st.header("🧹 Data Cleaning & Feature Engineering")

if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"]

st.subheader("🔧 Cleaning Options")

missing_strategy = st.selectbox(
    "Missing value strategy",
    ["mean", "median"]
)

apply_outliers = st.checkbox("Cap outliers using IQR method")
apply_encoding = st.checkbox("Encode categorical variables")
scaling_method = st.selectbox(
    "Scaling method",
    ["None", "standard", "minmax"]
)

if st.button("🚀 Apply Cleaning Pipeline"):
    cleaned_df = df.copy()

    cleaned_df = fill_missing_values(cleaned_df, missing_strategy)

    if apply_outliers:
        cleaned_df = handle_outliers_iqr(cleaned_df)

    if apply_encoding:
        cleaned_df = encode_categorical(cleaned_df)

    if scaling_method != "None":
        cleaned_df = scale_features(cleaned_df, scaling_method)

    st.session_state["cleaned_df"] = cleaned_df

    st.success("Cleaning pipeline applied successfully!")

    st.subheader("🆕 Cleaned Dataset Preview")
    st.dataframe(cleaned_df.head(), use_container_width=True)
