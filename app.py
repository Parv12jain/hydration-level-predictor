import streamlit as st
import numpy as np
import pickle

# ---------------- LOAD MODEL ----------------
with open("model_new.pkl", "rb") as f:
    model = pickle.load(f)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Hydration Level Analyzer",
    page_icon="💧",
    layout="wide"
)

# ---------------- LABEL MAP (VERY IMPORTANT FIX) ----------------
# CHANGE labels if your notebook used different encoding
hydration_map = {
    0: "Excellent",
    1: "Normal",
    2: "Low"
}

# ---------------- TITLE ----------------
st.markdown(
    "<h1 style='text-align:center;'>💧 Hydration Level Analyzer</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center;'>AI-powered hydration prediction dashboard</p>",
    unsafe_allow_html=True
)

st.divider()

# ---------------- SIDEBAR INPUTS ----------------
st.sidebar.header("🧍 User Information")

age = st.sidebar.slider("Age", 10, 80, 25)
weight = st.sidebar.slider("Weight (kg)", 30, 150, 65)
height = st.sidebar.slider("Height (cm)", 120, 220, 170)
water_intake = st.sidebar.slider("Daily Water Intake (Liters)", 0.5, 6.0, 2.5)

activity_level = st.sidebar.selectbox(
    "Physical Activity Level",
    ["Low", "Medium", "High"]
)

weather = st.sidebar.selectbox(
    "Weather Condition",
    ["Cold", "Moderate", "Hot"]
)

# ---------------- ENCODING (MUST MATCH TRAINING) ----------------
activity_map = {"Low": 0, "Medium": 1, "High": 2}
weather_map = {"Cold": 0, "Moderate": 1, "Hot": 2}

activity_encoded = activity_map[activity_level]
weather_encoded = weather_map[weather]

# ---------------- DASHBOARD METRICS ----------------
col1, col2, col3 = st.columns(3)

col1.metric("💧 Water Intake", f"{water_intake} L")
col2.metric("🏃 Activity Level", activity_level)
col3.metric("🌡 Weather", weather)

st.divider()

# ---------------- PREDICTION ----------------
input_data = np.array([[ 
    age,
    weight,
    height,
    water_intake,
    activity_encoded,
    weather_encoded
]])

if st.button("🔍 Analyze Hydration Level", use_container_width=True):

    # RAW MODEL OUTPUT
    prediction_num = model.predict(input_data)[0]

    # DECODE OUTPUT (MAIN FIX)
    prediction = hydration_map.get(prediction_num, "Unknown")

    st.success(f"### ✅ Predicted Hydration Level: **{prediction}**")

    # ---------------- MESSAGE LOGIC ----------------
    if prediction == "Low":
        st.warning("⚠️ You should increase your water intake.")
    elif prediction == "Normal":
        st.info("👍 Your hydration level is healthy.")
    elif prediction == "Excellent":
        st.success("🎯 Excellent hydration! Keep it up.")
    else:
        st.error("❌ Prediction error. Please check model encoding.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center;'>Built with ❤️ using Machine Learning & Streamlit</p>",
    unsafe_allow_html=True
)
