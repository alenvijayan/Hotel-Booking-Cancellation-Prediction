import streamlit as st
import pandas as pd
import numpy as np
import pickle

# ---------------------------------------
# PAGE CONFIG
# ---------------------------------------

st.set_page_config(
    page_title="Hotel Booking Cancellation Prediction",
    page_icon="🏨",
    layout="wide"
)

# ---------------------------------------
# LOAD MODEL FILES
# ---------------------------------------

model = pickle.load(
    open("hotel_booking_model.pkl", "rb")
)

scaler = pickle.load(
    open("scaler.pkl", "rb")
)

label_encoders = pickle.load(
    open("label_encoders.pkl", "rb")
)

selected_features = pickle.load(
    open("selected_features.pkl", "rb")
)

# ---------------------------------------
# TITLE
# ---------------------------------------

st.title("🏨 Hotel Booking Cancellation Prediction System")

st.markdown(
"""
Predict whether a hotel booking is likely to be cancelled
using a Machine Learning model.
"""
)

st.divider()

# ---------------------------------------
# INPUT FORM
# ---------------------------------------

col1, col2 = st.columns(2)

# ===============================
# LEFT COLUMN
# ===============================

with col1:

    hotel = st.selectbox(
        "Hotel Type",
        label_encoders["hotel"].classes_
    )

    lead_time = st.number_input(
        "Lead Time (Days)",
        min_value=0,
        max_value=800,
        value=50
    )

    adults = st.number_input(
        "Adults",
        min_value=1,
        max_value=10,
        value=2
    )

    children = st.number_input(
        "Children",
        min_value=0,
        max_value=10,
        value=0
    )

    babies = st.number_input(
        "Babies",
        min_value=0,
        max_value=5,
        value=0
    )

    meal = st.selectbox(
        "Meal Plan",
        label_encoders["meal"].classes_
    )

    country = st.selectbox(
        "Country",
        label_encoders["country"].classes_
    )

# ===============================
# RIGHT COLUMN
# ===============================

with col2:

    market_segment = st.selectbox(
        "Market Segment",
        label_encoders["market_segment"].classes_
    )

    deposit_type = st.selectbox(
        "Deposit Type",
        label_encoders["deposit_type"].classes_
    )

    customer_type = st.selectbox(
        "Customer Type",
        label_encoders["customer_type"].classes_
    )

    previous_cancellations = st.number_input(
        "Previous Cancellations",
        min_value=0,
        max_value=50,
        value=0
    )

    adr = st.number_input(
        "Average Daily Rate (ADR)",
        min_value=0.0,
        max_value=1000.0,
        value=100.0
    )

    special_requests = st.slider(
        "Special Requests",
        0,
        5,
        1
    )

    total_stay = st.number_input(
        "Total Stay (Days)",
        min_value=1,
        max_value=30,
        value=2
    )

st.divider()

predict = st.button(
    "Predict Booking Cancellation"
)
# ---------------------------------------
# PREDICTION
# ---------------------------------------

