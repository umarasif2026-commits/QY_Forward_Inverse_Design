# ============================================================
# Inverse Design Optimizer
# ============================================================

import numpy as np
import pandas as pd

from scipy.optimize import differential_evolution


def optimize_qy(
    package,
    target_qy,
    fixed_feature,
    fixed_value,
):

    model = package["model"]

    feature_names = package["feature_names"]

    categorical_features = package["categorical_features"]

    numerical_features = package["numerical_features"]

    category_values = package["category_values"]

    numerical_ranges = package["numerical_ranges"]

    # -------------------------------------------------------
    # Variables to optimize
    # -------------------------------------------------------

    variables = []

    bounds = []

    for feature in feature_names:

        if feature == fixed_feature:
            continue

        variables.append(feature)

        if feature in categorical_features:

            bounds.append(
                (
                    0,
                    len(category_values[feature]) - 1
                )
            )

        else:

            info = numerical_ranges[feature]

            bounds.append(
                (
                    info["min"],
                    info["max"]
                )
            )

    # -------------------------------------------------------
    # Objective Function
    # -------------------------------------------------------

    def objective(x):

        sample = {}

        idx = 0

        for feature in feature_names:

            if feature == fixed_feature:

                sample[feature] = fixed_value

            else:

                if feature in categorical_features:

                    value = int(round(x[idx]))

                    value = max(
                        0,
                        min(
                            value,
                            len(category_values[feature]) - 1
                        )
                    )

                    sample[feature] = (
                        category_values[feature][value]
                    )

                else:

                    sample[feature] = float(x[idx])

                idx += 1

        df = pd.DataFrame([sample])

        prediction = model.predict(df)[0]

        error = (prediction - target_qy) ** 2

        return error

    # -------------------------------------------------------
    # Run Differential Evolution
    # -------------------------------------------------------

    result = differential_evolution(

        objective,

        bounds,

        seed=42,

        maxiter=100,

        popsize=15,

        polish=True

    )

    # -------------------------------------------------------
    # Build Best Solution
    # -------------------------------------------------------

    solution = {}

    idx = 0

    for feature in feature_names:

        if feature == fixed_feature:

            solution[feature] = fixed_value

        else:

            if feature in categorical_features:

                value = int(round(result.x[idx]))

                value = max(
                    0,
                    min(
                        value,
                        len(category_values[feature]) - 1
                    )
                )

                solution[feature] = (
                    category_values[feature][value]
                )

            else:

                solution[feature] = float(result.x[idx])

            idx += 1

    prediction = model.predict(
        pd.DataFrame([solution])
    )[0]

    return {

        "solution": solution,

        "prediction": prediction,

        "error": abs(prediction - target_qy)

    }