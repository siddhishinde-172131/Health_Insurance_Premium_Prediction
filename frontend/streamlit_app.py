import streamlit as st
import requests

st.title("Health Insurance Premium Prediction")
st.write("Enter your details to predict the insurance premium.")

age = st.number_input("Age", min_value=18, max_value=75, value=30)

weight = st.number_input(
    "Weight (kg)", min_value=32.5, max_value=152.3, value=65.0
)

bmi = st.number_input(
    "BMI", min_value=16.0, max_value=43.0, value=22.5
)

insurance_cover = st.number_input(
    "Insurance Cover (Lakhs)", min_value=2.0, max_value=30.0, value=10.0
)

policy_term = st.number_input(
    "Policy Term (Years)", min_value=1, max_value=20, value=5
)

if st.button("Predict Premium"):

    data = {
        "age": age,
        "weight_kg": weight,
        "bmi": bmi,
        "insurance_cover_lakh": insurance_cover,
        "policy_term_years": policy_term
    }

    try:
        response = requests.post(
            "http://127.0.0.1:5000/predict",
            json=data
        )

        if response.status_code == 200:
            result = response.json()
            st.success(
                f"Predicted Insurance Premium: ₹{result['predicted_premium']}"
            )
        else:
            st.error("Prediction failed!")

    except requests.exceptions.ConnectionError:
        st.error("Please start the Flask backend first!")