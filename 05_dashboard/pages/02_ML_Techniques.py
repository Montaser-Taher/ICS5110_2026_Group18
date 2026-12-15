import streamlit as st

st.set_page_config(
    page_title="ML Techniques",
    layout="wide"
)

st.title("Machine Learning Techniques")

model = st.selectbox(
    "Select machine learning technique",
    [
        "Multilayer Perceptron",
        "Logistic Regression",
        "Gradient Boosting",
        "Support Vector Machine",
        "Random Forest"
    ]
)

st.header(model)

tabs = st.tabs([
    "Overview",
    "Architecture",
    "Hyperparameters",
    "Performance",
    "Confusion Matrix",
    "ROC & PR Curves"
])

for tab in tabs:
    with tab:
        st.info("Awaiting model implementation and results.")