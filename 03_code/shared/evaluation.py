
from pathlib import Path

import numpy as np
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
    roc_curve,
    precision_recall_curve
)

from sklearn.inspection import permutation_importance


# Get the location of the 03_code folder so everyone
# can use the same paths regardless of their computer.
CODE_DIR = Path(__file__).resolve().parents[1]

RESULTS_DIR = CODE_DIR / "results"
MODELS_DIR = CODE_DIR / "models"

# Create these folders if they do not already exist.
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)


# This function calculates all the evaluation metrics.
# We use the same metrics for every technique to make
# sure the comparison between our models is fair.
#
# y_true: the actual answers from the dataset
# y_pred: the classes predicted by the model
# y_score: the probability or decision score for class 1

def calculate_metrics(y_true, y_pred, y_score):

    # Some countries may only have one class in their test data.
    # We check this because some metrics require both classes.
    both_classes = len(np.unique(y_true)) == 2

    return {

        # Number of respondents being evaluated
        "n_samples": len(y_true),

        # Percentage of predictions that were correct
        "accuracy": accuracy_score(y_true, y_pred),

        # Gives equal importance to both classes, which is useful
        # when one class has more respondents than the other.
        "balanced_accuracy": (
            balanced_accuracy_score(y_true, y_pred)
            if both_classes else np.nan
        ),

        # Out of everyone predicted to have low confidence,
        # how many actually have low confidence?
        "precision": precision_score(
            y_true, y_pred, zero_division=0
        ),

        # Out of everyone who actually has low confidence,
        # how many did the model correctly identify?
        "recall": recall_score(
            y_true, y_pred, zero_division=0
        ),

        # Combines precision and recall into a single score.
        "f1": f1_score(
            y_true, y_pred, zero_division=0
        ),

        # Calculates the F1-score for both classes and takes
        # their average. This gives both classes equal importance.
        # We use this as our main model comparison metric.
        "macro_f1": f1_score(
            y_true,
            y_pred,
            labels=[0, 1],
            average="macro",
            zero_division=0
        ),

        # Measures how well the model separates respondents
        # with high confidence from those with low confidence.
        "roc_auc": (
            roc_auc_score(y_true, y_score)
            if both_classes else np.nan
        ),

        # Summarises precision and recall across different
        # thresholds, focusing on the low-confidence class.
        "average_precision": (
            average_precision_score(y_true, y_score)
            if both_classes else np.nan
        )
    }


# This is the main evaluation function that each group member
# will call after training their model.
#
# It calculates the performance metrics and saves the results
# as CSV files so we can display them on the Streamlit dashboard.

def evaluate_model(
    model,
    model_name,
    X_test,
    y_test,
    experiment="combined"
):

    # Each model and experiment gets its own results folder.
    # This prevents us from overwriting each other's results.
    output_dir = RESULTS_DIR / model_name / experiment
    output_dir.mkdir(parents=True, exist_ok=True)

    # Convert the actual labels into a NumPy array.
    y_test = np.asarray(y_test)

    # Ask the trained model to predict the class of each respondent.
    # Class 0 means high confidence and class 1 means low confidence.
    y_pred = model.predict(X_test)

    # ROC-AUC and Average Precision need prediction scores
    # rather than just the predicted classes (0 or 1).
    #
    # Some models provide probabilities, while others,
    # such as SVM, may provide decision scores instead.

    if hasattr(model, "predict_proba"):

        # Find the probability column that belongs to class 1.
        class_index = list(model.classes_).index(1)

        y_score = model.predict_proba(X_test)[:, class_index]

    elif hasattr(model, "decision_function"):

        # Use decision scores if probabilities are not available.
        y_score = model.decision_function(X_test)

    else:

        raise ValueError(
            "The model must provide probabilities or decision scores."
        )

    # Pass the actual labels, predictions and scores to our
    # shared function to calculate all the evaluation metrics.
    metrics = calculate_metrics(
        y_test,
        y_pred,
        y_score
    )

    # Include the model and experiment names so we know
    # which results belong to which technique.
    metrics["model"] = model_name
    metrics["experiment"] = experiment

    # Save the metrics for the Model Comparison dashboard page.
    pd.DataFrame([metrics]).to_csv(
        output_dir / "metrics.csv",
        index=False
    )

    # Create a confusion matrix to see how many respondents
    # were classified correctly and incorrectly.
    cm = confusion_matrix(
        y_test,
        y_pred,
        labels=[0, 1]
    )

    # Give the rows and columns meaningful names before saving.
    pd.DataFrame(
        cm,
        index=["Actual High", "Actual Low"],
        columns=["Predicted High", "Predicted Low"]
    ).to_csv(output_dir / "confusion_matrix.csv")

    # We only calculate these curves when both classes
    # are present in the test dataset.
    if len(np.unique(y_test)) == 2:

        # Calculate the false positive rate and true positive rate
        # at different thresholds to draw the ROC curve.
        fpr, tpr, _ = roc_curve(y_test, y_score)

        pd.DataFrame({
            "fpr": fpr,
            "tpr": tpr
        }).to_csv(
            output_dir / "roc_curve.csv",
            index=False
        )

        # Calculate precision and recall at different thresholds
        # so we can draw the Precision-Recall curve.
        precision, recall, _ = precision_recall_curve(
            y_test, y_score
        )

        pd.DataFrame({
            "precision": precision,
            "recall": recall
        }).to_csv(
            output_dir / "pr_curve.csv",
            index=False
        )

    # Return the metrics in case we also want to print
    # or use them directly in our training scripts.
    return metrics


