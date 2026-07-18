# Carbon Quantum Dot Design Platform

A Streamlit-based machine learning application for the forward prediction and inverse design of Carbon Quantum Dots (CQDs).

## Features

- Forward prediction of Quantum Yield (QY)
- Inverse design using Differential Evolution
- CatBoost regression model
- Interactive Streamlit interface
- Constraint-based optimization by fixing a selected synthesis parameter

## Project Structure

```
QY_Forward_Inverse_Design/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── models/
├── modules/
├── utils/
└── assets/
```

## Installation

```bash
pip install -r requirements.txt
```

## Run the application

```bash
streamlit run app.py
```

## Machine Learning Model

- Model: CatBoost Regressor
- Optimization: Differential Evolution (SciPy)
- Target: Quantum Yield (QY)

## Author

Junaid Habib