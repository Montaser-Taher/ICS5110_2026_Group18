
import streamlit as st


# Shared styling for all dashboard pages
def apply_styles():

    st.markdown("""
    <style>

   .block-container {
    padding-top: 5rem !important;
    padding-bottom: 2rem;
    max-width: 1500px;
}

    [data-testid="stSidebar"] {
        background-color: #111A2B;
        border-right: 1px solid #29364A;
    }

    div[data-testid="stMetric"] {
        background-color: #172033;
        border: 1px solid #29364A;
        border-radius: 12px;
        padding: 20px;
    }

    [data-testid="stMetricLabel"] p {
        color: #94A3B8 !important;
    }

    [data-testid="stMetricValue"] {
        color: #F1F5F9 !important;
    }

    hr {
        border-color: #29364A !important;
    }
.brand-link {
    text-decoration: none !important;
    color: inherit !important;
    display: inline-block;
    cursor: pointer;
}

.brand-logo {
    transition: transform 0.2s ease,
                box-shadow 0.2s ease;
}

.brand-link:hover .brand-logo {
    transform: scale(1.08);
    box-shadow: 0 0 20px rgba(129, 140, 248, 0.4);
}

.brand-link:hover .brand-name {
    color: #818CF8;
}
    </style>
    """, unsafe_allow_html=True)
