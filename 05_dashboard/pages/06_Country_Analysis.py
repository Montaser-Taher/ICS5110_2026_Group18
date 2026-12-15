
import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path
from styles import apply_styles


st.set_page_config(
    page_title="Country Analysis",
    layout="wide"
)

apply_styles()

ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = ROOT / "03_code" / "results"

st.title("Country Analysis")

st.write(
    "Exploring differences in government confidence "
    "and model performance across the selected countries."
)

countries = [
    "Canada",
    "Germany",
    "Malaysia",
    "Kenya",
    "Ethiopia",
    "Zimbabwe"
]

col1, col2 = st.columns(2)

with col1:

    country = st.selectbox(
        "Select country",
        ["All Countries"] + countries
    )

with col2:

    metric = st.selectbox(
        "Evaluation metric",
        [
            "macro_f1",
            "accuracy",
            "roc_auc",
            "balanced_accuracy"
        ]
    )

st.subheader(country)

tab1, tab2, tab3 = st.tabs([
    "Country Overview",
    "Model Performance",
    "Financial vs Corruption"
])

with tab1:

    col1, col2, col3 = st.columns(3)

    col1.metric("Respondents", "Pending")
    col2.metric("High Confidence", "Pending")
    col3.metric("Low Confidence", "Pending")

    st.info("Country statistics will be integrated here.")

with tab2:

    path = RESULTS_DIR / "country_metrics.csv"

    if path.exists():

        df = pd.read_csv(path)

        if country != "All Countries":
            df = df[df["country"] == country]

        if df.empty:

            st.info("No results available for this selection.")

        else:

            fig = px.bar(
                df,
                x="country",
                y=metric,
                color="model",
                barmode="group",
                template="plotly_dark"
            )

            fig.update_yaxes(range=[0, 1])

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                df,
                hide_index=True,
                use_container_width=True
            )

    else:
        st.info("Country-level evaluation is pending.")

with tab3:

    st.info(
        "Financial and corruption-related predictors "
        "will be compared separately for each country."
    )
