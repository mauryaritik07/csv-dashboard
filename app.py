import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# Page setup
st.set_page_config(page_title="📊 CSV Data Explorer", layout="wide")

# Title
st.markdown("""
<h1 style='text-align: center; color: #4B8BBE;'>📊 CSV Data Explorer</h1>
<p style='text-align: center;'>Upload your CSV file to explore it visually with summaries and charts.</p>
<hr />
""", unsafe_allow_html=True)

# File uploader
uploaded_file = st.file_uploader("📂 Upload your CSV file", type=["csv"])

def validate_csv(file) -> bool:
    """Simple validation to check CSV content is readable."""
    try:
        pd.read_csv(file, nrows=5)  # Try reading just 5 rows (efficient + quick)
        return True
    except Exception:
        return False

# File handling
if uploaded_file is not None:
    file_name = uploaded_file.name
    if validate_csv(uploaded_file):
        uploaded_file.seek(0)  # Reset pointer after validation
        df = pd.read_csv(uploaded_file)
        st.success(f"✅ '{file_name}' uploaded and validated successfully.")
    else:
        st.error("❌ The uploaded file is not a valid CSV or is corrupted.")
        st.stop()
else:
    st.info("No file uploaded. Using sample dataset.")
    df = pd.read_csv("RS_Session_262_AU_350_C.csv")

# Data display
with st.expander("🔍 Data Preview"):
    st.dataframe(df.head(), use_container_width=True)

with st.expander("📄 Data Summary"):
    st.write(df.describe())

with st.expander("ℹ️ Column Info"):
    st.write(df.dtypes)

# Visualization section
st.markdown("---")
st.subheader("📈 Data Visualization")

numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()

if numeric_cols:
    col1, col2 = st.columns([2, 2])

    with col1:
        selected_column = st.selectbox("🔢 Select numeric column", numeric_cols)

    with col2:
        chart_type = st.selectbox("📊 Choose chart type", ["Line Chart", "Bar Chart", "Histogram"])

    st.markdown("### Chart")

    if chart_type == "Line Chart":
        st.line_chart(df[selected_column])

    elif chart_type == "Bar Chart":
        st.bar_chart(df[selected_column])

    elif chart_type == "Histogram":
        fig, ax = plt.subplots()
        ax.hist(df[selected_column], bins=20, color='#4B8BBE', edgecolor='white')
        ax.set_title(f"{selected_column} Distribution")
        st.pyplot(fig)
else:
    st.warning("No numeric columns found for visualization.")
