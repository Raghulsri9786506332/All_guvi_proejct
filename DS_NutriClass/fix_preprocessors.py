# -*- coding: utf-8 -*-
"""
Regenerate scaler.pkl and imputer.pkl using the real 11-feature dataset.
Run once: python fix_preprocessors.py
"""
import os, sys
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

DATA_PATH = r'd:\Raghul guvi\All_guvi_proejct\NutriClass-Food-Classification-Using-Nutritional-Data\data\raw\food_nutrition_100x_live (1).csv'

FEAT = ['Calories', 'Protein', 'Fat', 'Carbs', 'Sugar',
        'Fiber', 'Sodium', 'Cholesterol', 'Glycemic_Index',
        'Water_Content', 'Serving_Size']

print("Loading dataset...")
df = pd.read_csv(DATA_PATH)
df = df.drop_duplicates().reset_index(drop=True)
print(f"Shape: {df.shape}")

# Fit imputer on 11 features
imputer = SimpleImputer(strategy='median')
X_imp = imputer.fit_transform(df[FEAT])
df_feat = pd.DataFrame(X_imp, columns=FEAT)

# Cap outliers
for col in FEAT:
    Q1, Q3 = df_feat[col].quantile(0.25), df_feat[col].quantile(0.75)
    IQR = Q3 - Q1
    df_feat[col] = df_feat[col].clip(Q1 - 1.5*IQR, Q3 + 1.5*IQR)

X = df_feat.values
y = df['Food_Name'].to_numpy(dtype=str)

# Fit scaler on 11 features
scaler = StandardScaler()
scaler.fit(X)

# Fit label encoder
le = LabelEncoder()
le.fit(y)

# Save all 3 preprocessors
os.makedirs(os.path.join(ROOT, 'models'), exist_ok=True)
joblib.dump(imputer, os.path.join(ROOT, 'models', 'imputer.pkl'))
joblib.dump(scaler,  os.path.join(ROOT, 'models', 'scaler.pkl'))
joblib.dump(le,      os.path.join(ROOT, 'models', 'label_encoder.pkl'))

print(f"imputer.pkl  -> fitted on {imputer.n_features_in_} features")
print(f"scaler.pkl   -> fitted on {scaler.n_features_in_} features")
print(f"label_encoder -> {len(le.classes_)} classes: {list(le.classes_)}")
print("\nDone! Restart the Streamlit app now.")
