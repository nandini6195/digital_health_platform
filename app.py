# Streamlit app placeholder
import streamlit as st
import requests

st.title("Digital Health Intelligence Dashboard")

age = st.number_input("Age", 1, 100)
bmi = st.number_input("BMI", 10.0, 50.0)
bp = st.number_input("Blood Pressure", 50, 200)
glucose = st.number_input("Glucose", 50, 200)
insulin = st.number_input("Insulin", 1.0, 300.0)

if st.button("Predict Risk"):
    payload = {
        "age": age,
        "bmi": bmi,
        "blood_pressure": bp,
        "glucose": glucose,
        "insulin": insulin
    }
    response = requests.post("http://localhost:8000/predict", json=payload)
    st.success(f"Predicted Risk Score: {response.json()['risk_score']:.2f}")
