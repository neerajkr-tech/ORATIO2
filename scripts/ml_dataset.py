import pandas as pd
import numpy as np
import os

# Makes the generated dataset reproducible
np.random.seed(42)

# CEFR level and approximate performance ranges
levels = {
    "A1": (20, 40),
    "A2": (35, 55),
    "B1": (50, 70),
    "B2": (65, 82),
    "C1": (78, 92),
    "C2": (88, 100)
}

data = []

# Generate 500 learners for each CEFR level
for level, (low, high) in levels.items():

    for _ in range(500):

        quiz = np.random.randint(low, high + 1)
        grammar = np.random.randint(low, high + 1)
        vocabulary = np.random.randint(low, high + 1)
        pronunciation = np.random.randint(low, high + 1)
        fluency = np.random.randint(low, high + 1)
        speaking = np.random.randint(low, high + 1)

        # Higher-level learners generally respond faster
        response_time = np.random.randint(
            max(10, 60 - high // 2),
            max(20, 80 - low // 2)
        )

        # Learning activity
        lessons_completed = np.random.randint(1, 61)
        practice_minutes = np.random.randint(20, 1501)

        data.append([
            quiz,
            grammar,
            vocabulary,
            pronunciation,
            fluency,
            speaking,
            response_time,
            lessons_completed,
            practice_minutes,
            level
        ])

columns = [
    "quiz_score",
    "grammar_score",
    "vocabulary_score",
    "pronunciation_score",
    "fluency_score",
    "speaking_accuracy",
    "response_time",
    "lessons_completed",
    "practice_minutes",
    "proficiency_level"
]

df = pd.DataFrame(data, columns=columns)

# Shuffle rows
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Create datasets folder if needed
os.makedirs("datasets", exist_ok=True)

# Save dataset
df.to_csv(
    "datasets/learner_performance.csv",
    index=False
)

print("Oratio learner dataset created!")
print("Total records:", len(df))

print("\nCEFR distribution:")
print(df["proficiency_level"].value_counts().sort_index())

print("\nFirst 5 records:")
print(df.head())