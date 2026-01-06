import streamlit as st
import pandas as pd

st.title("📊 Student Marks Analysis App")

# Upload CSV file
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    # Read CSV file
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Student Dataset")
    st.dataframe(df)

    # Check required columns
    required_columns = {"name", "subject", "marks"}
    if not required_columns.issubset(df.columns):
        st.error("CSV must contain columns: name, subject, marks")
    else:
        # Convert marks to numeric (safety)
        df["marks"] = pd.to_numeric(df["marks"], errors="coerce")

        # Basic insights
        st.subheader("📈 Basic Insights")

        avg_marks = df["marks"].mean()
        max_marks = df["marks"].max()
        min_marks = df["marks"].min()

        col1, col2, col3 = st.columns(3)
        col1.metric("Average Marks", round(avg_marks, 2))
        col2.metric("Highest Marks", max_marks)
        col3.metric("Lowest Marks", min_marks)

        # Filter by subject
        st.subheader("🔍 Filter by Subject")
        subjects = df["subject"].unique()
        selected_subject = st.selectbox("Select Subject", subjects)

        filtered_df = df[df["subject"] == selected_subject]
        st.dataframe(filtered_df)

        # Bar chart
        st.subheader("📊 Student Marks Bar Chart")
        st.bar_chart(filtered_df.set_index("name")["marks"])
