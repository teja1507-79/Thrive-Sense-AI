
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import shap


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

ENCODER_PATH = MODEL_DIR / "onehot_encoder.joblib"
MODEL_PATH = MODEL_DIR / "random_forest.joblib"


# Load original saved artifacts
if not ENCODER_PATH.exists():
    raise FileNotFoundError(f"Encoder not found: {ENCODER_PATH}")

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

encoder = joblib.load(ENCODER_PATH)
model = joblib.load(MODEL_PATH)

FEATURE_COLUMNS = list(encoder.feature_names_in_)

# Initialize SHAP using the original model
explainer = shap.TreeExplainer(model)

# Identify class 1
positive_index = list(model.classes_).index(1)


def get_shap_explanations(encoded_input, top_n=5):
    """
    Explain one prediction using SHAP.
    Returns the five most influential encoded features.
    """

    dense_input = (
        encoded_input.toarray()
        if hasattr(encoded_input, "toarray")
        else np.asarray(encoded_input)
    )

    explanation = explainer(dense_input)

    values = np.asarray(explanation.values)

    # Handle binary classifier output dimensions
    if values.ndim == 3:
        shap_values = values[0, :, positive_index]
    elif values.ndim == 2:
        shap_values = values[0]
    else:
        raise ValueError(
            f"Unexpected SHAP output shape: {values.shape}"
        )

    feature_names = encoder.get_feature_names_out(
        FEATURE_COLUMNS
    )

    if len(feature_names) != len(shap_values):
        raise ValueError("SHAP feature count mismatch.")

    indices = np.argsort(np.abs(shap_values))[::-1][:top_n]

    results = []

    for index in indices:
        contribution = float(shap_values[index])

        results.append({
            "feature": str(feature_names[index]),
            "impact": round(contribution, 5),
            "direction": (
                "Increased class 1 output"
                if contribution > 0
                else "Decreased class 1 output"
                if contribution < 0
                else "No contribution"
            )
        })

    return results


def predict_student_wellbeing(answers):
    """
    Predict using the original saved Random Forest model.
    """

    if not isinstance(answers, dict):
        raise TypeError("Answers must be supplied as a dictionary.")

    missing = [
        column for column in FEATURE_COLUMNS
        if column not in answers
    ]

    if missing:
        raise ValueError(
            f"Missing questionnaire answers: {missing}"
        )

    input_df = pd.DataFrame(
        [[answers[column] for column in FEATURE_COLUMNS]],
        columns=FEATURE_COLUMNS
    )

    encoded_input = encoder.transform(input_df)

    if encoded_input.shape[1] != model.n_features_in_:
        raise ValueError(
            "Encoded feature count does not match the model."
        )

    # Original prediction calculation
    prediction = int(model.predict(encoded_input)[0])

    probabilities = model.predict_proba(encoded_input)[0]

    positive_probability = float(
        probabilities[positive_index]
    )

    # SHAP explanation
    explanations = get_shap_explanations(encoded_input)

    return {
        "prediction": prediction,

        "prediction_label": (
            "Positive screening"
            if prediction == 1
            else "Negative screening"
        ),

        "positive_probability": round(
            positive_probability * 100, 2
        ),

        "explanations": explanations
    }
