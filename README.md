# Health Insurance Premium Prediction

## Project Overview
This project predicts health insurance premiums using Machine Learning regression algorithms. It uses customer information such as age, weight, BMI, insurance cover, and policy duration to estimate the premium.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Flask
- Streamlit
- Joblib

## Machine Learning Algorithms
1. Linear Regression
2. K-Nearest Neighbors (KNN)
3. Decision Tree Regressor
4. Random Forest Regressor

## Model Evaluation
The models were evaluated using:
- MAE
- MSE
- RMSE
- R² Score

The tuned Random Forest model achieved an R² score of approximately 95.40% on the test dataset.

## Project Structure
```text
Health_Insurance_Premium_Prediction/
├── dataset/
├── notebooks/
├── models/
├── backend/
├── frontend/
└── README.md
```

## How to Run the Project

### 1. Install dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn flask streamlit requests joblib
```

### 2. Start Flask backend
```bash
cd backend
python app.py
```

### 3. Start Streamlit frontend
Open another terminal from the main project folder:
```bash
python -m streamlit run frontend/streamlit_app.py
```

## Project Output
The application accepts user details and predicts the estimated health insurance premium.

## Note
This project uses a synthetic dataset for educational and demonstration purposes. Predictions are not actual insurance quotations.