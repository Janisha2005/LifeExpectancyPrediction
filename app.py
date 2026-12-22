import streamlit as st
import joblib
import numpy as np
import pandas as pd
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent / "ridge_model.pkl"

@st.cache_resource
def load_model():
    if not MODEL_PATH.is_file():
        st.error(f"Model artifact not found: {MODEL_PATH.name}. Add the trained model file to the project directory.")
        st.stop()
    try:
        return joblib.load(MODEL_PATH)
    except Exception as exc:
        st.error(f"Could not load the trained model ({type(exc).__name__}). Check the artifact and scikit-learn/joblib versions.")
        st.stop()

st.set_page_config(
    page_title="Life Expectancy Predictor",
    layout="centered"
)

model = load_model()

st.title("Life Expectancy Prediction App")
st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("https://i.pinimg.com/1200x/d1/70/80/d17080dd1da89e40520bbda63039daaf.jpg");
            background-size: cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
st.markdown(
    "Predict **country-level life expectancy** using health and economic indicators."
)

st.divider()

st.subheader("Enter Health & Economic Indicators")

adult_mortality = st.number_input("Adult Mortality", 0.0, 1000.0, 150.0)
infant_deaths = st.number_input("Infant Deaths", 0.0, 1000.0, 20.0)
alcohol = st.slider("Alcohol Consumption", 0.0, 20.0, 5.0)
percentage_expenditure = st.number_input("Percentage Expenditure", 0.0, 10000.0, 500.0)
hepatitis_b = st.slider("Hepatitis B Immunization (%)", 0, 100, 80)
measles = st.number_input("Measles Cases", 0.0, 100000.0, 1000.0)
bmi = st.slider("Average BMI", 10.0, 50.0, 25.0)
under_five_deaths = st.number_input("Under-Five Deaths", 0.0, 1000.0, 30.0)
polio = st.slider("Polio Immunization (%)", 0, 100, 85)
total_expenditure = st.slider("Total Health Expenditure (%)", 0.0, 20.0, 7.0)
diphtheria = st.slider("Diphtheria Immunization (%)", 0, 100, 85)
thinness_1_19 = st.slider("Thinness (Age 1–19 years)",0.0, 30.0, 5.0)
hiv_aids = st.number_input("HIV/AIDS", 0.0, 50.0, 1.0)
gdp = st.number_input("GDP per capita", 0.0, 100000.0, 5000.0)
income_comp = st.slider("Income Composition of Resources", 0.0, 1.0, 0.7)
schooling = st.slider("Schooling (years)", 0.0, 20.0, 12.0)
status = st.selectbox("Country Status",["Developed", "Developing"])

if st.button("Predict Life Expectancy"):
    input_data = pd.DataFrame([{
        "Adult Mortality": adult_mortality,
        "infant deaths": infant_deaths,
        "Alcohol": alcohol,
        "percentage expenditure": percentage_expenditure,
        "Hepatitis B": hepatitis_b,
        "Measles": measles,
        "BMI": bmi,
        "under-five deaths": under_five_deaths,
        "Polio": polio,
        "Total expenditure": total_expenditure,
        "Diphtheria": diphtheria,
        "HIV/AIDS": hiv_aids,
        "GDP": gdp,
        "Income composition of resources": income_comp,
        "Schooling": schooling,
        "Status": status,
        "thinness  1-19 years": thinness_1_19
    }])


    try:
        prediction = float(model.predict(input_data)[0])
    except Exception as exc:
        st.error(f"Prediction failed ({type(exc).__name__}). Verify that the model was trained with the same feature schema.")
        st.stop()

    if not np.isfinite(prediction):
        st.error("The model returned a non-finite prediction. Check the input values and trained model.")
        st.stop()

    st.success(f"Predicted Life Expectancy: **{prediction:.2f} years**")

    st.caption(
        "Disclaimer: This prediction is based on macro-level data and should not be used for individual medical decisions."
    )

