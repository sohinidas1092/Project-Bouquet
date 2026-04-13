import streamlit as st

st.title("Leap Year Calculator")

year = st.number_input("Enter a year", min_value=1, step=1)

def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False

if st.button("Check"):
    if is_leap_year(year):
        st.success(f"{year} is a Leap Year 🎉")
    else:
        st.error(f"{year} is NOT a Leap Year ❌")