
import pandas as pd
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
import os

def train_neural_network(features: pd.DataFrame, labels: pd.Series, model_dir: str):
    """Trains a simple neural network model.

    Args:
        features: A DataFrame of features.
        labels: A Series of labels.
        model_dir: The directory to save the trained model.
    """
    model = Sequential([
        Dense(16, activation='relu', input_shape=(features.shape[1],)),
        Dense(8, activation='relu'),
        Dense(1, activation='sigmoid')
    ])

    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

    model.fit(features, labels, epochs=10, batch_size=32, verbose=0)

    if not os.path.exists(model_dir):
        os.makedirs(model_dir)

    model.save(os.path.join(model_dir, 'neural_network_model.h5'))
