import streamlit as st

st.title("Carbon Footprint Calculator")

units = st.number_input("Home electricity units per month", min_value=0.0)
cylinders = st.number_input("LPG cylinders per month", min_value=0.0)
people = st.number_input("People in your home", min_value=1, value=1)
petrol = st.number_input("Your petrol use per month (litres)", min_value=0.0)

if st.button("Calculate"):
    results = {
        "Electricity": units * 0.71 / people,
        "Cooking gas": cylinders * 42 / people,
        "Petrol": petrol * 2.3,
    }
    total = sum(results.values())
    st.metric("Monthly footprint", f"{total:.1f} kg CO2")
    st.bar_chart(results)
    if total > 0:
        st.write("Biggest source:", max(results, key=results.get))
