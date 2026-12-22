import streamlit as st
import pandas as pd
import joblib


# -----------------------------
# Load trained model
# -----------------------------
model = joblib.load("model/insurance_model.pkl")


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Insurance Expense Prediction",
    page_icon="💰",
    layout="centered"
)


# -----------------------------
# Title
# -----------------------------
st.title("💰 Insurance Expense Prediction")

st.write(
    "Enter customer information to predict insurance expenses."
)


# -----------------------------
# User Inputs
# -----------------------------

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=35
)

sex = st.selectbox(
    "Sex",
    ["male", "female"]
)

bmi = st.number_input(
    "BMI",
    min_value=10.0,
    max_value=60.0,
    value=28.5,
    step=0.1
)

children = st.number_input(
    "Number of Children",
    min_value=0,
    max_value=10,
    value=2
)

smoker = st.selectbox(
    "Smoker",
    ["yes", "no"]
)

region = st.selectbox(
    "Region",
    [
        "southwest",
        "southeast",
        "northwest",
        "northeast"
    ]
)


# -----------------------------
# Prediction Button
# -----------------------------

if st.button("Predict Insurance Expense"):

    # Create DataFrame
    new_customer = pd.DataFrame({
        "age": [age],
        "sex": [sex],
        "bmi": [bmi],
        "children": [children],
        "smoker": [smoker],
        "region": [region]
    })

    # Prediction
    prediction = model.predict(new_customer)

    # Display result
    st.success(
        f"Predicted Insurance Expense: ${prediction[0]:,.2f}"
    )