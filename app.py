import streamlit as st
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("phone_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Page Settings
st.set_page_config(
    page_title="Smart Phone Recommendation System",
    page_icon="📱",
    layout="centered"
)

# Title
st.title("📱 Smart Phone Recommendation System")
st.write("Select your requirements and get a recommended phone category.")

# Budget
budget = st.selectbox(
    "Budget (₹)",
    [10000, 15000, 20000, 25000, 30000, 40000, 50000, 60000, 80000, 100000]
)

# RAM
ram = st.selectbox(
    "RAM (GB)",
    [4, 6, 8, 12, 16]
)

# Storage
storage = st.selectbox(
    "Storage (GB)",
    [64, 128, 256, 512]
)

# Battery
battery = st.selectbox(
    "Battery Capacity (mAh)",
    [4000, 4500, 5000, 5500, 6000, 6500, 7000]
)

# Camera
camera = st.selectbox(
    "Camera (MP)",
    [12, 16, 32, 48, 50, 64, 108, 200]
)

# Predict Button
if st.button("Recommend Phone"):

    data = np.array([
        [budget, ram, storage, battery, camera]
    ])

    data = scaler.transform(data)

    prediction = model.predict(data)[0]

    # Manual Category Mapping
    label_map = {
        0: "💰 Budget Phone",
        1: "🎮 Gaming Phone",
        2: "📸 Camera Phone",
        3: "👑 Premium Phone",
        4: "💼 Business Phone"
    }

    category = label_map.get(
        int(prediction),
        "Unknown Category"
    )

    st.success(
        f"Recommended Category: {category}"
    )