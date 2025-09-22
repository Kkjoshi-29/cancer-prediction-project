import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("cancer_model.pkl")

st.title("🎗️ Cancer Prediction App")
st.write("Enter patient details to predict whether tumor is Benign or Malignant")

# Example input fields (adjust based on your dataset features)
mean_radius = st.number_input("Mean Radius", 0.0, 50.0, 14.0)
mean_texture = st.number_input("Mean Texture", 0.0, 50.0, 19.0)
mean_perimeter = st.number_input("Mean Perimeter", 0.0, 200.0, 90.0)
mean_area = st.number_input("Mean Area", 0.0, 3000.0, 600.0)
mean_smoothness = st.number_input("Mean Smoothness", 0.0, 1.0, 0.1)

if st.button("Predict"):
    input_data = np.array([[mean_radius, mean_texture, mean_perimeter, mean_area, mean_smoothness]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High Risk: Malignant Tumor Detected")
    else:
        st.success("✅ Low Risk: Benign Tumor")
