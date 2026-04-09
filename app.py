import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# Load model
model = pickle.load(open("arima_model.pkl", "rb"))

st.title("✈️ Airline Passenger Forecasting App")

st.write("Predict future passenger trends using ARIMA model")

# Input: number of months
steps = st.slider("Select number of months to forecast", 1, 24, 12)

# Button
if st.button("Forecast"):

    forecast = model.forecast(steps=steps)

    st.subheader("Forecasted Values:")
    st.write(forecast)

    # Plot
    plt.figure(figsize=(8,4))
    plt.plot(forecast, label="Forecast", color='red')
    plt.legend()
    st.pyplot(plt)