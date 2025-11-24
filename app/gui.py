import streamlit as st
import pickle
import numpy as np
import os


# Load trained model
model = pickle.load(open('model/car_price_model.pkl', 'rb'))

# Page configuration
st.set_page_config(page_title="🚗 Used Car Price Predictor", page_icon="🚗", layout="centered")

# Sidebar
with st.sidebar:
    st.title("🚘 Used Car Price Prediction")
    st.markdown("""
        **Project By:** Uday Jadhav  
        **Technology:** Python, Streamlit, Machine Learning  
        **Dataset:** [Kaggle - CarDekho](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho)
    """)

# Header
st.markdown("<h2 style='text-align: center; color: #4B9CD3;'>🚗 Predict Your Used Car Price</h2>", unsafe_allow_html=True)
st.write("Fill the car details below and get your estimated selling price:")

# Input form
with st.form("car_prediction_form"):
    st.subheader("🔧 Enter Car Details")

    car_name = st.text_input("Car Name (e.g. Swift, Alto, BMW)")
    
    col1, col2 = st.columns(2)
    with col1:
        year = st.number_input("Year of Purchase", min_value=1990, max_value=2025, step=1)
        kms_driven = st.number_input("Kilometers Driven", min_value=0)
        fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
        owner = st.selectbox("Number of Previous Owners", [0, 1, 2, 3])

    with col2:
        present_price = st.number_input("Present Price (in Lakhs)", min_value=0.0, format="%.2f")
        seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
        transmission = st.selectbox("Transmission Type", ["Manual", "Automatic"])

    submitted = st.form_submit_button("Predict Price 💰")

# On Submit
if submitted:
    if car_name.strip() == "":
        st.error("❌ Please enter the car name.")
    else:
        # Encode fuel type
        fuel_Petrol = fuel_Diesel = fuel_CNG = 0
        if fuel_type == 'Petrol':
            fuel_Petrol = 1
        elif fuel_type == 'Diesel':
            fuel_Diesel = 1
        else:
            fuel_CNG = 1

        # Encode seller type and transmission
        seller_Individual = 1 if seller_type == 'Individual' else 0
        transmission_Manual = 1 if transmission == 'Manual' else 0

        # Calculate age
        age = 2025 - year

        # Final input
        input_data = np.array([[present_price, kms_driven, owner, age,
                                fuel_Diesel, fuel_Petrol, seller_Individual,
                                transmission_Manual]])

        # Prediction
        prediction = model.predict(input_data)[0]
        prediction = round(prediction, 2)

        # Output
        st.metric(label=f"🚙 Estimated Price for {car_name.title()}", value=f"₹ {prediction} Lakhs")