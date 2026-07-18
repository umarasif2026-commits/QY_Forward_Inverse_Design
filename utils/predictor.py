# ============================================================
# Forward Prediction Function
# ============================================================

import pandas as pd


def predict_qy(model, inputs, feature_names):
    """
    Predict Quantum Yield using the trained CatBoost model.

    Parameters
    ----------
    model : CatBoost model

    inputs : dict
        User inputs from Streamlit

    feature_names : list
        Training feature order

    Returns
    -------
    prediction : float
    """

    sample = pd.DataFrame([inputs])

    sample = sample[feature_names]

    prediction = model.predict(sample)[0]

    return prediction