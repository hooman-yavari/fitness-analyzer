import streamlit as st

st.title("Fitness & Body Analyzer")

st.write("Calculate your BMI and explore your body metrics.")

weight = st.number_input("Enter your weight (kg)", value=None,step=0.1, placeholder= "e.g. 75")
height = st.number_input("Enter your height (m)", value=None, step=0.01, placeholder= "e.g. 1.85")
age = st.number_input("Enter your age", value=None, step=1, placeholder= "e.g. 20")

st.write("Your weight is:", weight)
st.write("Your height is:", height)

if st.button("Calculate BMI"):

    if height is not None and height > 0 and weight is not None:

        bmi = round(weight / height ** 2, 2)

        st.success(f"Your BMI is: {bmi}")

    else:
        st.warning("Please enter a valid weight and height.")
