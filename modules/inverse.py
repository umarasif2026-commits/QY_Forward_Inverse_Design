# ============================================================
# Inverse Design Page
# ============================================================

from turtle import left, right
from unittest import result

import streamlit as st
from utils.optimizer import optimize_qy

def inverse_design_page(package):

    st.header("Inverse Design")

    st.write(
        "Generate synthesis conditions for Carbon Quantum Dots "
        "that achieve a desired Quantum Yield."
    )

    st.divider()

    # --------------------------------------------------------
    # Target Quantum Yield
    # --------------------------------------------------------

    target_qy = st.slider(
        "Target Quantum Yield (%)",
        min_value=1.0,
        max_value=97.0,
        value=50.0,
        step=0.5,
        key="inverse_target_qy"
    )

    st.divider()

    # --------------------------------------------------------
    # Parameter to Keep Fixed
    # --------------------------------------------------------

    feature_list = package["feature_names"]

    fixed_feature = st.selectbox(
        "Parameter to Keep Fixed",
        feature_list,
        key="inverse_fixed_feature"
    )

    st.write("### Fixed Value")

    # --------------------------------------------------------
    # If Fixed Feature is Categorical
    # --------------------------------------------------------

    if fixed_feature in package["categorical_features"]:

        fixed_value = st.selectbox(
            "Select Fixed Value",
            package["category_values"][fixed_feature],
            key=f"inverse_value_{fixed_feature}"
        )

    # --------------------------------------------------------
    # If Fixed Feature is Numerical
    # --------------------------------------------------------

    else:

        info = package["numerical_ranges"][fixed_feature]

        fixed_value = st.number_input(
            "Enter Fixed Value",
            min_value=float(info["min"]),
            max_value=float(info["max"]),
            value=float(info["mean"]),
            step=0.1,
            key=f"inverse_value_{fixed_feature}"
        )

    st.divider()

    # --------------------------------------------------------
    # Generate Design Button
    # --------------------------------------------------------

    if st.button(
        "Generate Design",
        use_container_width=True
    ):

        with st.spinner("Searching for the optimal synthesis conditions..."):

            result = optimize_qy(
                package=package,
                target_qy=target_qy,
                fixed_feature=fixed_feature,
                fixed_value=fixed_value
            )

        st.success("Optimization completed.")

        st.divider()

        # ==========================================================
# Optimization Result
# ==========================================================

        st.subheader("Optimization Result")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
            "Target QY",
            f"{target_qy:.2f}%"
            )

        with col2:
            st.metric(
            "Predicted QY",
            f"{result['prediction']:.2f}%"
            )

        with col3:
            st.metric(
        "Absolute Error",
        f"{result['error']:.2f}%"
    )

        st.divider()
        error = result["error"]

        if error <= 1:
            st.success(f"Excellent Match (Error = {error:.2f}%)")

        elif error <= 3:
            st.warning(f"Good Match (Error = {error:.2f}%)")

        else:
            st.error(f"Poor Match (Error = {error:.2f}%)")

# =====================================================

        st.divider()

        st.subheader("Recommended Synthesis Conditions")
# ==========================================================
# Recommended Synthesis Conditions
# ==========================================================

        st.subheader("Recommended Synthesis Conditions")

        solution = result["solution"]

        categorical = package["categorical_features"]

        categorical_data = {}
        numerical_data = {}

        for feature in package["feature_names"]:

            if feature in categorical:
                categorical_data[feature] = solution[feature]
            else:
                numerical_data[feature] = f"{float(solution[feature]):.2f}"

        left, right = st.columns(2)

        with left:

            st.markdown("#### Categorical Parameters")

            st.table(categorical_data)

        with right:

            st.markdown("#### Numerical Parameters")

            st.table(numerical_data)