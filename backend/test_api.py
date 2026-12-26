import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "age": 30,
    "weight_kg": 65,
    "bmi": 22.5,
    "insurance_cover_lakh": 10,
    "policy_term_years": 5
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Prediction:", response.json())