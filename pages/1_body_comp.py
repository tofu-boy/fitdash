import streamlit as st
from utils import data_handler


body_df = data_handler.load_body_metrics_as_dataframe()

st.set_page_config(page_title="Body Metrics", page_icon="📈")

st.table(body_df)

st.number_input("Enter your weight in kg:", key="weight_kg")
st.number_input("Enter your bicep measurement in inches:", key="bicep_inches")
st.number_input("Enter your chest measurement in inches:", key="chest_inches")
st.number_input("Enter your quad measurement in inches:", key="quad_inches")
st.number_input("Enter your stomach caliper measurement in mm:", key="stomach_caliper_mm")
st.number_input("Enter your hip caliper measurement in mm:", key="hip_caliper_mm")

if st.button("Add Body Metrics"):
    weight_kg = st.session_state.weight_kg
    if weight_kg == 0:
        weight_kg = None
    bicep_inches = st.session_state.bicep_inches
    if bicep_inches == 0:
        bicep_inches = None
    chest_inches = st.session_state.chest_inches
    if chest_inches == 0:
        chest_inches = None
    quad_inches = st.session_state.quad_inches
    if quad_inches == 0:
        quad_inches = None
    stomach_caliper_mm = st.session_state.stomach_caliper_mm
    if stomach_caliper_mm == 0:
        stomach_caliper_mm = None
    hip_caliper_mm = st.session_state.hip_caliper_mm
    if hip_caliper_mm == 0:
        hip_caliper_mm = None

    data_handler.add_body_metrics(
        weight_kg=weight_kg,
        bicep_inches=bicep_inches,
        chest_inches=chest_inches,
        quad_inches=quad_inches,
        stomach_caliper_mm=stomach_caliper_mm,
        hip_caliper_mm=hip_caliper_mm
    )

    st.success("Body metrics added successfully!")
    st.rerun()  # Refresh the page to show the updated table