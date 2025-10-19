
# AI Resume Shortlister

## About the Project

This project is an AI-powered resume shortlister that helps recruiters and hiring managers to screen resumes more efficiently. It uses natural language processing (NLP) and machine learning to extract relevant information from resumes and predict whether a candidate is a good fit for a particular job.

## Getting Started

### Prerequisites

- Python 3.9 or later
- Pip

### Installation

1. Clone the repository:
   ```sh
   git clone https://github.com/your_username/ai-resume-shortlister.git
   ```
2. Navigate to the project directory:
   ```sh
   cd ai-resume-shortlister
   ```
3. Install the required dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Usage

To run the resume shortlisting pipeline, execute the following command:

```sh
python run_pipeline.py
```

This will perform the following steps:

1. Ingest resumes from the `data/raw` directory.
2. Segment the resumes into different sections (e.g., summary, experience, education, skills).
3. Extract relevant information, such as skills, from the segmented sections.
4. Featurize the extracted information into a format that can be used by a machine learning model.
5. Train a baseline model (Logistic Regression) on the featurized data.
6. Make predictions on the same data to demonstrate the pipeline.
7. Evaluate the model's performance and print the results.

## Project Structure

```
ai-resume-shortlister/
├── artifacts/
│   ├── features/
│   └── models/
├── data/
│   ├── interim/
│   ├── outputs/
│   ├── processed/
│   └── raw/
├── output/
├── src/
│   ├── __init__.py
│   ├── predict.py
│   ├── extractors/
│   │   ├── __init__.py
│   │   └── extractors.py
│   ├── features/
│   │   ├── __init__.py
│   │   └── featurize.py
│   ├── ingest/
│   │   ├── __init__.py
│   │   └── ingest.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── evaluate.py
│   │   ├── train_baseline.py
│   │   └── train_neural.py
│   ├── segmentation/
│   │   ├── __init__.py
│   │   └── segmentation.py
│   └── utils/
│       └── __init__.py
├── .gitignore
├── README.md
├── requirements.txt
└── run_pipeline.py
```

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue if you find a bug or have a suggestion for a new feature.
