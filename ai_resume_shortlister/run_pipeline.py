
import pandas as pd
import os
import json
from datetime import datetime
from src.ingest.ingestion import ingest_resumes
from src.segment.segmentation import segment_resume
from src.extract.extractors import extract_skills
from src.features.featurize import featurize_skills
from src.models.train_baseline import train_baseline_model
from src.utils.predict import predict
from src.models.evaluate import evaluate_model

# run_pipeline.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import docx
import PyPDF2

def extract_text_from_file(file_path):
    ext = file_path.lower().split('.')[-1]
    text = ""
    if ext == "pdf":
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    elif ext == "docx":
        doc = docx.Document(file_path)
        text = "\n".join([p.text for p in doc.paragraphs])
    elif ext == "txt":
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
    return text

def process_resumes(resume_path, job_description):
    text = extract_text_from_file(resume_path)

    if not text.strip() or not job_description.strip():
        return 0.0

    # You can choose either method:

    # Option A: Token overlap
    # tokens_resume = set(text.lower().split())
    # tokens_jd = set(job_description.lower().split())
    # score = len(tokens_resume & tokens_jd) / max(1, len(tokens_jd))

    # Option B: TF-IDF cosine similarity (recommended)
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([text, job_description])
    score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    return round(float(score), 4)

# def process_resumes(resume_path, job_description):
#     try:
#         with open(resume_path, "r", encoding="utf-8") as f:
#             text = f.read()
#     except Exception:
#         text = str(resume_path)

#     if not text.strip() or not job_description.strip():
#         return 0.0

#     vectorizer = TfidfVectorizer(stop_words="english")
#     vectors = vectorizer.fit_transform([text, job_description])
#     score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
#     return round(float(score), 4)


# def process_resumes(resume_path, job_description):
#     """
#     Minimal local implementation to score a resume against a job description:
#     - accepts resume_path as a filesystem path (reads text) or raw text
#     - uses existing segment_resume, extract_skills and featurize_skills helpers
#     - returns a simple relevance score in [0.0, 1.0] based on token overlap
#     """
#     try:
#         with open(resume_path, "r", encoding="utf-8") as f:
#             text = f.read()
#     except Exception:
#         # If resume_path is not a file, treat it as raw text
#         text = str(resume_path)

#     # Use existing pipeline helpers if available
#     segmented = segment_resume(text)
#     skills = []
#     if isinstance(segmented, dict):
#         skills = extract_skills(segmented.get("skills"))
#     else:
#         # fallback: try to extract skills from raw text if segmentation returned non-dict
#         skills = extract_skills(text)

#     # compute features (kept for compatibility; not used directly in this simple scorer)
#     try:
#         _ = featurize_skills(skills)
#     except Exception:
#         # ignore featurize errors for this lightweight scorer
#         pass

#     # Simple relevance: proportion of job description tokens that appear in extracted skills
#     jd_tokens = set(t.lower().strip(".,;:()[]{}") for t in job_description.split() if t.strip())
#     skill_tokens = set()
#     for s in skills or []:
#         for t in str(s).split():
#             token = t.lower().strip(".,;:()[]{}")
#             if token:
#                 skill_tokens.add(token)

#     if not jd_tokens:
#         return 0.0

#     overlap = len(skill_tokens & jd_tokens)
#     score = overlap / len(jd_tokens)
#     # clamp to [0,1]
#     return max(0.0, min(1.0, float(score)))

def run_resume_shortlister(resume_paths, job_description):
    """
    Args:
        resume_paths (list): Paths of uploaded resumes
        job_description (str): Text of the job description
    Returns:
        pd.DataFrame: with columns ['Candidate Name', 'Relevance (%)', 'Status']
    """
    results = []

    for path in resume_paths:
        candidate_name = os.path.basename(path).split('.')[0]
        relevance_score = process_resumes(path, job_description)
        results.append({
            "Candidate Name": candidate_name,
            "Relevance (%)": round(relevance_score * 100, 2),
            "Status": "Shortlisted" if relevance_score >= 0.7 else "Not Shortlisted"
        })

    return pd.DataFrame(results)


# Define paths
RAW_DATA_DIR = 'data/raw'
MODEL_DIR = 'artifacts/models'
MODEL_PATH = f'{MODEL_DIR}/baseline_model.pkl'

# Ingest resumes
resumes_df = ingest_resumes(RAW_DATA_DIR)

# Process each resume
all_features = []
for index, row in resumes_df.iterrows():
    segmented_resume = segment_resume(row['text'])
    skills = extract_skills(segmented_resume.get('skills'))
    features = featurize_skills(skills)
    all_features.append(features)

# Combine features
features_df = pd.concat(all_features, ignore_index=True)

# Create dummy labels (replace with actual labels in a real scenario)
labels = pd.Series([1, 0])

# Train the baseline model
train_baseline_model(features_df, labels, MODEL_DIR)

# Make predictions
predictions = predict(features_df, MODEL_PATH)

# Evaluate the model
evaluation_results = evaluate_model(predictions, labels)

print("Evaluation results:", evaluation_results)


# Save logs
# Define log directory and file
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)
log_file = os.path.join(log_dir, "evaluation_log.json")

# Prepare log entry
log_entry = {
    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "evaluation_results": evaluation_results
}

# Append results to log file
if os.path.exists(log_file):
    with open(log_file, "r") as f:
        existing_logs = json.load(f)
else:
    existing_logs = []

existing_logs.append(log_entry)

with open(log_file, "w") as f:
    json.dump(existing_logs, f, indent=4)

print(f"Evaluation results logged to {log_file}")
