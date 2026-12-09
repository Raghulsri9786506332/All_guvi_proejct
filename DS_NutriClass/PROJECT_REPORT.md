# NutriClass: Food Classification Using Nutritional Data
## Project Report

---

## 1. Project Overview

**Project Title:** NutriClass: Food Classification Using Nutritional Data  
**Domain:** Food and Nutrition / Machine Learning  
**Skills:** Data Preprocessing, Feature Engineering, Multi-class Classification, Evaluation Metrics  
**GitHub:** https://github.com/Raghulsri9786506332/All_guvi_proejct/tree/main/DS_NutriClass  

---

## 2. Problem Statement

In the era of increasing dietary awareness, classifying food items based on nutritional attributes is invaluable. This project develops a machine learning model that classifies food into multiple categories using tabular data such as calories, proteins, carbohydrates, fats, and other nutritional metrics. The system accurately labels food types and provides insights into what makes each food category distinct.

**Target Variable:** `Food_Name` — the exact food name (e.g., Chicken, Apple, Milk)  
**Type:** Multi-class Classification (10 classes)

---

## 3. Dataset

| Property | Value |
|----------|-------|
| Dataset | food_nutrition_100x_live |
| Total rows | 75,000 |
| Food classes | 10 |
| Features | 11 nutritional attributes |
| Missing values | 0 (after preprocessing) |
| Duplicates removed | Yes |

### Features (11 Nutritional Attributes):
| Feature | Unit | Description |
|---------|------|-------------|
| Calories | kcal | Energy content |
| Protein | g | Protein content |
| Fat | g | Total fat content |
| Carbs | g | Carbohydrate content |
| Sugar | g | Sugar content |
| Fiber | g | Dietary fiber |
| Sodium | mg | Sodium content |
| Cholesterol | mg | Cholesterol content |
| Glycemic_Index | - | Glycemic index score |
| Water_Content | % | Water percentage |
| Serving_Size | g | Standard serving size |

### Food Classes (10):
Apple, Banana, Chicken, Egg, Milk, Rice, Broccoli, Salmon, Almonds, Yogurt

---

## 4. Approach

### 4.1 Data Understanding and Exploration
- Loaded dataset with 75,000 rows
- Examined class distribution (imbalanced dataset)
- Visualized sample entries to understand inter-class variation
- Checked dataset size, imbalance, and noise levels

### 4.2 Data Preprocessing
- Removed duplicate entries
- Handled missing values using `SimpleImputer` (median strategy)
- Detected and capped outliers using IQR method (1.5 * IQR)
- Normalized features using `StandardScaler`

### 4.3 Feature Engineering
- Encoded class labels using `LabelEncoder`
- Applied `StandardScaler` for normalization
- All 11 features retained (no dimensionality reduction needed — high variance explained)

### 4.4 Model Training
Trained and compared 7 classifiers with 5-fold Stratified Cross-Validation:
- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- XGBoost
- Gradient Boosting Classifier

**Train/Test Split:** 80% training, 20% testing  
**Random seed:** 42 (for reproducibility)

---

## 5. Results

### Model Performance Comparison

| Model | CV Accuracy | CV Std | Test Accuracy | Precision | Recall | F1 Score |
|-------|-------------|--------|---------------|-----------|--------|----------|
| **Random Forest** | **98.99%** | 0.0028 | **98.65%** | **98.85%** | **98.65%** | **98.58%** |
| XGBoost | 97.45% | 0.0036 | 98.08% | 98.16% | 98.08% | 97.99% |
| Gradient Boosting | 96.54% | 0.0084 | 96.92% | 97.08% | 96.92% | 96.85% |
| SVM | 93.94% | 0.0088 | 93.65% | 93.23% | 93.65% | 93.13% |
| Decision Tree | 93.22% | 0.0099 | 93.08% | 94.24% | 93.08% | 93.09% |
| KNN | 95.00% | 0.0124 | 92.69% | 93.30% | 92.69% | 92.51% |
| Logistic Regression | 92.50% | 0.0127 | 92.12% | 92.48% | 92.12% | 91.82% |

### Best Model: Random Forest
- **Test Accuracy: 98.65%**
- **Precision: 98.85%**
- **Recall: 98.65%**
- **F1-Score: 98.58%**
- **CV Accuracy: 98.99% ± 0.0028**

---

## 6. Evaluation Metrics

Each model was evaluated on:
- **Accuracy** — Overall correct predictions
- **Precision** — Weighted average precision across all classes
- **Recall** — Weighted average recall across all classes
- **F1-Score** — Harmonic mean of precision and recall
- **Confusion Matrix** — Per-class prediction analysis
- **Cross-Validation** — 5-fold Stratified K-Fold

---

## 7. Business Use Cases

1. **Smart Dietary Applications** — Recommend food based on nutritional balance
2. **Health Monitoring Tools** — Assist nutritionists in classifying food for diet planning
3. **Food Logging Systems** — Automatically classify user entries in food-tracking apps
4. **Educational Platforms** — Help learners understand food categories via AI
5. **Grocery/Meal Planning Apps** — Auto-suggest replacements within same category

---

## 8. Business Assumption: Real-Time Applicability

The system can be integrated into real-time diet apps:
- User sets nutritional requirements (high-protein, low-fat, etc.)
- Provides the nutrition profile as input
- System instantly predicts the allowed food
- Ensures strict diet compliance with one-to-one mapping

---

## 9. Key Insights

1. **Random Forest outperforms all models** at 98.65% accuracy due to ensemble averaging
2. **XGBoost is a close second** at 98.08% with faster training time
3. **Gradient Boosting performs well** at 96.92% but slowest to train
4. **Logistic Regression** performs surprisingly well (92.12%) showing linear separability in feature space
5. **Calories, Protein, and Fat** are the most important features for classification
6. The dataset has clear nutritional boundaries between food classes enabling high accuracy

---

## 10. Project Deliverables

| Deliverable | Status |
|------------|--------|
| Source Code (Python scripts) | Done |
| Training Script (train_real_data.py) | Done |
| 7 Trained Models (.pkl files) | Done |
| Streamlit Web Application | Done |
| Model Comparison Report (CSV) | Done |
| Project Report (this file) | Done |
| README with setup instructions | Done |
| Git Repository | Done |

---

## 11. How to Run

### Start the App:
```cmd
cd /d "d:\Raghul guvi\All_guvi_proejct\DS_NutriClass"
streamlit run app.py
```
App opens at: http://localhost:8501

### Retrain Models:
```cmd
cd /d "d:\Raghul guvi\All_guvi_proejct\DS_NutriClass"
python train_real_data.py
```
Training time: ~40-60 minutes

---

## 12. Technology Stack

| Technology | Purpose |
|-----------|---------|
| Python 3.13 | Programming language |
| scikit-learn | ML models, preprocessing |
| XGBoost | Gradient boosted trees |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Streamlit | Web application |
| Plotly | Interactive visualizations |
| Joblib | Model serialization |
| Matplotlib/Seaborn | Static visualizations |

---

## 13. Project Guidelines Followed

- Consistent naming conventions and comments
- Git version control with clean commits
- 5-fold cross-validation for model validation
- Random seed = 42 for full reproducibility
- StandardScaler for feature normalization
- SimpleImputer for missing value handling

---

*Report generated: November 2026*  
*GitHub: https://github.com/Raghulsri9786506332/All_guvi_proejct*