if predict:

        # Preserve original values for display

    hotel_name = hotel

    meal_name = meal

    country_name = country

    market_segment_name = market_segment

    deposit_name = deposit_type

    customer_name = customer_type
        # Encode categorical inputs
    
    hotel = label_encoders["hotel"].transform([hotel])[0]

    meal = label_encoders["meal"].transform([meal])[0]

    country = label_encoders["country"].transform([country])[0]

    market_segment = label_encoders["market_segment"].transform([market_segment])[0]

    deposit_type = label_encoders["deposit_type"].transform([deposit_type])[0]

    customer_type = label_encoders["customer_type"].transform([customer_type])[0]

    # Hidden default values

    arrival_year = 2017

    arrival_month = label_encoders["arrival_date_month"].transform(
        ["July"]
    )[0]

    arrival_week = 30

    arrival_day = 15

    distribution_channel = label_encoders[
        "distribution_channel"
    ].transform(
        ["TA/TO"]
    )[0]

    repeated_guest = 0

    previous_not_cancelled = 0

    reserved_room = label_encoders[
        "reserved_room_type"
    ].transform(
        ["A"]
    )[0]

    assigned_room = label_encoders[
        "assigned_room_type"
    ].transform(
        ["A"]
    )[0]

    booking_changes = 0

    agent = 0

    waiting_days = 0

    parking = 0

    # ---------------------------------------
    # Create DataFrame
    # ---------------------------------------

    input_data = pd.DataFrame({

        "hotel":[hotel],

        "lead_time":[lead_time],

        "arrival_date_year":[arrival_year],

        "arrival_date_month":[arrival_month],

        "arrival_date_week_number":[arrival_week],

        "arrival_date_day_of_month":[arrival_day],

        "adults":[adults],

        "children":[children],

        "babies":[babies],

        "meal":[meal],

        "country":[country],

        "market_segment":[market_segment],

        "distribution_channel":[distribution_channel],

        "is_repeated_guest":[repeated_guest],

        "previous_cancellations":[previous_cancellations],

        "previous_bookings_not_canceled":[previous_not_cancelled],

        "reserved_room_type":[reserved_room],

        "assigned_room_type":[assigned_room],

        "booking_changes":[booking_changes],

        "deposit_type":[deposit_type],

        "agent":[agent],

        "days_in_waiting_list":[waiting_days],

        "customer_type":[customer_type],

        "adr":[adr],

        "required_car_parking_spaces":[parking],

        "total_of_special_requests":[special_requests],

        "total_stay":[total_stay]

    })

    # Maintain feature order

    input_data = input_data[selected_features]

    # Scale

    input_scaled = scaler.transform(input_data)

    # Prediction

    prediction = model.predict(input_scaled)[0]

    probability = model.predict_proba(input_scaled)[0]

    cancel_probability = probability[1] * 100

    stay_probability = probability[0] * 100

    st.divider()

    st.subheader("Prediction Result")

    col1, col2 = st.columns(2)

    with col1:

        if prediction == 1:

            st.error("🔴 Booking is likely to be Cancelled")

        else:

            st.success("🟢 Booking is likely to be Confirmed")

    with col2:

        st.metric(

            "Cancellation Probability",

            f"{cancel_probability:.2f}%"

        )
    # ---------------------------------------
    # Risk Level
    # ---------------------------------------

    if cancel_probability < 30:
        risk = "🟢 LOW"
        color = "green"

    elif cancel_probability < 70:
        risk = "🟡 MEDIUM"
        color = "orange"

    else:
        risk = "🔴 HIGH"
        color = "red"

    st.markdown("---")

    st.subheader("Booking Analysis")

    metric1, metric2, metric3 = st.columns(3)

    with metric1:

        st.metric(
            "Confirmation Probability",
            f"{stay_probability:.2f}%"
        )

    with metric2:

        st.metric(
            "Cancellation Probability",
            f"{cancel_probability:.2f}%"
        )

    with metric3:

        st.markdown(
            f"""
            <h3 style='color:{color};'>
            {risk}
            </h3>
            """,
            unsafe_allow_html=True
        )

    st.progress(cancel_probability / 100)

    # ---------------------------------------
    # Booking Summary
    # ---------------------------------------

    st.markdown("---")

    st.subheader("Booking Summary")

    summary = pd.DataFrame({

        "Feature":[

            "Hotel",
            "Lead Time",
            "Adults",
            "Children",
            "Babies",
            "Meal",
            "Country",
            "Market Segment",
            "Deposit Type",
            "Customer Type",
            "ADR",
            "Previous Cancellations",
            "Special Requests",
            "Total Stay"

        ],

        "Value":[

            hotel_name,
            lead_time,
            adults,
            children,
            babies,
            meal_name,
            country_name,
            market_segment_name,
            deposit_name,
            customer_name,
            adr,
            previous_cancellations,
            special_requests,
            total_stay

        ]

    })

    st.dataframe(
        summary,
        use_container_width=True
    )

    # ---------------------------------------
    # Recommendations
    # ---------------------------------------

    st.markdown("---")

    st.subheader("Hotel Recommendations")

    if prediction == 1:

        st.error(
            "High probability of booking cancellation."
        )

        recommendations = []

        if lead_time > 90:
            recommendations.append(
                "• Contact the guest to reconfirm the reservation."
            )

        if deposit_name == "No Deposit":
            recommendations.append(
                "• Consider requesting an advance deposit."
            )

        if previous_cancellations > 0:
            recommendations.append(
                "• Guest has previous cancellations. Monitor carefully."
            )

        if special_requests == 0:
            recommendations.append(
                "• Send a reminder email before arrival."
            )

        if adr > 180:
            recommendations.append(
                "• High-value booking. Prioritize follow-up."
            )

        if total_stay >= 7:
            recommendations.append(
                "• Offer incentives to reduce cancellation risk."
            )

        if len(recommendations) == 0:

            recommendations.append(
                "• Monitor reservation and confirm closer to arrival."
            )

        for item in recommendations:

            st.write(item)

    else:

        st.success(
            "Booking appears stable."
        )

        st.write("• Reservation is likely to be honored.")
        st.write("• Standard confirmation email is sufficient.")
        st.write("• Prepare room allocation as planned.")
        st.write("• Continue normal booking workflow.")
        
    # ---------------------------------------
    # DOWNLOAD REPORT
    # ---------------------------------------

    st.markdown("---")

    report = pd.DataFrame({

        "Prediction":[
            "Likely to Cancel" if prediction==1 else "Likely to Confirm"
        ],

        "Cancellation Probability (%)":[
            round(cancel_probability,2)
        ],

        "Confirmation Probability (%)":[
            round(stay_probability,2)
        ],

        "Risk Level":[
            risk
        ]

    })

    csv = report.to_csv(index=False).encode("utf-8")

    st.download_button(

        label="📥 Download Prediction Report",

        data=csv,

        file_name="Hotel_Booking_Prediction_Report.csv",

        mime="text/csv"

    )

# ---------------------------------------
# SIDEBAR
# ---------------------------------------

st.sidebar.title("🏨 Hotel Booking")

st.sidebar.markdown("---")

st.sidebar.info(
"""
### Hotel Booking Cancellation Prediction

This application predicts whether a hotel booking is likely to be cancelled using Machine Learning.

### Model Used

Random Forest Classifier

### Model Performance

✅ Test Accuracy : 89.49%

✅ ROC-AUC : 95.92%

### Technologies Used

- Python
- Streamlit
- Scikit-Learn
- Pandas
- NumPy
"""
)

st.sidebar.markdown("---")

st.sidebar.subheader("Features Used")

st.sidebar.write("""
✔ Hotel Type

✔ Lead Time

✔ Adults

✔ Children

✔ Babies

✔ Meal Plan

✔ Country

✔ Market Segment

✔ Deposit Type

✔ Customer Type

✔ Previous Cancellations

✔ ADR

✔ Special Requests

✔ Total Stay
""")

st.sidebar.markdown("---")

st.sidebar.success(
"Built for Hotel Revenue Management & Booking Analytics."
)

# ---------------------------------------
# FOOTER
# ---------------------------------------

st.markdown("---")

st.markdown(
"""
<div style='text-align:center'>

<h4>🏨 Hotel Booking Cancellation Prediction System</h4>

Developed using Random Forest & Streamlit

</div>
""",
unsafe_allow_html=True
)