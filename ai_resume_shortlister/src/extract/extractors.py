import re

def extract_skills(text: str) -> list[str]:
    """Extracts skills from the skills section of a resume.

    Args:
        text: The text content of the skills section.

    Returns:
        A list of skills found in the text.
    """
    if not isinstance(text, str):
        return []

    # Predefined list of skills for simplicity
    skills_list = [
        'python', 'java', 'c++', 'javascript', 'react', 'node.js', 'sql', 'nosql',
        'r', 'scikit-learn', 'tensorflow', 'pytorch', 'spark'
    ]

    found_skills = []
    for skill in skills_list:
        if re.search(r'\b' + re.escape(skill) + r'\b', text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills