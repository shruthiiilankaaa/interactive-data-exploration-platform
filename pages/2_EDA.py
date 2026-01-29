import sys
import os

# Add project root to Python path
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

import streamlit as st
import plotly.express as px

from analysis.eda import (
    get_numeric_columns,
    get_categorical_columns,
    generate_insights,
    compute_skewness
)

st.header("📊 Exploratory Data Analysis")

if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"]

numeric_cols = get_numeric_columns(df)
categorical_cols = get_categorical_columns(df)

# ---------------------------
# Column selection
# ---------------------------
st.subheader("🔍 Select Columns")

selected_numeric = st.multiselect(
    "Numeric columns",
    numeric_cols,
    default=numeric_cols[:2] if len(numeric_cols) >= 2 else numeric_cols
)

# ---------------------------
# Distribution plots
# ---------------------------
st.subheader("📈 Distributions")

for col in selected_numeric:
    fig = px.histogram(
        df,
        x=col,
        nbins=30,
        title=f"Distribution of {col}",
        marginal="box"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Correlation heatmap
# ---------------------------
st.subheader("🔗 Correlation Heatmap")

if len(numeric_cols) >= 2:
    corr = df[numeric_cols].corr()

    fig_corr = px.imshow(
        corr,
        text_auto=True,
        title="Feature Correlation Matrix"
    )
    st.plotly_chart(fig_corr, use_container_width=True)

# ---------------------------
# Skewness table
# ---------------------------
st.subheader("📐 Skewness Analysis")

skew_df = compute_skewness(df).reset_index()
skew_df.columns = ["Feature", "Skewness"]

st.dataframe(skew_df, use_container_width=True)

# ---------------------------
# Auto Insights
# ---------------------------
st.subheader("🧠 Automated Insights")

insights = generate_insights(df)
for insight in insights:
    st.markdown(f"- {insight}")
