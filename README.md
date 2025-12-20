# 🌍 Life Expectancy Prediction Web App (ML + Streamlit)

An end-to-end **Machine Learning application** that predicts **country-level life expectancy** using health, economic, and social indicators from the **WHO Life Expectancy dataset**.

This project demonstrates the **complete ML lifecycle** — data preprocessing, feature selection, regularized regression, evaluation, and deployment using **Streamlit**.

---

## 🚀 Project Overview

Life expectancy is influenced by multiple macro-level factors such as mortality rates, immunization coverage, economic conditions, and education.

This project:
- Uses **Lasso Regression** for feature selection  
- Applies **Ridge Regression** for robust and generalized prediction  
- Deploys the trained model as an **interactive Streamlit web app**

⚠️ **Note:**  
This model predicts **country-level life expectancy**, **not individual lifespan**.

---

## 🧠 Machine Learning Pipeline

### 🔹 Dataset
- **Source**: WHO Life Expectancy Dataset (Kaggle)
- **Target Variable**: `Life expectancy`

### 🔹 Data Preprocessing
- Removed leakage-prone identifiers (e.g., Country)
- Handled missing values
- Standardized numerical features
- One-Hot Encoded categorical features (`Status`)

### 🔹 Feature Selection
- **Lasso Regression (L1 Regularization)**  
  → Automatically removes less important features by shrinking coefficients to zero

### 🔹 Model
- **Ridge Regression (L2 Regularization)**  
  → Handles multicollinearity and improves generalization

---

## 📊 Model Performance

| Metric | Value |
|------|------|
| R² Score | **0.78** |
| RMSE | **3.91 years** |

**Interpretation:**
- Explains ~78% of the variance in life expectancy  
- Average prediction error is ~4 years, which is realistic for public health data

---

## 🖥️ Streamlit Web Application

### Features
- Interactive sliders and dropdowns
- Real-time prediction
- Uses the **same preprocessing pipeline** as training
- Ethical disclaimer included

### Input Parameters
- Adult Mortality  
- Infant Deaths  
- Under-Five Deaths  
- Alcohol Consumption  
- Immunization Coverage (Polio, Hepatitis B, Diphtheria)  
- GDP per Capita  
- BMI  
- HIV/AIDS  
- Schooling  
- Income Composition of Resources  
- Country Status (Developed / Developing)  
- Thinness (Age 1–19 years)

---

## ⚠️ Ethical Disclaimer

- This application uses macro-level country data
- It does NOT predict individual lifespan
- It is NOT medical advice
- Predictions are intended for educational and analytical purposes only.
