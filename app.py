import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("student_pickle", "rb") as f:
    model = pickle.load(f)

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Prediction")
st.write("Enter the student's details to predict the Performance Index.")

hours = st.number_input(
    "Hours Studied",
    min_value=0,
    max_value=24,
    value=5
)

previous_scores = st.number_input(
    "Previous Scores",
    min_value=0,
    max_value=100,
    value=70
)

activities = st.selectbox(
    "Extracurricular Activities",
    ["No", "Yes"]
)

# Convert Yes/No to 0/1
activities = 1 if activities == "Yes" else 0

sleep = st.number_input(
    "Sleep Hours",
    min_value=1,
    max_value=12,
    value=7
)

papers = st.number_input(
    "Sample Question Papers Practiced",
    min_value=0,
    max_value=20,
    value=5
)

if st.button("Predict Performance"):

    data = np.array([[hours,
                      previous_scores,
                      activities,
                      sleep,
                      papers]])

    prediction = model.predict(data)

    st.success(f"Predicted Performance Index: {prediction[0]:.2f}")
