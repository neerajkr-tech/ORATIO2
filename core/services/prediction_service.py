from pathlib import Path
import joblib

MODEL_PATH = Path(__file__).resolve().parents[2] / 'models' / 'proficiency_model.joblib'


def predict_proficiency(**signals):
    if not MODEL_PATH.exists():
        return None
    bundle = joblib.load(MODEL_PATH)
    values = [[float(signals.get(name, 0)) for name in bundle['features']]]
    score = float(bundle['model'].predict(values)[0])
    return round(max(0.0, min(100.0, score)), 1)
