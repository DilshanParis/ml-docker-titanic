import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://localhost:8000/predict")

st.set_page_config(
    page_title="Titanic Survival Predictor",
    layout="centered"
)

st.title("🚢 Titanic Survival Prediction")
st.write("Enter passenger details to predict survival probability.")

with st.form("prediction_form"):
    pclass = st.selectbox("Passenger Class", [1, 2, 3])
    sex = st.selectbox("Sex", ["male", "female"])
    age = st.number_input("Age", min_value=0.0, max_value=100.0, value=30.0)
    fare = st.number_input("Fare", min_value=0.0, value=32.0)
    embarked = st.selectbox("Embarked", ["C", "Q", "S"])

    submitted = st.form_submit_button("Predict")

if submitted:
    payload = {
        "Pclass": pclass,
        "Sex": sex,
        "Age": age,
        "Fare": fare,
        "Embarked": embarked,
    }

    try:
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()

        result = response.json()

        survived = result["survived"]
        probability = result["survival_probability"]

        if survived == 1:
            st.success(f"Passenger is likely to survive ✅")
        else:
            st.error(f"Passenger is unlikely to survive ❌")

        st.metric(
            label="Survival Probability",
            value=f"{probability:.2%}"
        )

    except requests.exceptions.RequestException as e:
        st.error("Could not connect to prediction service.")
        st.exception(e)
