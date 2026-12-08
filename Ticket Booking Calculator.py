
import streamlit as st

st.title("College Fest Desk")
st.header("Ticket Booking Calculator")

name = st.text_input("Enter Visitor Name")

event = st.selectbox(
    "Select Event",
    ["Dance Night", "Hackathon", "Quiz League", "Open Mic"]
)

prices = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150
}

tickets = st.number_input(
    "Number of Tickets",
    min_value=1,
    max_value=10,
    value=1
)

visitor = st.radio(
    "Visitor Type",
    ["Student", "Guest"]
)

coupons = st.slider(
    "Food Coupons",
    0, 5, 0
)

ticket_amount = prices[event] * tickets

if visitor == "Student":
    discount = ticket_amount * 0.10
else:
    discount = 0

coupon_amount = coupons * 40

final_total = ticket_amount - discount + coupon_amount

st.subheader("Booking Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Ticket Amount", f"Rs {ticket_amount:.0f}")
col2.metric("Discount", f"Rs {discount:.0f}")
col3.metric("Coupon Amount", f"Rs {coupon_amount:.0f}")
col4.metric("Final Total", f"Rs {final_total:.0f}")

# Task 2: Add Booking Using Session State

import pandas as pd

st.set_page_config(page_title="Fest Desk", page_icon="🎉")

st.title("🎉 College Fest Booking Desk")
st.write("Welcome to our College Fest!")

if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

prices = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150
}

# Sidebar inputs
with st.sidebar:

    st.header("New Booking")

    name = st.text_input("Visitor Name")

    event = st.selectbox(
        "Select Event",
        ["Dance Night", "Hackathon", "Quiz League", "Open Mic"]
    )

    tickets = st.number_input(
        "Number of Tickets",
        min_value=1,
        max_value=10,
        value=1
    )

    visitor = st.radio(
        "Visitor Type",
        ["Student", "Guest"]
    )

    coupons = st.slider(
        "Food Coupons",
        0, 5, 0
    )

    # Calculations
    ticket_amount = prices[event] * tickets

    if visitor == "Student":
        discount = ticket_amount * 0.10
    else:
        discount = 0

    coupon_amount = coupons * 40

    final_total = ticket_amount - discount + coupon_amount

    add_booking = st.button("Add Booking")

    if add_booking:

        if name.strip() == "":
            st.warning("Please enter visitor name.")

        else:
            booking = {
                "Visitor Name": name,
                "Event": event,
                "Tickets": tickets,
                "Visitor Type": visitor,
                "Coupons": coupons,
                "Final Total": final_total
            }

            st.session_state["bookings"].append(booking)

            st.success("Booking added successfully!")

# Main area results
st.header("Current Booking Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Ticket Amount", f"Rs {ticket_amount:.0f}")
col2.metric("Discount", f"Rs {discount:.0f}")
col3.metric("Coupon Amount", f"Rs {coupon_amount:.0f}")
col4.metric("Final Total", f"Rs {final_total:.0f}")

st.divider()

st.header("All Saved Bookings")

if st.session_state["bookings"]:

    df = pd.DataFrame(st.session_state["bookings"])

    st.write(df)

    booking_count = len(st.session_state["bookings"])

    grand_total = sum(
        booking["Final Total"]
        for booking in st.session_state["bookings"]
    )

    col1, col2 = st.columns(2)

    col1.metric("Total Bookings", booking_count)

    col2.metric("Grand Total", f"Rs {grand_total:.0f}")

else:
    st.info("No bookings added yet.")

# Task 4: Basic College Fest Registration App


import streamlit as st

st.title("🎉 Welcome to College Fest")
st.header("Visitor Registration")

# Visitor Name
name = st.text_input("Enter Visitor Name")

# Number of Tickets
tickets = st.number_input(
    "Number of Tickets",
    min_value=1,
    max_value=10,
    value=1
)

# Event Selection
event = st.selectbox(
    "Select Event",
    ["Dance Night", "Hackathon", "Quiz League", "Open Mic"]
)

# Event Prices
prices = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150
}

# Calculate Ticket Amount
ticket_amount = prices[event] * tickets

# Display Result
st.subheader("Registration Summary")

st.write("Visitor Name:", name)
st.write("Selected Event:", event)
st.write("Number of Tickets:", tickets)
st.write("Ticket Amount:", f"Rs {ticket_amount}")


