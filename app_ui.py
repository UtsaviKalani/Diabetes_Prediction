import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))
st.title("Diabetes Predictor")

glucose = st.number_input("Enter Glucose Level", min_value=0, max_value=300, value=100)
if st.button("Predict"):
    result = model.predict([[glucose]])
    
    if result[0] == 1:
        st.error("Diabetes Detected")
    else:
        st.success("No Diabetes")