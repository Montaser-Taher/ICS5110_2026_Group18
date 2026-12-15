
import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path
from styles import apply_styles


st.set_page_config(
    page_title="Feature Importance",
    layout="wide"
)

apply_styles()

ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = ROOT / "03_code" / "results"

st.title("Feature Importance")

st.write(
    "Investigating which predictors provide the most "
    "useful information when predicting government confidence."
)

col1, col2 = st.columns(2)

with col1:

    model = st.selectbox(
        "Select model",
        [
            "MLP",
            "Logistic Regression",
            "Gradient Boosting",
            "SVM",
            "Random Forest"
        ]
    )

with col2:

    method = st.selectbox(
        "Explanation method",
        [
            "Permutation Importance",
            "SHAP"
        ]
    )

tab1, tab2, tab3 = st.tabs([
    "Global Importance",
    "Feature Groups",
    "Method Explanation"
])

with tab1:

    st.subheader("Predictor Ranking")

    path = RESULTS_DIR / "feature_importance.csv"

    if path.exists() and method == "Permutation Importance":

        df = pd.read_csv(path)

        selected = df[df["model"] == model]
        selected = selected.sort_values("importance")

        if selected.empty:
            st.info("No results available for this model.")

        else:

            fig = px.bar(
                selected,
                x="importance",
                y="feature",
                orientation="h",
                color="group",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:
        st.info("Feature importance results are not available yet.")

with tab2:

    st.subheader("Predictor Groups")

    col1, col2, col3 = st.columns(3)

    col1.metric("Financial", "Pending")
    col2.metric("Corruption", "Pending")
    col3.metric("Controls", "Pending")

    st.info("Group-level analysis will be added after evaluation.")

with tab3:

    st.subheader("Permutation Importance")

    st.write(
        "Measures how much model performance decreases "
        "when the values of a predictor are shuffled."
    )

    st.subheader("SHAP")

    st.write(
        "Explains how individual predictors contribute "
        "to a model's predictions."
    )
