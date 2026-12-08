# Task 2 – Build CSV Upload Application
# Task 3 - Add Data Validation and Filtering


import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Coaching Explorer",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Ahmedabad Coaching Class")
st.header("Student Data Explorer")

# CSV Upload
uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is None:

    st.info("Please upload a CSV file to explore.")

else:

    df = pd.read_csv(uploaded_file)

    # Required Columns
    required = {
        "batch",
        "attendance_pct",
        "fees_paid"
    }

    missing = required - set(df.columns)

    if missing:

        st.error(
            f"Missing required columns: {', '.join(sorted(missing))}"
        )

        st.stop()

    # Dataset Preview
    st.subheader("Dataset Preview")

    rows = st.number_input(
        "Select Number of Rows",
        min_value=5,
        max_value=50,
        value=10
    )

    st.write(df.head(int(rows)))

    st.write("Total Rows:", df.shape[0])
    st.write("Total Columns:", df.shape[1])

    st.divider()

    # Filters
    st.header("Student Filters")

    batch = st.selectbox(
        "Select Batch",
        ["All", "Morning", "Evening", "Weekend"]
    )

    attendance = st.slider(
        "Minimum Attendance",
        min_value=50,
        max_value=100,
        value=50
    )

    fees = st.radio(
        "Fees Paid",
        ["All", "Yes", "No"]
    )

    # Boolean Masks
    mask = pd.Series(True, index=df.index)

    if batch != "All":
        mask = mask & (df["batch"] == batch)

    mask = mask & (
        df["attendance_pct"] >= attendance
    )

    if fees != "All":
        mask = mask & (df["fees_paid"] == fees)

    # Filter using .loc
    filtered_df = df.loc[mask]

    st.subheader("Filtered Student Records")

    st.write(filtered_df)

    st.write(
        f"Showing {len(filtered_df)} of {len(df)} students"
    )
