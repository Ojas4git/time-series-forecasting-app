# ✈️ Time Series Forecasting Dashboard

This project is a Machine Learning-based web application that forecasts future airline passenger trends using time series analysis.

---

## 🚀 Features
- Forecasts future passenger data using ARIMA model
- Interactive dashboard using Streamlit
- Visualizes historical data along with predictions
- User can select number of months to forecast
- Displays insights such as last known value and next predicted value

---

## 📊 Model Details
- Model Used: ARIMA (AutoRegressive Integrated Moving Average)
- Differencing applied to achieve stationarity
- Forecast horizon: User-defined (1–24 months)

---

## 🛠️ Tech Stack
- Python
- Pandas, NumPy
- Matplotlib
- Statsmodels
- Streamlit

---

## 🌐 Live Demo
https://time-series-forecasting-app.streamlit.app

---

## 📁 Project Structure
- app.py → Streamlit application
- arima_model.pkl → trained ARIMA model
- airline-passengers.csv → dataset
- requirements.txt → dependencies

---

## 🧠 Key Learnings
- Time series data analysis
- Stationarity and differencing techniques
- ARIMA model implementation
- Forecasting future trends
- Deploying ML models using Streamlit

---

## 📌 Future Improvements
- Use SARIMA for seasonality handling
- Improve visualization with interactive charts
- Add confidence intervals for predictions
