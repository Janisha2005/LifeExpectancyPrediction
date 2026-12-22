# Country-Level Life Expectancy Prediction

A regression project that estimates country-level life expectancy from aggregated health, education, and economic indicators. The repository includes a serialized Ridge Regression model and a Streamlit prediction interface.

> **Scope:** This model estimates population-level life expectancy patterns. It does not predict an individual's lifespan and must not be used for personal medical decisions.

## Problem statement

Life expectancy is influenced by multiple population-level factors, including mortality, immunisation, education, income, and health expenditure. This project explores how selected national indicators relate to life expectancy in the source dataset.

## Application inputs

The Streamlit app collects the following indicators:

- Adult mortality
- Infant deaths
- Alcohol consumption
- Percentage expenditure
- Hepatitis B immunisation
- Measles cases
- Average BMI
- Under-five deaths
- Polio immunisation
- Total health expenditure
- Diphtheria immunisation
- Thinness among people aged 1–19
- HIV/AIDS
- GDP per capita
- Income composition of resources
- Schooling
- Country status (Developed / Developing)

The prediction target is life expectancy in years.

## Modelling workflow

The project documentation describes this workflow:

1. Load and inspect the WHO Life Expectancy dataset.
2. Handle missing observations.
3. Exclude country identifiers from model inputs.
4. Prepare numerical and categorical predictors.
5. Use Lasso Regression as part of feature selection.
6. Fit Ridge Regression for the final prediction model.
7. Save the trained model as `ridge_model.pkl`.
8. Load the model in the Streamlit application.

## Reported evaluation

The existing project notes report:

| Metric | Value |
|---|---:|
| R² | 0.78 |
| RMSE | 3.91 years |

These are previously recorded project metrics, not independently reproduced in this documentation update. Confirm that they come from a held-out test set and match the currently committed model before quoting them as final results.

## Run locally

```bash
git clone https://github.com/Janisha2005/LifeExpectancyPrediction.git
cd LifeExpectancyPrediction
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
streamlit run app.py
```

The application loads `ridge_model.pkl` from the project directory. The model artifact is included in the repository.

## Technology

Python, Pandas, NumPy, Scikit-learn, Joblib, Streamlit, and Jupyter Notebook (for the modelling workflow).

## Limitations and responsible interpretation

- Country-level relationships cannot be interpreted as individual-level causal effects.
- Dataset coverage, missingness, temporal differences, and feature definitions affect reliability.
- The app's input ranges are interface constraints, not validated clinical or policy thresholds.
- Predictions should be interpreted as educational estimates, not forecasts for a specific person or recommendations for healthcare decisions.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
