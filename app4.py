
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title="Gym Member Churn Prediction",
    layout="wide"
)

st.title("Gym Member Churn Prediction")
st.write("Predict the likelihood of a gym member leaving the gym.")

# Load model once
@st.cache_resource
def load_model():
    return joblib.load(BASE_DIR / "gym_churn_model.joblib")


# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv(BASE_DIR / "gym_members.csv")


# Handle missing model
try:
    model = load_model()
except FileNotFoundError:
    st.error("Model file not found. Please run train_gym_model.py.")
    st.stop()


# Sidebar inputs
st.sidebar.header("Member Details")

age = st.sidebar.number_input(
    "Age",
    min_value=18,
    max_value=60,
    value=30
)

visits_per_week = st.sidebar.slider(
    "Visits per Week",
    min_value=0,
    max_value=7,
    value=3
)

months_active = st.sidebar.slider(
    "Months Active",
    min_value=1,
    max_value=36,
    value=12
)

monthly_fee_inr = st.sidebar.selectbox(
    "Monthly Fee (INR)",
    [800, 1200, 1800]
)


# Tabs
tab1, tab2 = st.tabs([
    "Check a member",
    "Gym overview"
])


# --------------------------------
# TAB 1: Check a member
# --------------------------------

with tab1:

    st.subheader("Member Churn Risk")

    input_data = pd.DataFrame(
        [[
            age,
            visits_per_week,
            months_active,
            monthly_fee_inr
        ]],
        columns=[
            "age",
            "visits_per_week",
            "months_active",
            "monthly_fee_inr"
        ]
    )

    churn_probability = model.predict_proba(
        input_data
    )[0][1]

    risk_percentage = churn_probability * 100

    st.metric(
        "Churn Risk",
        f"{risk_percentage:.2f}%"
    )

    if risk_percentage < 30:
        st.success("Low churn risk. This member is likely to stay.")
    else:
        st.error("High churn risk. This member may leave the gym.")

    st.write("### Entered Member Details")
    st.dataframe(input_data, use_container_width=True)


# --------------------------------
# TAB 2: Gym overview
# --------------------------------

with tab2:

    st.subheader("Gym Member Data Overview")

    try:
        df = load_data()
    except FileNotFoundError:
        st.error("gym_members.csv not found. Please generate the dataset first.")
        st.stop()

    col1, col2 = st.columns(2)

    # Churn rate by monthly fee
    with col1:

        fee_churn = (
            df.groupby("monthly_fee_inr")["churned"]
            .mean()
            .mul(100)
            .reset_index(name="churn_rate")
        )

        fig_bar = px.bar(
            fee_churn,
            x="monthly_fee_inr",
            y="churn_rate",
            title="Churn Rate by Monthly Fee",
            labels={
                "monthly_fee_inr": "Monthly Fee (INR)",
                "churn_rate": "Churn Rate (%)"
            },
            color="monthly_fee_inr"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

    # Visits per week histogram
    with col2:

        fig_hist = px.histogram(
            df,
            x="visits_per_week",
            color="churned",
            barmode="overlay",
            title="Visits per Week by Churn Status",
            labels={
                "visits_per_week": "Visits per Week",
                "churned": "Churned",
                "count": "Number of Members"
            },
            color_discrete_map={
                0: "green",
                1: "red"
            }
        )

        st.plotly_chart(
            fig_hist,
            use_container_width=True
        )

    st.subheader("Gym Dataset")

    st.write("Total Members:", len(df))
    st.write("Total Churned Members:", int(df["churned"].sum()))

    st.dataframe(df, use_container_width=True)
