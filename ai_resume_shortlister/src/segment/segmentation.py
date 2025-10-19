import re

def segment_resume(text: str) -> dict[str, str]:
    """Segments a resume into predefined sections.

    Args:
        text: The raw text of the resume.

    Returns:
        A dictionary where keys are section names (e.g., 'summary', 'experience')
        and values are the text content of those sections.
    """
    sections = {
        'summary': r"(summary|objective)(.+?)(experience|education|skills)",
        'experience': r"(experience)(.+?)(education|skills|summary|objective)",
        'education': r"(education)(.+?)(skills|summary|objective|experience)",
        'skills': r"(skills)(.+)",
    }

    segmented_resume = {}
    for section_name, pattern in sections.items():
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            segmented_resume[section_name] = match.group(2).strip()

    return segmented_resume