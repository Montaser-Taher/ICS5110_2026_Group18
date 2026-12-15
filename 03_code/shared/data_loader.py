from pathlib import Path
import pandas as pd


# Locate the processed data folder
ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT / "04_data" / "processed"

TRAIN_PATH = DATA_DIR / "train.csv"
TEST_PATH = DATA_DIR / "test.csv"

TARGET = "low_confidence"
COUNTRY = "B_COUNTRY"


# Load the shared training and testing datasets
def load_data():

    if not TRAIN_PATH.exists():
        raise FileNotFoundError(
            f"Training dataset not found: {TRAIN_PATH}"
        )

    if not TEST_PATH.exists():
        raise FileNotFoundError(
            f"Testing dataset not found: {TEST_PATH}"
        )

    train = pd.read_csv(TRAIN_PATH)
    test = pd.read_csv(TEST_PATH)

    return train, test


# Separate the predictors, target and country information
def load_split(features):

    train, test = load_data()

    X_train = train[features].copy()
    y_train = train[TARGET].copy()

    X_test = test[features].copy()
    y_test = test[TARGET].copy()

    countries_train = train[COUNTRY].copy()
    countries_test = test[COUNTRY].copy()

    return (
        X_train,
        X_test,
        y_train,
        y_test,
        countries_train,
        countries_test
    )