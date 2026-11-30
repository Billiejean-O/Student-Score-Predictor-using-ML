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
- **Web App Deployment:** Creating an interactive UI using Streamlit to allow real-time predictions based on user inputs.

---

## 🛠️ Project Structure

```text
├── student_habits_performance.csv  # Raw dataset
├── notebooks/
│   └── analysis_and_training.ipynb # Data cleaning, EDA & ML pipeline
├── best_model.pkl                  # Trained Scikit-Learn model pipeline
├── app.py                          # Streamlit web application
├── requirements.txt                # Python dependency file
└── README.md                       # Project documentation
