
import streamlit as st
from pathlib import Path
from styles import apply_styles


st.set_page_config(
    page_title="Live Prediction",
    layout="wide"
)

apply_styles()

ROOT = Path(__file__).resolve().parents[2]
MODELS_DIR = ROOT / "03_code" / "models"

st.title("Live Prediction")

st.write(
    "Explore how different survey responses could "
    "influence predictions from the five models."
)

st.info(
    "This interface is a prototype. Predictions will "
    "be enabled after the models and all required "
    "predictors have been integrated."
)

with st.form("prediction_form"):

    st.subheader("Demographic Information")

    col1, col2 = st.columns(2)

    with col1:

        country = st.selectbox(
            "Country",
            [
                "Canada",
                "Germany",
                "Malaysia",
                "Kenya",
                "Ethiopia",
                "Zimbabwe"
            ]
        )

    with col2:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=30
        )

    st.subheader("Financial Circumstances")

    financial_satisfaction = st.slider(
        "Financial satisfaction",
        min_value=1,
        max_value=10,
        value=5
    )

    income_level = st.slider(
        "Income level",
        min_value=1,
        max_value=10,
        value=5
    )

    st.subheader("Perceived Corruption")

    corruption = st.slider(
        "Perceived national corruption",
        min_value=1,
        max_value=10,
        value=5
    )

    submitted = st.form_submit_button(
        "Compare Predictions",
        use_container_width=True,
        disabled=True
    )

st.subheader("Model Predictions")

models = [
    "MLP",
    "Logistic Regression",
    "Gradient Boosting",
    "SVM",
    "Random Forest"
]

columns = st.columns(5)

for column, model in zip(columns, models):

    with column:

        st.metric(
            model,
            "N/A"
        )

st.caption(
    "The prediction results will represent the estimated "
    "probability of low confidence in government."
)
