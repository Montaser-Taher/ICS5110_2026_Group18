
import streamlit as st
from pathlib import Path
import pandas as pd
import plotly.express as px


# Set up the dashboard
st.set_page_config(
    page_title="WVS Analytics | Group 18",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Project paths and repository
ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "03_code" / "results"
MODELS_DIR = ROOT / "03_code" / "models"

GITHUB_URL = "https://github.com/Montaser-Taher/ICS5110_2026_Group18"
WVS_URL = "https://www.worldvaluessurvey.org/WVSDocumentationWV7.jsp"

# Styling for the homepage
st.markdown("""
<style>

.block-container {
    padding-top: 5.5rem !important;
    padding-bottom: 2rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background-color: #111A2B;
    border-right: 1px solid #29364A;
}

.brand-container {
    display: flex;
    align-items: center;
    gap: 14px;
}

.brand-logo {
    background: linear-gradient(135deg, #6366F1, #8B5CF6);
    color: white;
    width: 50px;
    height: 50px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28px;
    font-weight: 800;
}

.brand-name {
    font-size: 23px;
    font-weight: 700;
    color: #F1F5F9;
}

.brand-subtitle {
    font-size: 13px;
    color: #94A3B8;
}

.project-label {
    color: #818CF8;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1.2px;
    margin-bottom: 12px;
}

.hero-title {
    font-size: clamp(30px, 4vw, 46px);
    font-weight: 750;
    letter-spacing: -1.5px;
    color: #F1F5F9;
    margin-bottom: 8px;
}

.hero-subtitle {
    font-size: 17px;
    color: #94A3B8;
    line-height: 1.6;
    margin-bottom: 24px;
}

.github-link {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 11px 18px;
    border: 1px solid #334155;
    border-radius: 9px;
    background-color: #172033;
    color: #F1F5F9 !important;
    text-decoration: none !important;
    font-size: 14px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.github-link:hover {
    background-color: #263449;
    border-color: #818CF8;
}

.model-card {
    background-color: #172033;
    border: 1px solid #29364A;
    border-radius: 12px;
    padding: 22px;
    min-height: 235px;
    margin-bottom: 15px;
    display: flex;
    flex-direction: column;
    transition: transform 0.2s ease,
                border-color 0.2s ease;
}

.model-card:hover {
    transform: translateY(-4px);
    border-color: #818CF8;
}

.model-name {
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 6px;
}

.member-name {
    color: #94A3B8;
    font-size: 13px;
    margin-bottom: 16px;
}

.model-description {
    font-size: 14px;
    color: #CBD5E1;
    line-height: 1.7;
    flex: 1;
}

.model-status {
    color: #94A3B8;
    font-size: 12px;
    border-top: 1px solid #29364A;
    padding-top: 12px;
    margin-top: 18px;
}

div[data-testid="stMetric"] {
    background-color: #172033;
    border: 1px solid #29364A;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] p {
    color: #94A3B8 !important;
}

[data-testid="stMetricValue"] {
    color: #F1F5F9 !important;
    font-weight: 700;
}

.research-question {
    background-color: #172033;
    border: 1px solid #29364A;
    border-left: 4px solid #818CF8;
    border-radius: 10px;
    padding: 24px;
    margin-bottom: 20px;
}

.question-label {
    color: #818CF8;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.question-text {
    color: #F1F5F9;
    font-size: 19px;
    font-weight: 500;
    line-height: 1.6;
}

.roadmap-card {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 18px;
    background-color: #172033;
    border: 1px solid #29364A;
    border-radius: 10px;
    padding: 18px 22px;
    margin-bottom: 10px;
    transition: background-color 0.2s ease;
}

.roadmap-card:hover {
    background-color: #202B40;
}

.roadmap-number {
    font-size: 24px;
    font-weight: 700;
    color: #64748B;
    min-width: 35px;
}

.roadmap-content {
    flex: 1;
    min-width: 180px;
}

.roadmap-title {
    font-size: 16px;
    font-weight: 600;
    color: #F1F5F9;
    margin-bottom: 4px;
}

.roadmap-description {
    font-size: 13px;
    color: #94A3B8;
    line-height: 1.5;
}

.roadmap-status {
    font-size: 12px;
    font-weight: 600;
    background-color: #0B1120;
    padding: 7px 12px;
    border-radius: 6px;
}

.dashboard-footer {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 25px;
    padding: 20px 0;
}

.footer-title {
    font-size: 21px;
    font-weight: 700;
    color: #F1F5F9;
    margin-bottom: 10px;
}

.footer-text {
    font-size: 13px;
    color: #94A3B8;
    line-height: 1.8;
}

.footer-bottom {
    border-top: 1px solid #29364A;
    padding-top: 20px;
    margin-top: 10px;
    text-align: center;
    color: #94A3B8;
    font-size: 12px;
}

hr {
    margin-top: 1.5rem !important;
    margin-bottom: 1.5rem !important;
    border-color: #29364A !important;
}

</style>
""", unsafe_allow_html=True)


# Techniques and the group member responsible for each one
MODELS = [
    {
        "name": "Multilayer Perceptron",
        "short": "MLP",
        "member": "Elmuntserbalah Taher",
        "color": "#A78BFA",
        "file": "mlp.joblib",
        "description": (
            "A neural network that can learn complex relationships "
            "between financial circumstances, perceived corruption "
            "and confidence in government."
        )
    },
    {
        "name": "Logistic Regression",
        "short": "LR",
        "member": "Elisa Spiteri",
        "color": "#60A5FA",
        "file": "logistic_regression.joblib",
        "description": (
            "A simple and interpretable classification model used "
            "as a baseline to compare against more complex techniques."
        )
    },
    {
        "name": "Gradient Boosting",
        "short": "GB",
        "member": "Natalya Stivala",
        "color": "#34D399",
        "file": "gradient_boosting.joblib",
        "description": (
            "Builds decision trees sequentially, with each new tree "
            "learning to correct errors made by the previous trees."
        )
    },
    {
        "name": "Support Vector Machine",
        "short": "SVM",
        "member": "Liam Jake Vella",
        "color": "#F59E0B",
        "file": "svm.joblib",
        "description": (
            "Finds a decision boundary that separates respondents "
            "with high and low confidence in government."
        )
    },
    {
        "name": "Random Forest",
        "short": "RF",
        "member": "Maya Bonnici",
        "color": "#FB7185",
        "file": "random_forest.joblib",
        "description": (
            "Combines predictions from multiple decision trees "
            "to improve prediction stability and capture complex "
            "relationships between predictors."
        )
    }
]


# Countries included in our study
COUNTRIES = {
    "Canada": "CAN",
    "Germany": "DEU",
    "Malaysia": "MYS",
    "Kenya": "KEN",
    "Ethiopia": "ETH",
    "Zimbabwe": "ZWE"
}


# Check which trained model files are available
available_models = sum(
    (MODELS_DIR / model["file"]).exists()
    for model in MODELS
)


# GitHub logo used in the header and footer
github_logo = (
    '<img src="https://cdn.simpleicons.org/github/F1F5F9" '
    'width="21" height="21" alt="GitHub">'
)

github_button = (
    f'<a class="github-link" href="{GITHUB_URL}" '
    f'target="_blank" rel="noopener noreferrer">'
    f'{github_logo} GitHub Repository</a>'
)


# Sidebar information
with st.sidebar:

    st.title("WVS Analytics")
    st.caption("ICS5110 | Group 18")

    st.divider()

    st.markdown("**Research Project**")
    st.write("Applied Machine Learning")
    st.write("University of Malta")

    st.divider()

    st.markdown("**Dataset**")
    st.write("World Values Survey")
    st.caption("Wave 7 (2017–2022)")

    st.divider()

    st.markdown("**Model Availability**")

    st.progress(
        available_models / len(MODELS),
        text=f"{available_models} of {len(MODELS)} models available"
    )

    st.divider()

    st.link_button(
        "GitHub Repository",
        GITHUB_URL,
        use_container_width=True
    )

    st.caption("Academic Year 2026/27")



# Header with project branding
left, right = st.columns([4, 1.5])

with left:

    brand = (
        '<div class="brand-container">'

        f'<a href="{WVS_URL}" '
        'target="_blank" rel="noopener noreferrer" '
        'class="brand-link" '
        'title="Visit the World Values Survey dataset">'

        '<div class="brand-logo">W</div>'
        '</a>'

        '<div>'
        '<div class="brand-name">WVS Analytics</div>'
        '<div class="brand-subtitle">'
        'University of Malta | Group 18'
        '</div>'
        '</div>'

        '</div>'
    )

    st.markdown(brand, unsafe_allow_html=True)

with right:

    st.markdown(
        github_button,
        unsafe_allow_html=True
    )

st.divider()





# Main introduction
st.markdown(
    '<div class="project-label">'
    'ICS5110 / APPLIED MACHINE LEARNING / 2026-27'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">Government Confidence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">'
    'Investigating financial circumstances and perceived '
    'corruption using machine learning.'
    '</div>',
    unsafe_allow_html=True
)


# Main project statistics
col1, col2, col3, col4 = st.columns(4)

col1.metric("ML Techniques", len(MODELS))
col2.metric("Countries", len(COUNTRIES))
col3.metric("Selected Predictors", 15)
col4.metric("Train / Test Split", "80 / 20")

st.caption(
    "World Values Survey | Wave 7 | Binary Classification"
)

st.divider()


# Research question and objectives
st.header("Research Overview")

question = (
    '<div class="research-question">'
    '<div class="question-label">RESEARCH QUESTION</div>'
    '<div class="question-text">'
    'To what extent do financial circumstances and perceived '
    'corruption predict public confidence in government, '
    'and which factor group provides greater predictive power?'
    '</div>'
    '</div>'
)

st.markdown(question, unsafe_allow_html=True)

st.write(
    "We also want to investigate whether these relationships "
    "differ between countries with different economic backgrounds."
)

left, right = st.columns(2)

with left:

    st.subheader("Research Objectives")

    st.markdown("""
- Compare the performance of five machine learning techniques.
- Investigate financial and corruption-related predictors.
- Identify which predictors provide the most useful information.
- Evaluate model performance across different countries.
- Explore differences between economic backgrounds.
""")

with right:

    st.subheader("Classification Task")

    with st.container(border=True):

        st.caption("Target variable: Q71")

        st.markdown("**Class 0 — High confidence**")
        st.caption("Original survey responses: 1 and 2")

        st.divider()

        st.markdown("**Class 1 — Low confidence**")
        st.caption("Original survey responses: 3 and 4")

st.divider()


# Display the five machine learning techniques
st.header("Machine Learning Techniques")

st.caption(
    "Five different approaches to the same "
    "supervised classification problem."
)

columns = st.columns(3)

for index, model in enumerate(MODELS):

    model_exists = (MODELS_DIR / model["file"]).exists()

    if model_exists:
        status = "Model artifact available"
        status_colour = "#34D399"
    else:
        status = "Awaiting training results"
        status_colour = "#94A3B8"

    with columns[index % 3]:

        card = (
            f'<div class="model-card" '
            f'style="border-top: 3px solid {model["color"]};">'

            f'<div class="model-name" '
            f'style="color: {model["color"]};">'
            f'{model["name"]}</div>'

            f'<div class="member-name">'
            f'{model["member"]}</div>'

            f'<div class="model-description">'
            f'{model["description"]}</div>'

            f'<div class="model-status" '
            f'style="color: {status_colour};">'
            f'{status}</div>'

            '</div>'
        )

        st.markdown(card, unsafe_allow_html=True)


# Add a summary card in the remaining column
with columns[2]:

    summary_card = (
        '<div class="model-card" '
        'style="border-top: 3px solid #818CF8;">'

        '<div class="model-name" style="color: #818CF8;">'
        'Experimental Framework</div>'

        '<div class="member-name">Shared methodology</div>'

        '<div class="model-description">'
        'All five techniques will use the same dataset, '
        'train/test split and evaluation metrics to ensure '
        'a fair comparison.'
        '</div>'

        '<div class="model-status">'
        'Comparative evaluation planned'
        '</div>'

        '</div>'
    )

    st.markdown(
        summary_card,
        unsafe_allow_html=True
    )

st.divider()


# Show the geographical coverage of our study
st.header("Selected Countries")

st.caption(
    "Six countries selected to represent "
    "different economic backgrounds."
)

country_data = pd.DataFrame({
    "Country": list(COUNTRIES.keys()),
    "ISO": list(COUNTRIES.values()),
    "Included": ["Selected country"] * len(COUNTRIES)
})

fig = px.choropleth(
    country_data,
    locations="ISO",
    color="Included",
    hover_name="Country",
    hover_data={
        "ISO": False,
        "Included": False
    },
    projection="natural earth",
    color_discrete_sequence=["#818CF8"]
)

fig.update_geos(
    showframe=False,
    showcoastlines=True,
    coastlinecolor="#475569",
    showland=True,
    landcolor="#263449",
    showcountries=True,
    countrycolor="#475569",
    showocean=True,
    oceancolor="#0B1120",
    bgcolor="#0B1120"
)

fig.update_layout(
    paper_bgcolor="#0B1120",
    plot_bgcolor="#0B1120",
    font_color="#F1F5F9",
    margin=dict(l=0, r=0, t=0, b=0),
    height=420,
    showlegend=False
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={"displaylogo": False}
)

# Display country names below the map
columns = st.columns(3)

for index, country in enumerate(COUNTRIES):

    with columns[index % 3]:

        with st.container(border=True):
            st.markdown(f"**{country}**")

st.divider()


# Track the different stages of the research
st.header("Research Development Roadmap")

st.caption(
    "Tracking our progress from data exploration "
    "to the final research findings."
)

stages = [
    {
        "name": "Data Exploration",
        "description": (
            "Initial dataset quality checks, distributions "
            "and country selection."
        ),
        "status": "Completed"
    },
    {
        "name": "Initial Feature Selection",
        "description": (
            "Missing values, statistical tests, mutual "
            "information and redundancy analysis."
        ),
        "status": "Pending"
    },
    {
        "name": "Dashboard Development",
        "description": (
            "Building the interactive research platform "
            "and visualisation pages."
        ),
        "status": "In progress"
    },
    {
        "name": "Model Development",
        "description": (
            "Training and hyperparameter tuning "
            "of the five machine learning techniques."
        ),
        "status": "Pending"
    },
    {
        "name": "Model Evaluation",
        "description": (
            "Performance comparison, feature importance "
            "and country-level evaluation."
        ),
        "status": "Pending"
    },
    {
        "name": "Research Findings",
        "description": (
            "Financial versus corruption analysis, "
            "discussion and final conclusions."
        ),
        "status": "Pending"
    }
]


# Calculate progress from the completed milestones
completed = sum(
    stage["status"] == "Completed"
    for stage in stages
)

in_progress = sum(
    stage["status"] == "In progress"
    for stage in stages
)

progress = completed / len(stages)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Completed Milestones",
    f"{completed}/{len(stages)}"
)

