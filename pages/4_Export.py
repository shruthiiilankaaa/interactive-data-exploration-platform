import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from utils.export_utils import dataframe_to_csv, generate_insight_report
from analysis.eda import generate_insights

st.header("📤 Export Data & Reports")

if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df_original = st.session_state["df"]
df_cleaned = st.session_state.get("cleaned_df")

# -------------------------
# Dataset selection
# -------------------------
st.subheader("📁 Select Dataset Version")

dataset_choice = st.radio(
    "Choose dataset to export:",
    options=["Original Dataset", "Cleaned Dataset"]
)

if dataset_choice == "Cleaned Dataset" and df_cleaned is None:
    st.warning("No cleaned dataset found. Please run the cleaning pipeline first.")
    st.stop()

df_to_export = df_cleaned if dataset_choice == "Cleaned Dataset" else df_original

st.subheader("👀 Dataset Preview")
st.dataframe(df_to_export.head(), use_container_width=True)

# -------------------------
# Export dataset
# -------------------------
st.subheader("⬇️ Download Dataset")

csv = dataframe_to_csv(df_to_export)

st.download_button(
    label="Download Dataset as CSV",
    data=csv,
    file_name="dataset_export.csv",
    mime="text/csv"
)

# -------------------------
# Insight report
# -------------------------
st.subheader("🧠 Download Insight Report")

insights = generate_insights(df_original)
report_text = generate_insight_report(df_original, insights)

st.download_button(
    label="Download Insight Report (.txt)",
    data=report_text,
    file_name="eda_insight_report.txt",
    mime="text/plain"
)
