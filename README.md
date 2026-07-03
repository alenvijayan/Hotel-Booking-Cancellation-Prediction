# 🏨 Hotel Booking Cancellation Prediction System

## 📌 Overview

This project predicts whether a hotel booking is likely to be cancelled using Machine Learning. The system helps hotel managers identify high-risk bookings, enabling proactive strategies to reduce cancellations and improve revenue management.

The project includes:

- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Power BI Dashboard
- Random Forest Machine Learning Model
- Streamlit Web Application

---

## 🚀 Features

- Predict Booking Cancellation
- Cancellation Probability
- Risk Level Analysis
- Booking Summary
- Hotel Recommendations
- Download Prediction Report
- Interactive Streamlit Interface

---

## 🛠 Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Power BI

---

## 🤖 Machine Learning Models Compared

- Logistic Regression
- Decision Tree
- Random Forest ✅ (Selected)

### Final Model Performance

| Metric | Value |
|---------|--------|
| Train Accuracy | 99.63% |
| Test Accuracy | 89.49% |
| ROC-AUC Score | 95.92% |

---

## 📂 Dataset

- **Dataset:** Hotel Booking Demand
- **Records:** 119,390
- **Features Used:** 27
- **Target Variable:** `is_canceled`

---

## 📊 Power BI Dashboard

The dashboard includes:

- Total Bookings
- Total Cancelled Bookings
- Cancellation Rate
- Average Daily Rate (ADR)
- Hotel Type Distribution
- Booking Status
- Monthly Booking Trend
- Market Segment Analysis
- Deposit Type Analysis
- Customer Type Analysis
- Lead Time Analysis

---

## 📱 Streamlit Application

The application allows users to:

- Enter booking details
- Predict cancellation
- View cancellation probability
- Identify booking risk level
- Receive hotel recommendations
- Download a prediction report

---

## 📁 Project Structure

```text
Hotel-Booking-Cancellation-Prediction/
│
├── app.py
├── Hotel_Booking_Cancellation.ipynb
├── hotel_booking_model.pkl
├── scaler.pkl
├── label_encoders.pkl
├── selected_features.pkl
├── requirements.txt
├── README.md
└── Hotel Booking Dashboard.pbix
```

---

## ▶️ Run the Project

```bash
pip install -r requirements.txt

streamlit run app.py
```

---

## 🔮 Future Improvements

- SHAP Explainability
- Batch Prediction
- PDF Report Generation
- Cloud Deployment
- Real-Time Booking API Integration

---

## 👨‍💻 Developed By

**Alen V**