col2.metric(
    "In Development",
    in_progress
)

col3.metric(
    "Models Available",
    f"{available_models}/{len(MODELS)}"
)

st.progress(
    progress,
    text=f"Milestone completion: {progress:.0%}"
)

status_colours = {
    "Completed": "#34D399",
    "In progress": "#818CF8",
    "Pending": "#94A3B8"
}


# Display the roadmap stages
for index, stage in enumerate(stages):

    colour = status_colours[stage["status"]]

    card = (
        f'<div class="roadmap-card" '
        f'style="border-left: 4px solid {colour};">'

        f'<div class="roadmap-number">'
        f'{index + 1:02d}</div>'

        f'<div class="roadmap-content">'

        f'<div class="roadmap-title">'
        f'{stage["name"]}</div>'

        f'<div class="roadmap-description">'
        f'{stage["description"]}</div>'

        '</div>'

        f'<div class="roadmap-status" '
        f'style="color: {colour};">'
        f'{stage["status"]}</div>'

        '</div>'
    )

    st.markdown(card, unsafe_allow_html=True)


# Explain the current development status
st.caption(
    "Milestones are updated as the group progresses. "
    "Model availability is checked automatically."
)

st.divider()


# Footer with university information and source code
footer = (
    '<div class="dashboard-footer">'

    '<div>'
    '<div class="footer-title">WVS Analytics</div>'

    '<div class="footer-text">'
    'ICS5110 - Applied Machine Learning'
    '</div>'

    '<div class="footer-text">'
    'Faculty of ICT | Department of Artificial Intelligence'
    '</div>'

    '<div class="footer-text">'
    'University of Malta | Academic Year 2026/27'
    '</div>'
    '</div>'

    '<div>'
    f'{github_button}'

    '<div class="footer-text" style="margin-top: 12px;">'
    'Group 18 Research Project'
    '</div>'
    '</div>'

    '</div>'

    '<div class="footer-bottom">'
    'Developed by Group 18 | Academic Research Project'
    '</div>'
)

st.markdown(footer, unsafe_allow_html=True)
