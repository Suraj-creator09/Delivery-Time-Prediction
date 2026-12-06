import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from model import data, model, feature_columns, mae, r2


# PAGE SETTINGS
st.set_page_config(
    page_title="SmartDeliver",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 SmartDeliver")
st.write("Delivery Time Prediction System")


# SIDEBAR
menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Prediction"]
)


# DASHBOARD
if menu == "Dashboard":

    st.header("📊 Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Deliveries",
        len(data)
    )

    col2.metric(
        "Average Delivery Time",
        f"{data['Delivery_Time_min'].mean():.2f} min"
    )

    col3.metric(
        "Maximum Delivery Time",
        f"{data['Delivery_Time_min'].max():.2f} min"
    )

    st.divider()

    st.subheader("Model Performance")

    col1, col2 = st.columns(2)

    col1.metric(
        "Mean Absolute Error",
        f"{mae:.2f} min"
    )

    col2.metric(
        "R² Score",
        f"{r2:.2f}"
    )

    st.divider()


    # Distance vs Delivery Time (Line Graph)
    st.subheader("Distance vs Delivery Time")

    distance = data.groupby("Distance_km")["Delivery_Time_min"].mean()

    plt.plot(distance.index, distance.values)
    plt.xlabel("Distance (KM)")
    plt.ylabel("Delivery Time")
    plt.title("Distance vs Delivery Time")

    st.pyplot(plt)
    plt.clf()


    # Area Analysis (Horizontal Bar Graph)
    st.subheader("Area Analysis")

    area = data.groupby("Area")["Delivery_Time_min"].mean()

    plt.barh(area.index, area.values)
    plt.xlabel("Delivery Time")
    plt.ylabel("Area")
    plt.title("Area Analysis")

    st.pyplot(plt)
    plt.clf()


# PREDICTION
elif menu == "Prediction":

    st.header("🚚 Delivery Time Prediction")

    st.write("Enter delivery details below.")

    distance = st.number_input(
        "Delivery Distance (KM)",
        min_value=0.1,
        max_value=100.0,
        value=5.0
    )

    area = st.selectbox(
        "Area",
        ["Urban", "Rural"]
    )

    weather = st.selectbox(
        "Weather",
        ["Clear", "Cloudy", "Foggy", "Rainy"]
    )

    parcel_size = st.selectbox(
        "Parcel Size",
        ["Small", "Medium", "Large"]
    )

    # Show suitable vehicles for the selected parcel size
    if parcel_size == "Large":
        vehicle_options = ["Tempo"]
    elif parcel_size == "Medium":
        vehicle_options = ["Bike", "Scooter"]
    else:
        vehicle_options = ["Bike", "Scooter"]

    vehicle_type = st.selectbox(
        "Vehicle Type",
        vehicle_options
    )

    preparation = st.number_input(
        "Preparation Time (Minutes)",
        min_value=1,
        max_value=120,
        value=15
    )

    if st.button("Predict Delivery Time"):

        new_data = pd.DataFrame({
            "Distance_km": [distance],
            "Area": [area],
            "Weather": [weather],
            "Parcel_Size": [parcel_size],
            "Vehicle_Type": [vehicle_type],
            "Preparation_Time_min": [preparation]
        })

        new_data = pd.get_dummies(
            new_data,
            columns=["Area", "Weather", "Parcel_Size", "Vehicle_Type"],
            dtype=int
        )

        new_data = new_data.reindex(
            columns=feature_columns,
            fill_value=0
        )

        result = model.predict(new_data)[0]
        result = max(0, result)

        st.success(
            f"Estimated Delivery Time: {result:.2f} Minutes"
        )

        if result <= 30:
            st.info("Delivery Status: Fast")

        elif result <= 60:
            st.warning("Delivery Status: Normal")

        else:
            st.error("Delivery Status: Slow")
