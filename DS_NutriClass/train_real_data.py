# -*- coding: utf-8 -*-
"""
Standalone training script – run from any directory.
python run_train.py

Trains 7 classifiers as per project specification:
  Logistic Regression, Decision Tree, Random Forest,
  KNN, SVM, XGBoost, Gradient Boosting
"""
import os, sys, traceback
import warnings
warnings.filterwarnings('ignore')

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                              f1_score, classification_report, confusion_matrix)
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.pipeline import Pipeline
import joblib

print("All packages imported OK")

# ── 1. Load dataset ───────────────────────────────────────────────────────
DATA_PATH = r'd:\\Raghul guvi\\All_guvi_proejct\\NutriClass-Food-Classification-Using-Nutritional-Data\\data\\raw\\food_nutrition_100x_live (1).csv'
print("\nLoading", DATA_PATH)
df = pd.read_csv(DATA_PATH)
print("Shape:", df.shape)
print("Food classes:", df['Food_Name'].nunique())
print("Missing values:", df.isnull().sum().sum())
print("Duplicates:", df.duplicated().sum())

# ── 2. Preprocess ─────────────────────────────────────────────────────────
print("\nPreprocessing ...")

# Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

FEAT = ['Calories', 'Protein', 'Fat', 'Carbs', 'Sugar', 'Fiber', 'Sodium', 'Cholesterol', 'Glycemic_Index', 'Water_Content', 'Serving_Size']

# Impute missing with median (using SimpleImputer to get a clean numpy array)
imputer = SimpleImputer(strategy='median')
X_imp = imputer.fit_transform(df[FEAT])
df_feat = pd.DataFrame(X_imp, columns=FEAT)

# Cap outliers (IQR) on the imputed data
for col in FEAT:
    Q1, Q3 = df_feat[col].quantile(0.25), df_feat[col].quantile(0.75)
    IQR = Q3 - Q1
    df_feat[col] = df_feat[col].clip(Q1 - 1.5*IQR, Q3 + 1.5*IQR)

X = df_feat.values          # numpy array – guaranteed no NaN
y = df['Food_Name'].to_numpy(dtype=str)   # plain numpy string array

print("After cleaning:", df.shape)
print("NaN in X after impute:", np.isnan(X).sum())

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# Scale
scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

# Encode labels
le = LabelEncoder()
y_train_enc = le.fit_transform(y_train)
y_test_enc  = le.transform(y_test)

os.makedirs(os.path.join(ROOT, 'models'), exist_ok=True)
joblib.dump(scaler,   os.path.join(ROOT, 'models', 'scaler.pkl'))
joblib.dump(le,       os.path.join(ROOT, 'models', 'label_encoder.pkl'))
joblib.dump(imputer,  os.path.join(ROOT, 'models', 'imputer.pkl'))
print("Preprocessors saved.  Train:", len(X_train), " Test:", len(X_test))

# ── 3. Models ─────────────────────────────────────────────────────────────
MODELS = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42,
                                               solver='lbfgs'),
    'Decision Tree':       DecisionTreeClassifier(max_depth=12, random_state=42),
    'Random Forest':       RandomForestClassifier(n_estimators=200, max_depth=15,
                                                   random_state=42, n_jobs=-1),
    'KNN':                 KNeighborsClassifier(n_neighbors=7),
    'SVM':                 SVC(kernel='rbf', C=1.0, probability=True, random_state=42),
    'XGBoost':             XGBClassifier(n_estimators=200, max_depth=6, learning_rate=0.1,
                                          random_state=42,
                                          eval_metric='mlogloss', verbosity=0),
    'Gradient Boosting':   GradientBoostingClassifier(n_estimators=200, max_depth=5,
                                                        learning_rate=0.1, random_state=42),
}

results  = []
skf      = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

print("\n" + "="*65)
print("TRAINING 7 MODELS")
print("="*65)

for name, model in MODELS.items():
    print("\n--- " + name + " ---")
    try:
        # Cross-validation
        cv_scores = cross_val_score(model, X_train_sc, y_train_enc,
                                     cv=skf, scoring='accuracy', n_jobs=-1)
        cv_mean, cv_std = cv_scores.mean(), cv_scores.std()
        print("  CV Accuracy:", round(cv_mean,4), "+-", round(cv_std,4))

        # Fit on full training set
        model.fit(X_train_sc, y_train_enc)

        # Test metrics
        y_pred = model.predict(X_test_sc)
        acc  = accuracy_score(y_test_enc, y_pred)
        prec = precision_score(y_test_enc, y_pred, average='weighted', zero_division=0)
        rec  = recall_score(y_test_enc,   y_pred, average='weighted', zero_division=0)
        f1   = f1_score(y_test_enc,       y_pred, average='weighted', zero_division=0)

        print("  Accuracy :", round(acc, 4))
        print("  Precision:", round(prec,4), " Recall:", round(rec,4), " F1:", round(f1,4))
        print("\n  Classification Report:")
        print(classification_report(y_test_enc, y_pred,
                                     target_names=le.classes_, zero_division=0))
        print("  Confusion Matrix:")
        print(confusion_matrix(y_test_enc, y_pred))

        # Save model
        fname = name.lower().replace(' ', '_') + '_model.pkl'
        joblib.dump(model, os.path.join(ROOT, 'models', fname))
        print("  Saved -> models/" + fname)

        results.append({'Model': name,
                        'CV_Accuracy': round(cv_mean,4), 'CV_Std': round(cv_std,4),
                        'Test_Accuracy': round(acc,4), 'Precision': round(prec,4),
                        'Recall': round(rec,4), 'F1': round(f1,4)})

    except Exception as e:
        print("  ERROR:", e)
        traceback.print_exc()

# ── 4. Summary ────────────────────────────────────────────────────────────
if not results:
    print("\nNo models completed successfully.")
    sys.exit(1)

print("\n" + "="*65)
print("RESULTS SUMMARY")
print("="*65)
df_res = pd.DataFrame(results).sort_values('Test_Accuracy', ascending=False)
print(df_res.to_string(index=False))
df_res.to_csv(os.path.join(ROOT, 'models', 'model_comparison.csv'), index=False)

best = df_res.iloc[0]
print("\nBest Model :", best['Model'], " (Test Accuracy =", best['Test_Accuracy'], ")")
print("Run:  streamlit run app.py")

