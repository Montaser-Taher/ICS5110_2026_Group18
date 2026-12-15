
import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path
from styles import apply_styles


st.set_page_config(
    page_title="Financial vs Corruption",
    layout="wide"
)

apply_styles()

ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = ROOT / "03_code" / "results"

st.title("Financial vs Corruption")

st.write(
    "Comparing the predictive power of financial "
    "circumstances and perceived corruption."
)

st.subheader("Research Question")

st.write(
    "Which group of predictors provides greater "
    "predictive power when predicting confidence "
    "in government?"
)

col1, col2, col3 = st.columns(3)

col1.metric("ML Techniques", 5)
col2.metric("Feature Sets", 7)
col3.metric("Planned Configurations", 35)

st.subheader("Experimental Design")

experiments = pd.DataFrame({
    "Experiment": [
        "E1", "E2", "E3", "E4",
        "E5", "E6", "E7"
    ],
    "Feature Set": [
        "Controls only",
        "Financial only",
        "Corruption only",
        "Financial + Corruption",
        "Financial + Controls",
        "Corruption + Controls",
        "All predictors"
    ]
})

st.dataframe(
    experiments,
    hide_index=True,
    use_container_width=True
)

st.subheader("Predictive Performance")

metric = st.selectbox(
    "Evaluation metric",
    [
        "macro_f1",
        "roc_auc",
        "balanced_accuracy",
        "accuracy"
    ]
)

path = RESULTS_DIR / "ablation_results.csv"

if path.exists():

    df = pd.read_csv(path)

    fig = px.bar(
        df,
        x="model",
        y=metric,
        color="feature_set",
        barmode="group",
        template="plotly_dark"
    )

    fig.update_yaxes(range=[0, 1])

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "The comparison will be available once "
        "the feature-group experiments are completed."
    )

st.subheader("Research Findings")

st.write(
    "The findings will be discussed after comparing "
    "the results across all five techniques."
)
