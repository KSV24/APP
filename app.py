import streamlit as st
st.set_page_config(page_title="Railway Booking", layout="wide")
st.title("🚆 Railway Ticket Booking System")
st.write("Book your train ticket quickly and easily")
st.image("train.jpg", width="stretch")
st.header("👤 Passenger Details")
col1, col2 = st.columns(2)
with col1:
    name = st.text_input("Passenger Name")
    age = st.number_input("Age", min_value=1, max_value=100)

with col2:
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    phone = st.text_input("Phone Number")

st.markdown("---")
st.header("🚉 Journey Details")
col3, col4 = st.columns(2)
with col3:
    source = st.selectbox(
        "From",
        ["Chennai", "Bangalore", "Hyderabad", "Mumbai", "Delhi"]
    )
    destination = st.selectbox(
        "To",
        ["Delhi", "Kolkata", "Chennai", "Mumbai", "Bangalore"]
    )
with col4:
    date = st.date_input("Journey Date")
    train = st.selectbox(
        "Select Train",
        [
            "Rajdhani Express",
            "Shatabdi Express",
            "Duronto Express",
            "Garib Rath",
            "Superfast Express"
        ]
    )
st.markdown("---")
st.header("💺 Travel Preferences")
col5, col6 = st.columns(2)
with col5:
    travel_class = st.radio(
        "Select Class",
        ["Sleeper", "AC 3 Tier", "AC 2 Tier", "First Class"]
    )
with col6:
    seat_pref = st.selectbox(
        "Seat Preference",
        ["Window", "Middle", "Upper"]
    )
tickets = st.number_input("Number of Tickets", min_value=1, max_value=10)
st.markdown("---")
price_table = {
    "Sleeper": 500,
    "AC 3 Tier": 1000,
    "AC 2 Tier": 1500,
    "First Class": 2500
}
price = price_table[travel_class]
total_price = price * tickets
st.write(f"💰 **Price per ticket:** ₹{price}")
st.write(f"💰 **Total Price:** ₹{total_price}")
st.markdown("---")

if st.button("🎟 Book Ticket"):
    st.success("✅ Ticket Booked Successfully!")
    st.subheader("📄 Ticket Details")
    st.write("Passenger Name:", name)
    st.write("Age:", age)
    st.write("Gender:", gender)
    st.write("Phone:", phone)
    st.write("Train:", train)
    st.write("From:", source)
    st.write("To:", destination)
    st.write("Date:", date)
    st.write("Class:", travel_class)
    st.write("Seat Preference:", seat_pref)
    st.write("Tickets:", tickets)
    st.write("Total Paid: ₹", total_price)