# We use permutation importance to understand which predictors
# the model relies on the most when making predictions.
#
# The idea is to randomly shuffle one predictor at a time
# and check how much the model's performance decreases.
#
# A larger decrease means the predictor was more useful
# to the model. This method works with all five techniques.

def evaluate_feature_importance(
    model,
    model_name,
    X_test,
    y_test,
    experiment="combined"
):

    importance = permutation_importance(
        model,
        X_test,
        y_test,

        # Measure the decrease in Macro F1-score.
        scoring="f1_macro",

        # Repeat the shuffling 10 times for each predictor
        # to reduce the effect of randomness.
        n_repeats=10,

        # Keep the random state fixed for reproducibility.
        random_state=42,

        # Use all available CPU cores to speed up the process.
        n_jobs=-1
    )

    # Store each predictor alongside its average importance
    # and standard deviation across the 10 repetitions.
    results = pd.DataFrame({
        "feature": X_test.columns,
        "importance": importance.importances_mean,
        "std": importance.importances_std
    })

    # Sort the predictors from the most important
    # to the least important.
    results = results.sort_values(
        "importance",
        ascending=False
    )

    # Find the results folder for this model and experiment.
    output_dir = RESULTS_DIR / model_name / experiment
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save the results for the Feature Importance dashboard page.
    results.to_csv(
        output_dir / "feature_importance.csv",
        index=False
    )

    return results


# Overall performance does not tell us how well the model
# performs in each individual country.
#
# This function evaluates the same trained model separately
# for each of our six countries without retraining it.
#
# This helps us investigate whether model performance differs
# between countries with different economic backgrounds.

def evaluate_by_country(
    model,
    model_name,
    X_test,
    y_test,
    countries_test,
    experiment="combined"
):

    # Convert the labels and country information into arrays
    # so we can filter the respondents by country.
    y_test = np.asarray(y_test)
    countries_test = np.asarray(countries_test)

    # Generate predictions for the entire test dataset.
    y_pred = model.predict(X_test)

    # Get the probabilities or decision scores for class 1.
    if hasattr(model, "predict_proba"):

        class_index = list(model.classes_).index(1)
        y_score = model.predict_proba(X_test)[:, class_index]

    else:

        y_score = model.decision_function(X_test)

    # Store the evaluation results for each country here.
    results = []

    # Go through each country present in the test dataset.
    for country in np.unique(countries_test):

        # Select only the respondents belonging to this country.
        mask = countries_test == country

        # Calculate the same evaluation metrics, but only
        # using the respondents from the selected country.
        metrics = calculate_metrics(
            y_test[mask],
            y_pred[mask],
            y_score[mask]
        )

        # Add information about the country, model and experiment.
        metrics["country"] = country
        metrics["model"] = model_name
        metrics["experiment"] = experiment

        results.append(metrics)

    # Combine the results from all countries into one table.
    results = pd.DataFrame(results)

    output_dir = RESULTS_DIR / model_name / experiment
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save the results for the Country Analysis dashboard page.
    results.to_csv(
        output_dir / "country_metrics.csv",
        index=False
    )

    return results


# Save the trained model so we can use it later without
# having to train it again every time.
#
# We should pass the complete fitted pipeline, including
# preprocessing, encoding, scaling and the trained model.
#
# The Live Prediction page will load this pipeline when
# someone wants to make a prediction on the dashboard.

def save_model(model, model_name):

    # Give each model its own file using its technique name.
    model_path = MODELS_DIR / f"{model_name}.joblib"

    # Save the fitted pipeline using Joblib.
    joblib.dump(model, model_path)

    return model_path

# Calculate the average performance across all countries.
# Each country contributes equally, regardless of its number of respondents.
def evaluate_country_average(
    model_name,
    experiment="combined"
):

    output_dir = RESULTS_DIR / model_name / experiment
    country_file = output_dir / "country_metrics.csv"

    # Make sure the country-level evaluation has already been performed
    if not country_file.exists():
        raise FileNotFoundError(
            "Run evaluate_by_country() before calculating the country average."
        )

    # Load the evaluation results for each country
    country_results = pd.read_csv(country_file)

    # Metrics that we want to average across countries
    metric_columns = [
        "accuracy",
        "balanced_accuracy",
        "precision",
        "recall",
        "f1",
        "macro_f1",
        "roc_auc",
        "average_precision"
    ]

    # Calculate the mean of each metric, giving every country equal weight
    average_metrics = country_results[metric_columns].mean().to_dict()

    # Keep track of the model, experiment and number of countries
    average_metrics["model"] = model_name
    average_metrics["experiment"] = experiment
    average_metrics["n_countries"] = country_results["country"].nunique()
    average_metrics["n_samples"] = country_results["n_samples"].sum()

    # Record how many countries contributed to each metric
    # Some metrics may be unavailable if a country has only one class
    for metric in metric_columns:
        average_metrics[f"{metric}_n_countries"] = (
            country_results[metric].count()
        )

    # Save the results so they can be displayed on the dashboard later
    pd.DataFrame([average_metrics]).to_csv(
        output_dir / "country_average_metrics.csv",
        index=False
    )

    return average_metrics