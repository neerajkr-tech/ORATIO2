import pandas as pd

# Load dataset
df = pd.read_csv("datasets/learner_performance.csv")

print("===== ORATIO DATASET VALIDATION =====")

# Dataset size
print("\nDataset Shape:")
print(df.shape)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Statistics
print("\nDataset Statistics:")
print(df.describe())

# CEFR distribution
print("\nCEFR Distribution:")
print(df["proficiency_level"].value_counts().sort_index())

# Check score ranges
score_columns = [
    "quiz_score",
    "grammar_score",
    "vocabulary_score",
    "pronunciation_score",
    "fluency_score",
    "speaking_accuracy"
]

print("\nScore Ranges:")

for column in score_columns:
    print(
        column,
        "Min:", df[column].min(),
        "Max:", df[column].max()
    )

print("\nValidation completed!")