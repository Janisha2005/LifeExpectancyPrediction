# Life Expectancy Prediction — Machine Learning and Streamlit

A country-level regression project using health, economic, and social indicators from the WHO Life Expectancy dataset. The project applies feature preprocessing and regularised regression, then exposes predictions through a Streamlit interface.

> **Scope:** The model predicts country-level life expectancy from aggregated indicators. It does not estimate an individual's lifespan and is not a medical tool.

## Modelling workflow

- Load and inspect the WHO Life Expectancy dataset.
- Handle missing values.
- Exclude country identifiers from model inputs to reduce identifier leakage.
- Standardise numerical features and one-hot encode the country-status category.
- Use Lasso Regression for feature selection.
- Fit Ridge Regression for the final prediction model.
- Apply the same preprocessing pipeline in the Streamlit application.

## Reported performance

| Metric | Value |
|---|---:|
| R² | 0.78 |
| RMSE | 3.91 years |

These figures are carried over from the existing project documentation. Reconfirm them against the notebook and ensure they are from a held-out test set before quoting them in applications.

## Application

The Streamlit interface accepts selected country-level indicators, including adult mortality, infant and under-five deaths, immunisation coverage, GDP per capita, BMI, HIV/AIDS, schooling, income composition, and country status.

## Technology

Python, Pandas, NumPy, Scikit-learn, Streamlit, and Jupyter Notebook.

## Run locally

1. Clone the repository.
2. Install the dependencies required by the notebook and app.
3. Ensure the trained model and preprocessing artefacts are available at the paths expected by the app.
4. Start the application:

```bash
streamlit run app.py
```

If the entry-point filename differs, use the Streamlit script included in the repository.

## Limitations

Country-level associations cannot be interpreted as individual-level effects. Dataset coverage, missingness, temporal differences, and the selected features affect model reliability. Predictions are educational and analytical only.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
