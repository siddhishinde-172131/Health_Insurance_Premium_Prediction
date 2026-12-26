from flask import Flask, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load saved model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "best_model.pkl")

model = joblib.load(MODEL_PATH)


@app.route("/")
def home():
    return "Health Insurance Premium Prediction API is Running!"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    features = np.array([[
        data["age"],
        data["weight_kg"],
        data["bmi"],
        data["insurance_cover_lakh"],
        data["policy_term_years"]
    ]])

    prediction = model.predict(features)

    return jsonify({
        "predicted_premium": round(float(prediction[0]), 2)
    })


if __name__ == "__main__":
    app.run(debug=True)