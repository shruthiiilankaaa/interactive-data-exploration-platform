import streamlit as st

st.set_page_config(
    page_title="Interactive Data Exploration Platform",
    page_icon="📊",
    layout="wide"
)

# -------------------------
# Header
# -------------------------
st.markdown(
    """
# 📊 Interactive Data Exploration Platform

### A Complete Pre-Modeling Toolkit for Data Science

This application mirrors the **first phase of a real-world data science pipeline** —  
from raw data ingestion to **model-ready dataset export**.
"""
)

st.divider()

# -------------------------
# What this app does
# -------------------------
st.subheader("🚀 What Can You Do Here?")

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
✅ Upload CSV / Excel datasets  
✅ Automatically explore distributions, correlations & skewness  
✅ Generate statistical insights  
✅ Detect data quality & leakage issues  
"""
    )

with col2:
    st.markdown(
        """
✅ Assess ML readiness  
✅ Clean & preprocess data  
✅ Engineer features  
✅ Export original & cleaned datasets  
"""
    )

st.divider()

# -------------------------
# Workflow
# -------------------------
st.subheader("🧭 End-to-End Workflow")

st.markdown(
    """
**Follow this guided workflow from the sidebar:**

1️⃣ **Upload Dataset** — Load and profile your data  
2️⃣ **EDA** — Visualize patterns & generate insights  
3️⃣ **ML Readiness** — Detect issues before modeling  
4️⃣ **Data Cleaning** — Prepare model-ready features  
5️⃣ **Export** — Download datasets & insight reports  
"""
)

st.divider()

# -------------------------
# Why this matters
# -------------------------
st.subheader("🧠 Why This Matters")

st.markdown(
    """
Most modeling failures come from **poor data understanding and preparation**.

This platform focuses on:
- Preventing data leakage  
- Making preprocessing decisions explainable  
- Ensuring datasets are *safe* for machine learning  

📌 *Models come later. Good data comes first.*
"""
)

st.divider()

# -------------------------
# Call to action
# -------------------------
st.success(
    "👉 Start by uploading a dataset using the **Upload** page in the sidebar."
)

st.sidebar.header("🧭 Navigation")
st.sidebar.markdown(
    """
- Upload  
- EDA  
- ML Readiness  
- Data Cleaning  
- Export  
"""
)

st.sidebar.info(
    "This project demonstrates **real-world data science pipeline thinking**, not just visualization."
)
