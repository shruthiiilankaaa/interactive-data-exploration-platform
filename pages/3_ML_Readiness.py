import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

from analysis.ml_checks import (
    detect_id_columns,
    missing_value_report,
    high_correlation_pairs,
    detect_target_leakage,
    ml_readiness_check
)

st.header("🚨 ML Readiness & Data Leakage Checks")

if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"]

# -------------------------
# Target selection
# -------------------------
st.subheader("🎯 Select Target Variable")

target = st.selectbox("Target column (optional)", ["None"] + list(df.columns))
target = None if target == "None" else target

# -------------------------
# ML Readiness Checklist
# -------------------------
st.subheader("✅ ML Readiness Checklist")

checklist = ml_readiness_check(df)
for item, status in checklist.items():
    if status:
        st.success(f"{item}: OK")
    else:
        st.warning(f"{item}: Needs Attention")

# -------------------------
# ID column detection
# -------------------------
st.subheader("🆔 ID-like Columns")

id_cols = detect_id_columns(df)
if id_cols:
    for col in id_cols:
        st.warning(f"`{col}` appears to be an ID column.")
else:
    st.success("No ID columns detected.")

# -------------------------
# Missing value warnings
# -------------------------
st.subheader("⚠️ High Missing Value Columns (>20%)")

missing_report = missing_value_report(df)
if missing_report:
    for col, pct in missing_report.items():
        st.warning(f"`{col}` has {pct}% missing values.")
else:
    st.success("No columns exceed missing-value threshold.")

# -------------------------
# Correlation warnings
# -------------------------
st.subheader("🔗 Highly Correlated Feature Pairs")

corr_pairs = high_correlation_pairs(df)
if corr_pairs:
    for f1, f2, corr in corr_pairs:
        st.warning(f"`{f1}` and `{f2}` correlation = {corr}")
else:
    st.success("No highly correlated feature pairs detected.")

# -------------------------
# Target leakage detection
# -------------------------
if target:
    st.subheader("🚨 Target Leakage Detection")

    leakage = detect_target_leakage(df, target)
    if leakage:
        for feature, corr in leakage:
            st.error(f"`{feature}` is highly correlated with `{target}` (corr = {corr})")
    else:
        st.success("No obvious target leakage detected.")
