import pandas as pd

def featurize_skills(skills: list[str]) -> pd.DataFrame:
    """Creates a feature vector from a list of skills.

    Args:
        skills: A list of skills.

    Returns:
        A DataFrame with a single row representing the feature vector.
    """
    # Predefined list of skills for consistency
    skills_list = [
        'python', 'java', 'c++', 'javascript', 'react', 'node.js', 'sql', 'nosql',
        'r', 'scikit-learn', 'tensorflow', 'pytorch', 'spark'
    ]

    feature_vector = {skill: 0 for skill in skills_list}
    for skill in skills:
        if skill in feature_vector:
            feature_vector[skill] = 1

    return pd.DataFrame([feature_vector])