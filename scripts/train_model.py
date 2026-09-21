"""Train ORATIO's proficiency percentage model.

The original learners.csv contains CEFR labels (A1, A2, B1, B2, C1, C2).
ORATIO converts those labels into an internal numerical proficiency score
for Random Forest Regression and displays the result as a percentage.

The original CSV is never modified.
"""

from pathlib import Path

import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


ROOT = Path(__file__).resolve().parents[1]

# Your real dataset
DATASET = ROOT / "datasets" / "learners.csv"

MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "proficiency_model.joblib"


# ---------------------------------------------------------
# CEFR -> ORATIO INTERNAL PROFICIENCY PERCENTAGE
# ---------------------------------------------------------
# These are ORATIO's internal display values.
# They are NOT official CEFR percentage conversions.
CEFR_TO_PERCENTAGE = {
    "A1": 25,
    "A2": 42,
    "B1": 58,
    "B2": 72,
    "C1": 86,
    "C2": 96,
}


# ---------------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------------
if not DATASET.exists():
    raise FileNotFoundError(
        f"Dataset not found:\n{DATASET}\n\n"
        "Place learners.csv inside the datasets folder."
    )

df = pd.read_csv(DATASET)

print("\nORATIO PROFICIENCY MODEL")
print("-" * 40)

print(f"Dataset: {DATASET}")
print(f"Records: {len(df)}")


# ---------------------------------------------------------
# CHECK REQUIRED COLUMNS
# ---------------------------------------------------------
features = [
    "quiz_score",
    "grammar_score",
    "vocabulary_score",
    "pronunciation_score",
    "fluency_score",
    "speaking_accuracy",
    "response_time",
    "lessons_completed",
    "practice_minutes",
]

required_columns = features + ["proficiency_level"]

missing = [column for column in required_columns if column not in df.columns]

if missing:
    raise ValueError(
        "Missing columns in learners.csv:\n"
        + "\n".join(missing)
    )


# ---------------------------------------------------------
# CLEAN CEFR LABELS
# ---------------------------------------------------------
df["proficiency_level"] = (
    df["proficiency_level"]
    .astype(str)
    .str.strip()
    .str.upper()
)

unknown_levels = sorted(
    set(df["proficiency_level"]) - set(CEFR_TO_PERCENTAGE)
)

if unknown_levels:
    raise ValueError(
        f"Unknown proficiency levels found: {unknown_levels}"
    )


# ---------------------------------------------------------
# CREATE NUMERICAL TARGET
# ---------------------------------------------------------
df["proficiency_percentage"] = df["proficiency_level"].map(
    CEFR_TO_PERCENTAGE
)


# ---------------------------------------------------------
# PREPARE TRAINING DATA
# ---------------------------------------------------------
X = df[features]
y = df["proficiency_percentage"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)


# ---------------------------------------------------------
# TRAIN RANDOM FOREST REGRESSOR
# ---------------------------------------------------------
model = RandomForestRegressor(
    n_estimators=250,
    random_state=42,
    min_samples_leaf=3,
    n_jobs=-1,
)

model.fit(X_train, y_train)


# ---------------------------------------------------------
# EVALUATE MODEL
# ---------------------------------------------------------
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)


# ---------------------------------------------------------
# SAVE MODEL
# ---------------------------------------------------------
MODEL_DIR.mkdir(parents=True, exist_ok=True)

joblib.dump(
    {
        "model": model,
        "features": features,
        "target": "proficiency_percentage",
        "cefr_mapping": CEFR_TO_PERCENTAGE,
    },
    MODEL_PATH,
)


# ---------------------------------------------------------
# RESULTS
# ---------------------------------------------------------
print("\nTraining completed successfully.")
print("-" * 40)

print(f"Training records : {len(X_train)}")
print(f"Testing records  : {len(X_test)}")

print(f"\nMAE : {mae:.2f}")
print(f"R²  : {r2:.3f}")

print(f"\nModel saved to:")
print(MODEL_PATH)

print("\nCEFR source labels:")
print(df["proficiency_level"].value_counts().sort_index())

print("\nORATIO internal percentage mapping:")
for level, percentage in CEFR_TO_PERCENTAGE.items():
    print(f"{level} -> {percentage}%")

print("\nDone.")