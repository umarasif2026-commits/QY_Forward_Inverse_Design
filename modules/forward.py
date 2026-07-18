# ============================================================
# Forward Prediction Page
# ============================================================

import streamlit as st

from utils.predictor import predict_qy


def forward_prediction_page(package):
    
    model = package["model"]

    feature_names = package["feature_names"]

    category_values = package["category_values"]

    numerical_ranges = package["numerical_ranges"]

    st.header("Forward Prediction")

    st.write(
        "Predict the Quantum Yield (QY) of Carbon Quantum Dots "
        "using the trained CatBoost model."
    )

    st.divider()

    left, right = st.columns(2)

    user_input = {}

    # -----------------------------
    # Left Column (Categorical)
    # -----------------------------
    with left:

        for feature in package["categorical_features"]:

            user_input[feature] = st.selectbox(
                feature,
                category_values[feature]
            )

    # -----------------------------
    # Right Column (Numerical)
    # -----------------------------
    with right:

        for feature in package["numerical_features"]:

            info = numerical_ranges[feature]

            user_input[feature] = st.number_input(
                feature,
                min_value=float(info["min"]),
                max_value=float(info["max"]),
                value=float(info["mean"]),
                step=0.1
            )

    st.divider()

    if st.button(
        "Predict Quantum Yield",
        use_container_width=True
    ):

        prediction = predict_qy(
            model,
            user_input,
            feature_names
        )

        st.success("Prediction Completed")

        st.metric(
            label="Predicted Quantum Yield",
            value=f"{prediction:.2f} %"
        )