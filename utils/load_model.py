# ============================================================
# Load Trained Model
# ============================================================

import joblib

from config import MODEL_PATH


def load_trained_model():

    package = joblib.load(MODEL_PATH)

    return package