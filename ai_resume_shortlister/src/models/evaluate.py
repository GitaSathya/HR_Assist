from sklearn.metrics import accuracy_score, precision_score, recall_score

def evaluate_model(predictions, labels):
    """Evaluates the model's performance.

    Args:
        predictions: The model's predictions.
        labels: The true labels.

    Returns:
        A dictionary containing the evaluation metrics.
    """
    accuracy = accuracy_score(labels, predictions)
    precision = precision_score(labels, predictions)
    recall = recall_score(labels, predictions)

    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall
    }