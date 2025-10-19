# streamlit_app.py
import streamlit as st
import pandas as pd
import tempfile
import os
from run_pipeline import run_resume_shortlister

st.set_page_config(page_title="AI Resume Shortlister", page_icon="🤖", layout="wide")

st.title("AI Resume Shortlister")
st.write("Upload resumes and a job description to automatically shortlist candidates based on relevance.")

# --- Upload resumes ---
uploaded_files = st.file_uploader(
    "Upload multiple resumes (PDF, DOC, DOCX)",
    accept_multiple_files=True,
    type=["pdf", "doc", "docx"]
)

# --- Job description input ---
job_description = st.text_area("Enter the Job Description here")

# --- Process button ---
if st.button("Analyze and Shortlist"):
    if not uploaded_files or not job_description.strip():
        st.warning("Please upload resumes and enter a job description before proceeding.")
    else:
        with st.spinner("Processing resumes..."):
            # Create temp directory
            with tempfile.TemporaryDirectory() as tmpdir:
                resume_paths = []
                for file in uploaded_files:
                    file_path = os.path.join(tmpdir, file.name)
                    with open(file_path, "wb") as f:
                        f.write(file.getbuffer())
                    resume_paths.append(file_path)
                
                # Run your pipeline (modify this function in run_pipeline.py)
                results_df = run_resume_shortlister(resume_paths, job_description)

                # Display results
                st.success("Shortlisting complete!")
                st.dataframe(results_df)

                # CSV download
                csv = results_df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="Download Shortlist CSV",
                    data=csv,
                    file_name="shortlisted_candidates.csv",
                    mime="text/csv"
                )
