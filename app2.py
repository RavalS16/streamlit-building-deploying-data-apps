
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Society Power Dashboard",
    layout="wide"
)

st.title("Society Electricity Dashboard")
st.write("Electricity usage and bill analysis for Blocks A, B, C and D.")

# Load dataset using cache
@st.cache_data
def load_data():
    df = pd.read_csv("society_power.csv")
    df["month"] = pd.to_datetime(df["month"])
    return df

df = load_data()

# Fixed colours for each block
block_colors = {
    "A": "blue",
    "B": "green",
    "C": "orange",
    "D": "red"
}

# -----------------------------------
# TASK 1: Interactive Plotly Line Chart
# -----------------------------------

st.subheader("Interactive Monthly Electricity Analysis")

column = st.selectbox(
    "Select Column",
    ["units_kwh", "bill_inr"]
)

selected_block = st.radio(
    "Select Block",
    ["All blocks", "A", "B", "C", "D"],
    horizontal=True
)

if selected_block == "All blocks":
    filtered_data = df
else:
    filtered_data = df[df["block"] == selected_block]

fig_line = px.line(
    filtered_data,
    x="month",
    y=column,
    color="block",
    markers=True,
    color_discrete_map=block_colors,
    title="Monthly Electricity Consumption and Bill",
    labels={
        "month": "Month",
        "block": "Society Block",
        "units_kwh": "Units (kWh)",
        "bill_inr": "Electricity Bill (INR)"
    },
    hover_data={
        "month": True,
        "block": True,
        column: ":,.2f"
    }
)

st.plotly_chart(fig_line, use_container_width=True)


# -----------------------------------
# TASK 2: Sorted Plotly Bar Chart
# -----------------------------------

st.subheader("Total Units Consumption by Block")

block_total = (
    df.groupby("block")["units_kwh"]
    .sum()
    .reset_index()
    .sort_values(
        by="units_kwh",
        ascending=False
    )
)

fig_bar = px.bar(
    block_total,
    x="block",
    y="units_kwh",
    color="block",
    color_discrete_map=block_colors,
    title="Total Electricity Consumption by Block",
    labels={
        "block": "Society Block",
        "units_kwh": "Total Units (kWh)"
    }
)

st.plotly_chart(fig_bar, use_container_width=True)


# -----------------------------------
# TASK 3: Native Streamlit Line Chart
# -----------------------------------

st.subheader("Native Monthly Units by Block")

line_data = df.pivot(
    index="month",
    columns="block",
    values="units_kwh"
)

st.line_chart(line_data)


# -----------------------------------
# TASK 4: Native Streamlit Bar Chart
# -----------------------------------

st.subheader("Native Bar Chart - Total Units per Block")

native_bar = (
    df.groupby("block")["units_kwh"]
    .sum()
)

st.bar_chart(native_bar)


# -----------------------------------
# TASK 4: Native Streamlit Area Chart
# -----------------------------------

st.subheader("Society-wide Monthly Electricity Consumption")

monthly_total = (
    df.groupby("month")["units_kwh"]
    .sum()
    .to_frame()
)

st.area_chart(monthly_total)


# -----------------------------------
# Dashboard Summary
# -----------------------------------

st.subheader("Dashboard Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Units",
    f"{df['units_kwh'].sum():,} kWh"
)

col2.metric(
    "Total Electricity Bill",
    f"₹{df['bill_inr'].sum():,.2f}"
)

col3.metric(
    "Total Records",
    len(df)
)

st.success("Society Electricity Dashboard Completed!")
