
import run_pipeline

if __name__ == "__main__":
    try:
        print("Running the pipeline...")
        run_pipeline
        print("Pipeline executed successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")
