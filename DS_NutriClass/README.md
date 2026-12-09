# NutriClass: Food Classification Using Nutritional Data

> Multi-class food classification using 11 nutritional features and 7 ML models trained on 75,000 real samples.

---

## Quick Start

```cmd
cd /d "d:\Raghul guvi\All_guvi_proejct\DS_NutriClass"
streamlit run app.py
```
Then open: **http://localhost:8501**

Or double-click: `START_PROJECT.bat`

---

## Project Summary

| Property | Value |
|----------|-------|
| Dataset | 75,000 rows, 10 food classes |
| Features | 11 nutritional attributes |
| Best Model | Random Forest (98.65% accuracy) |
| Models Trained | 7 |
| Target | Food_Name (exact food classification) |

---

## Model Results

| Model | Test Accuracy | F1 Score |
|-------|---------------|----------|
| **Random Forest** | **98.65%** | **98.58%** |
| XGBoost | 98.08% | 97.99% |
| Gradient Boosting | 96.92% | 96.85% |
| SVM | 93.65% | 93.13% |
| Decision Tree | 93.08% | 93.09% |
| KNN | 92.69% | 92.51% |
| Logistic Regression | 92.12% | 91.82% |

---

## Features (11 Nutritional Attributes)

Calories, Protein, Fat, Carbs, Sugar, Fiber, Sodium, Cholesterol, Glycemic_Index, Water_Content, Serving_Size

---

## Project Structure

```
DS_NutriClass/
├── app.py                  # Streamlit web application
├── train_real_data.py      # Training script (75k real dataset)
├── PROJECT_REPORT.md       # Full project report
├── requirements.txt        # Dependencies
├── START_PROJECT.bat       # One-click launcher
├── src/
│   ├── predictor.py        # Prediction module
│   ├── preprocessor.py     # Preprocessing module
│   ├── data_loader.py      # Data loading module
│   └── train_model.py      # Model training module
└── models/
    ├── random_forest_model.pkl     (Best - 98.65%)
    ├── xgboost_model.pkl           (98.08%)
    ├── gradient_boosting_model.pkl (96.92%)
    ├── svm_model.pkl               (93.65%)
    ├── decision_tree_model.pkl     (93.08%)
    ├── knn_model.pkl               (92.69%)
    ├── logistic_regression_model.pkl (92.12%)
    ├── scaler.pkl
    ├── imputer.pkl
    ├── label_encoder.pkl
    └── model_comparison.csv
```

---

## Install Dependencies

```cmd
pip install -r requirements.txt
```

---

## Retrain Models

```cmd
cd /d "d:\Raghul guvi\All_guvi_proejct\DS_NutriClass"
python train_real_data.py
```
Takes ~40-60 minutes on 75,000 rows.

---

## Tech Stack

Python | scikit-learn | XGBoost | Streamlit | Pandas | NumPy | Plotly

---

## GitHub

https://github.com/Raghulsri9786506332/All_guvi_proejct
