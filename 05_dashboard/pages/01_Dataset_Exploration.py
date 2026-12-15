import streamlit as st

st.set_page_config(
    page_title="Dataset Exploration",
    layout="wide"
)

st.title("Dataset Exploration")

st.markdown("""
Explore the World Values Survey dataset,
predictor distributions and initial statistical analysis.
""")

country = st.selectbox(
    "Select country",
    [
        "All Countries",
        "Canada",
        "Germany",
        "Malaysia",
        "Kenya",
        "Ethiopia",
        "Zimbabwe"
    ]
)

tabs = st.tabs([
    "Dataset Overview",
    "Distributions",
    "Missing Values",
    "Correlation",
    "Mutual Information",
    "Chi-Square"
])

for tab in tabs:
    with tab:
        st.info(
            "Visualisations will be available once "
            "the exploration results are integrated."
        )