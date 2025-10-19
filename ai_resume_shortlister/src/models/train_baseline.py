import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib
import os

def train_baseline_model(features: pd.DataFrame, labels: pd.Series, model_dir: str):
    """Trains a baseline logistic regression model.

    Args:
        features: A DataFrame of features.
        labels: A Series of labels.
        model_dir: The directory to save the trained model.
    """
    model = LogisticRegression()
    model.fit(features, labels)

    if not os.path.exists(model_dir):
        os.makedirs(model_dir)

    joblib.dump(model, os.path.join(model_dir, 'baseline_model.pkl'))