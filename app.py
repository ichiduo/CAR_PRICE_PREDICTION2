import streamlit as st
import numpy as np
import pickle

# Load the trained linear regression model
model = pickle.load(open('lr_model_New.pkl', 'rb'))
#streamlit UI
st.set_page_config(page_title="Car Price Prediction", layout="centered")
st.title("Car Price Prediction App")    
st.markdown("Enter the details of the car to predict its selling price.")

# Input fields for user to enter car details
kms = st.number_input("Kms Driven", min_value=0, step=1000)
age = st.number_input("Car Age (in years)", min_value=0, step=1)
price = st.number_input("Original Price (in TZS)", min_value=0.0, step=0.1)
fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
transmission = st.selectbox("Transmission Type", ["Manual", "Automatic"])

#convert categorical variables to numerical format  
fuel_type_cng = 1 if fuel_type == "CNG" else 0
fuel_type_diesel = 1 if fuel_type == "Diesel" else 0    
fuel_type_petrol = 1 if fuel_type == "Petrol" else 0
transmission_automatic = 1 if transmission == "Automatic" else 0    
transmission_manual = 1 if transmission == "Manual" else 0
# Prepare the input data for prediction
if st.button("Predict Price"):
    input_data = np.array([[price, kms, age, fuel_type_cng, fuel_type_diesel, fuel_type_petrol, transmission_automatic, transmission_manual]])
    predicted_price = np.round(model.predict(input_data)[0])
    st.success(f"The predicted selling price of the car is: {predicted_price:.2f} TZS")