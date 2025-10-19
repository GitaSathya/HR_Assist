import pandas as pd
import joblib
import os

def predict(features: pd.DataFrame, model_path: str) -> pd.Series:
    """Makes predictions using a trained model.

    Args:
        features: A DataFrame of features.
        model_path: The path to the trained model.

    Returns:
        A Series of predictions.
    """
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at {model_path}")

    model = joblib.load(model_path)
    return model.predict(features)