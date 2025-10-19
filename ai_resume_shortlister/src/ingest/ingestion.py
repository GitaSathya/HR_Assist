import os
import pandas as pd
from tqdm import tqdm

def ingest_resumes(raw_data_dir: str) -> pd.DataFrame:
    """Reads all resume files from a directory and returns a DataFrame.

    Args:
        raw_data_dir: Path to the directory containing raw resume files.

    Returns:
        A DataFrame with two columns: 'filename' and 'text'.
    """
    resumes = []
    for filename in tqdm(os.listdir(raw_data_dir), desc="Ingesting resumes"):
        if filename.endswith(('.txt', '.pdf')):
            with open(os.path.join(raw_data_dir, filename), 'r', encoding='utf-8') as f:
                text = f.read()
            resumes.append({'filename': filename, 'text': text})
    return pd.DataFrame(resumes)