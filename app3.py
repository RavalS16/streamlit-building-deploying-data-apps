
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Two Wheeler Price Prediction",
    layout="centered"
)

st.title("Two-Wheeler Price Prediction")
st.write("Estimate the price of a used two-wheeler.")

# Load model only once
@st.cache_resource
def load_model():
    return joblib.load("two_wheeler_model.pkl")


# Handle missing model file
try:
    model = load_model()

except FileNotFoundError:
    st.error("Model file not found! Please run train_model.py first.")
    st.stop()


# Indian number formatting
def indian_format(number):
    number = str(int(number))
    if len(number) <= 3:
        return number

    last_three = number[-3:]
    remaining = number[:-3]

    parts = []
    while len(remaining) > 2:
        parts.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        parts.insert(0, remaining)

    return ",".join(parts + [last_three])


# Prediction form
with st.form("price_prediction_form"):

    st.subheader("Enter Two-Wheeler Details")

    age_years = st.number_input(
        "Age (Years)",
        min_value=1,
        max_value=12,
        value=3,
        step=1
    )

    km_driven = st.number_input(
        "Kilometers Driven",
        min_value=0,
        max_value=90000,
        value=15000,
        step=500
    )

    engine_cc = st.selectbox(
        "Engine Capacity (CC)",
        [100, 110, 125, 150, 200, 350]
    )

    owners = st.radio(
        "Number of Previous Owners",
        [1, 2, 3],
        horizontal=True
    )

    submit = st.form_submit_button("Estimate price")


# Prediction
if submit:

    # Check invalid combination
    if age_years > 5 and km_driven < 5000:

        st.error(
            "Invalid details! For a vehicle older than 5 years, "
            "kilometers driven must be at least 5,000."
        )

    else:

        input_data = pd.DataFrame(
            [[age_years, km_driven, engine_cc, owners]],
            columns=[
                "age_years",
                "km_driven",
                "engine_cc",
                "owners"
            ]
        )

        prediction = model.predict(input_data)[0]

        # Round to nearest 100
        estimated_price = round(prediction / 100) * 100

        formatted_price = indian_format(estimated_price)

        st.success(
            f"Estimated price: Rs {formatted_price}"
        )
