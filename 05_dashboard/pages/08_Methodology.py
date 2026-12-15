
import streamlit as st
import pandas as pd

from pathlib import Path
from styles import apply_styles


st.set_page_config(
    page_title="Research Methodology",
    layout="wide"
)

apply_styles()

DASHBOARD_DIR = Path(__file__).resolve().parents[1]

st.title("Research Methodology")

st.write(
    "An overview of the experimental framework "
    "used throughout the project."
)

st.header("System Architecture")

architecture = DASHBOARD_DIR / "assets" / "architecture.png"

if architecture.exists():

    st.image(
        str(architecture),
        use_container_width=True
    )

else:

    st.info("The system architecture diagram will appear here.")

st.header("Experimental Pipeline")

st.markdown("""
1. Data collection and country selection.
2. Initial data quality checks.
3. Shared stratified train/test split.
4. Training-set feature selection and preprocessing.
5. Model development and hyperparameter tuning.
6. Final evaluation on the held-out test set.
7. Feature importance and country-level analysis.
8. Dashboard integration and deployment.
""")

st.header("Data Preparation")

with st.expander("Target Variable"):

    st.write("Q71 - Confidence in Government")

    st.markdown("""
    - Responses 1 and 2: High confidence (Class 0).
    - Responses 3 and 4: Low confidence (Class 1).
    - Invalid responses are excluded.
    """)

with st.expander("Feature Selection"):

    st.markdown("""
    - Missing-value analysis
    - Variance and response variation
    - Spearman correlation
    - Chi-square association tests
    - Mutual Information
    - Redundancy analysis
    - Country-level data quality checks
    """)

with st.expander("Train and Test Split"):

    st.markdown("""
    - Training set: 80%
    - Testing set: 20%
    - Random state: 42
    - Stratification: Country and target class
    - Hyperparameter tuning using training data only
    """)

st.header("Evaluation Framework")

metrics = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Balanced Accuracy",
        "Precision",
        "Recall",
        "F1-score",
        "Macro F1",
        "ROC-AUC",
        "Average Precision"
    ],
    "Purpose": [
        "Overall prediction correctness",
        "Average recall across both classes",
        "Correct positive predictions",
        "Identification of actual positive cases",
        "Balance between precision and recall",
        "Equal treatment of both classes",
        "Class discrimination ability",
        "Precision-recall performance"
    ]
})

st.dataframe(
    metrics,
    hide_index=True,
    use_container_width=True
)

st.header("Group Members")

team = pd.DataFrame({
    "Member": [
        "Elmuntserbalah Taher",
        "Elisa Spiteri",
        "Natalya Stivala",
        "Liam Jake Vella",
        "Maya Bonnici"
    ],
    "Technique": [
        "Multilayer Perceptron",
        "Logistic Regression",
        "Gradient Boosting",
        "Support Vector Machine",
        "Random Forest"
    ]
})

st.dataframe(
    team,
    hide_index=True,
    use_container_width=True
)

st.caption(
    "ICS5110 | Group 18 | University of Malta | 2026/27"
)
