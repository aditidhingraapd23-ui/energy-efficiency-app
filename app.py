import streamlit as st
import pickle
import numpy as np

# Load the model
with open("energy_model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Energy Efficiency Predictor", page_icon="🏠", layout="centered")
st.title("🏠 Energy Efficiency Predictor")
st.markdown("Enter building design parameters to estimate **Heating and Cooling Loads**.")

relative_compactness = st.number_input("Relative Compactness", value=0.90, step=0.01,
    help="Higher = more compact shape (less surface exposure).")
surface_area = st.number_input("Surface Area (m²)", value=550.0, step=10.0,
    help="Total external surface area of the building in square meters.")
wall_area = st.number_input("Wall Area (m²)", value=300.0, step=10.0,
    help="Sum of all wall areas; larger walls increase heat exchange.")
roof_area = st.number_input("Roof Area (m²)", value=120.0, step=5.0,
    help="Roof area affects solar gain and insulation.")
overall_height = st.number_input("Overall Height (m)", value=7.0, step=0.5,
    help="Total height; higher height = more air volume to condition.")
orientation = st.selectbox("Orientation", [1,2,3,4,5],
    help="1=North, 2=East, 3=South, 4=West, 5=Mixed.")
glazing_area = st.number_input("Glazing Area (ratio)", value=0.10, step=0.05,
    help="Window-to-wall ratio; higher = more glass area.")
glazing_area_distribution = st.selectbox("Glazing Area Distribution", [0,1,2,3,4,5],
    help="0=None, 1=North, 2=East, 3=South, 4=West, 5=Uniform.")

if st.button("🔮 Predict Heating & Cooling Load"):
    X = np.array([[relative_compactness, surface_area, wall_area, roof_area,
                   overall_height, orientation, glazing_area, glazing_area_distribution]])
    pred = model.predict(X)
    heating, cooling = pred[0][0], pred[0][1]
    st.success(f"🔥 Predicted Heating Load: {heating:.2f}")
    st.success(f"❄️ Predicted Cooling Load: {cooling:.2f}")
