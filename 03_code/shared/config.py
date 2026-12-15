# General settings used by all five ML techniques
RANDOM_STATE = 42
TEST_SIZE = 0.20
CV_FOLDS = 5

PRIMARY_METRIC = "f1_macro"

TARGET = "low_confidence"
COUNTRY = "B_COUNTRY"


# Financial circumstances (5 predictors)
FINANCIAL_FEATURES = [
    "Q50",
    "Q288",
    "Q54",
    "Q51",
    "Q56"
]


# Perceived corruption (3 predictors)
CORRUPTION_FEATURES = [
    "Q112",
    "Q113",
    "Q115"
]


# Demographic and other control variables (7 predictors)
CONTROL_FEATURES = [
    "Q262",
    "Q260",
    "Q275",
    "Q279",
    "Q199",
    "H_URBRURAL",
    "B_COUNTRY"
]


# All 15 predictors used in the project
ALL_FEATURES = (
    FINANCIAL_FEATURES
    + CORRUPTION_FEATURES
    + CONTROL_FEATURES
)


# Different feature combinations for our experiments
FEATURE_GROUPS = {

    "controls": CONTROL_FEATURES,

    "financial": (
        FINANCIAL_FEATURES
        + CONTROL_FEATURES
    ),

    "corruption": (
        CORRUPTION_FEATURES
        + CONTROL_FEATURES
    ),

    "combined": ALL_FEATURES
}


# Countries included in our study
COUNTRIES = [
    "Canada",
    "Germany",
    "Malaysia",
    "Kenya",
    "Ethiopia",
    "Zimbabwe"
]


# Target classes
CLASS_LABELS = {
    0: "High confidence",
    1: "Low confidence"
}


# Consistent model names for saving results
MODEL_NAMES = [
    "mlp",
    "logistic_regression",
    "gradient_boosting",
    "svm",
    "random_forest"
]


# Settings for permutation importance
PERMUTATION_REPEATS = 10