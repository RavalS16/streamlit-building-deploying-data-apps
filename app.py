
import streamlit as st
import datetime

st.title("☕ Sannuu Chai Corner")

st.write(
    "Last updated:",
    datetime.datetime.now().strftime('%H:%M:%S')
)

st.header("Menu")

st.markdown("""
- **Masala Chai** - ₹20
- Ginger Chai - ₹25
- Elaichi Chai - ₹30
- **Special Cutting Chai** - ₹15
- Green Tea - ₹25
- Chocolate Tea - ₹35
""")

st.write("Opening Hours: 7:00 AM to 10:00 PM")

st.caption("Thank you for visiting Sannuu Chai Corner!")
