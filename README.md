# Health Insurance Premium Prediction

## Project Overview
This project predicts health insurance premiums using Machine Learning techniques. It uses customer-related input features and a trained Random Forest model to estimate the premium.

The project includes a Flask API for backend predictions and a Streamlit web application for user interaction.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Flask
- Streamlit
- Jupyter Notebook

## Machine Learning Models
The following regression models were trained and evaluated:
- Linear Regression
- K-Nearest Neighbors (KNN)
- Decision Tree Regressor
- Random Forest Regressor

**Best Model:** Tuned Random Forest Regressor

## Model Performance

| Metric | Score |
|---|---:|
| MAE | 710.02 |
| MSE | 802366.68 |
| RMSE | 895.75 |
| R² Score | 0.9540 |

## Project Structure

```text
Health_Insurance_Premium_Prediction/
├── Dataset/
├── notebooks/
│   ├── EDA.ipynb
│   └── Model_Training.ipynb
├── models/
│   └── best_model.pkl
├── backend/
│   ├── app.py
│   └── test_api.py
├── frontend/
│   └── streamlit_app.py
├── report/
│   └── Project_Report.docx
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/siddhishinde-172131/Health_Insurance_Premium_Prediction.git
```

### 2. Open the project folder

```bash
cd Health_Insurance_Premium_Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Flask Backend

```bash
cd backend
python app.py
```

### 5. Run Streamlit Frontend

Open another terminal in the main project folder and run:

```bash
python -m streamlit run frontend/streamlit_app.py
```

## Features
- Data analysis and visualization
- Data preprocessing
- Machine Learning model training
- Hyperparameter tuning
- Model evaluation
- Flask REST API
- Interactive Streamlit interface
- Premium prediction based on user inputs

## Dataset Note
The project uses a synthetic dataset for educational and demonstration purposes. Predictions are not actual insurance quotes.

## Author
**Siddhi Shinde**

GitHub: [siddhishinde-172131](https://github.com/siddhishinde-172131)