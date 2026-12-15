import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Model Comparison",
    layout="wide"
)

st.title("Model Performance Comparison")

st.write(
    "Comparing all five techniques using "
    "the same experimental framework."
)

models = [
    "MLP",
    "Logistic Regression",
    "Gradient Boosting",
    "SVM",
    "Random Forest"
]

metrics = [
    "Accuracy",
    "Balanced Accuracy",
    "Precision",
    "Recall",
    "F1",
    "Macro F1",
    "ROC-AUC",
    "Average Precision"
]

selected_metric = st.selectbox(
    "Evaluation metric",
    metrics
)

df = pd.DataFrame({
    "Model": models,
    **{metric: [None] * 5 for metric in metrics}
})

st.dataframe(
    df,
    hide_index=True,
    use_container_width=True
)

st.info(
    f"{selected_metric} comparison will be "
    "available after model evaluation."
)