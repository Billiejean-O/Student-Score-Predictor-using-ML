# Student-Score-Predictor-using-ML
A ML Model Score Predictor that uses numerous variables and data from students habits to determine final grade.

# 🎓 Student Exam Score Predictor

A Machine Learning and Web Application project developed for CS Data Analysis and Machine Learning coursework. This project analyzes student daily habits, trains a regression model to predict exam scores, and deploys an interactive prediction dashboard using Streamlit.

---

## 📌 Project Overview

Understanding the factors that influence academic performance can help students optimize their daily routines. This project walks through the complete data science pipeline:
- **Data Exploration & Cleaning:** Analyzing 1,000 student records, handling missing values, and validating feature distributions.
- **Data Analysis & Visualization:** Univariate and bivariate analysis of habit metrics (study hours, sleep, attendance, mental health).
- **Model Training & Export:** Preprocessing numerical and categorical features, training regression models, and saving the best model via `joblib`.
- **Web App Deployment:** Creating an interactive UI using Streamlit to allow real-time predictions based on user # Student Exam Score Predictor

Predicts a student's exam score from study hours, attendance,
mental health rating, sleep, and part-time job status.
Built with Python, scikit-learn, and Streamlit.

## Run locally
1. Clone the repo
2. pip install -r requirements.txt
3. streamlit run app.py

## Files
- notebook.ipynb: data analysis and model training
- best_model.pkl: trained model
- app.py: Streamlit dashboard

## Results
Best model: [name], R² = [score]

## 🛠️ Project Structure

```text
├── student_habits_performance.csv  # Raw dataset
├── notebooks/
│   └── analysis_and_training.ipynb # Data cleaning, EDA & ML pipeline
├── best_model.pkl                  # Trained Scikit-Learn model pipeline
├── app.py                          # Streamlit web application
├── requirements.txt                # Python dependency file
└── README.md                       # Project documentation

