import streamlit as st
import pandas as pd
import joblib

# ------------------------------------
# Page Configuration
# ------------------------------------
st.set_page_config(
    page_title="Student Exam Score Predictor",
    page_icon="🎓",
    layout="centered"
)

# ------------------------------------
# Load Model
# ------------------------------------
model = joblib.load("student_model.pkl")
feature_names = joblib.load("feature_names.pkl")

st.title("🎓 Student Exam Score Prediction")

st.write("Enter the student's information below.")

# ------------------------------------
# User Inputs
# ------------------------------------

input_data = {}

for feature in feature_names:

    if feature.lower().find("hours") != -1:
        input_data[feature] = st.number_input(feature, 0, 24, 5)

    elif feature.lower().find("attendance") != -1:
        input_data[feature] = st.number_input(feature, 0, 100, 80)

    elif feature.lower().find("score") != -1:
        input_data[feature] = st.number_input(feature, 0, 100, 70)

    elif feature.lower().find("sleep") != -1:
        input_data[feature] = st.number_input(feature, 0, 15, 7)

    elif feature.lower().find("exercise") != -1:
        input_data[feature] = st.number_input(feature, 0, 10, 3)

    elif feature.lower().find("study") != -1:
        input_data[feature] = st.number_input(feature, 0, 10, 5)

    else:
        input_data[feature] = st.number_input(feature, value=0)

# ------------------------------------
# Prediction
# ------------------------------------

if st.button("Predict Exam Score"):

    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)

    st.success(f"Predicted Exam Score : {prediction[0]:.2f}")