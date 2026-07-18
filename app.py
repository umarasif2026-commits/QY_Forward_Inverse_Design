# ============================================================
# Main Streamlit Application
# ============================================================

import streamlit as st

from config import *

from utils.load_model import load_trained_model

# ------------------------------------------------------------

st.set_page_config(

    page_title=APP_TITLE,

    page_icon=PAGE_ICON,

    layout=LAYOUT
)

# ------------------------------------------------------------

package = load_trained_model()
model = package["model"]

feature_names = package["feature_names"]

categorical_features = package["categorical_features"]

# ------------------------------------------------------------

st.title("Carbon Quantum Dot Design Platform")

st.markdown(
"""
Forward prediction and inverse design of Carbon Quantum Dots
using an optimized CatBoost Machine Learning model.
"""
)

# ------------------------------------------------------------

st.sidebar.header("Model Information")

st.sidebar.success("Model Loaded Successfully")

st.sidebar.write("Model : CatBoost")

st.sidebar.write("Test R² : 0.742")

st.sidebar.write("CV R² : 0.777 ± 0.063")

# ------------------------------------------------------------

forward_tab, inverse_tab = st.tabs(

    [

        "Forward Prediction",

        "Inverse Design"

    ]

)

# ------------------------------------------------------------

import modules.forward as forward

forward_prediction_page = forward.forward_prediction_page
# ------------------------------------------------------------
import modules.inverse as inverse

inverse_design_page = inverse.inverse_design_page

with forward_tab:

    forward_prediction_page(package)

# ------------------------------------------------------------

with inverse_tab:

    inverse_design_page(package)

