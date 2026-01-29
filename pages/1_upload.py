import streamlit as st
from utils.data_loader import load_data
from utils.profiling import dataset_overview, column_summary

st.header("📥 Upload Dataset")

uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file",
    type=["csv", "xls", "xlsx"]
)

if uploaded_file is not None:
    try:
        df = load_data(uploaded_file)
        st.session_state["df"] = df

        st.success("Dataset loaded successfully!")

        st.subheader("🔍 Dataset Overview")
        overview = dataset_overview(df)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Rows", overview["Rows"])
        col2.metric("Columns", overview["Columns"])
        col3.metric("Missing (%)", overview["Missing Cells (%)"])
        col4.metric("Duplicates", overview["Duplicate Rows"])

        st.subheader("📋 Column Summary")
        st.dataframe(column_summary(df), use_container_width=True)

        with st.expander("👀 Preview Data"):
            st.dataframe(df.head(), use_container_width=True)

    except Exception as e:
        st.error(f"Error loading file: {e}")
