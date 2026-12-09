# -*- coding: utf-8 -*-
"""
Prediction Module
Target   : Food_Name  (10 food classes, real dataset 75k rows)
Features : 11 nutritional attributes
"""
import os
import numpy as np
import pandas as pd
import joblib

FEATURE_COLS = ['Calories', 'Protein', 'Fat', 'Carbs', 'Sugar',
                'Fiber', 'Sodium', 'Cholesterol', 'Glycemic_Index',
                'Water_Content', 'Serving_Size']

MODEL_PREFERENCE = [
    'random_forest_model.pkl',
    'xgboost_model.pkl',
    'gradient_boosting_model.pkl',
    'svm_model.pkl',
    'decision_tree_model.pkl',
    'knn_model.pkl',
    'logistic_regression_model.pkl',
]


def _find_model_path(model_dir: str = 'models') -> str:
    for fname in MODEL_PREFERENCE:
        p = os.path.join(model_dir, fname)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(
        f"No trained model found in '{model_dir}'.\n"
        "Run  python train_real_data.py  first."
    )


class FoodClassifier:

    def __init__(self, model_path=None, model_dir='models'):
        self.model_dir     = model_dir
        self.model_path    = model_path
        self.model         = None
        self.scaler        = None
        self.label_encoder = None
        self.imputer       = None
        self.feature_names = FEATURE_COLS

    def load_model(self):
        if self.model_path is None:
            self.model_path = _find_model_path(self.model_dir)

        self.model         = joblib.load(self.model_path)
        self.scaler        = joblib.load(os.path.join(self.model_dir, 'scaler.pkl'))
        self.label_encoder = joblib.load(os.path.join(self.model_dir, 'label_encoder.pkl'))

        imp_path = os.path.join(self.model_dir, 'imputer.pkl')
        self.imputer = joblib.load(imp_path) if os.path.exists(imp_path) else None

        # Sync feature_names length with the model's actual number of features
        if hasattr(self.model, 'n_features_in_'):
            n = self.model.n_features_in_
            if n != len(self.feature_names):
                print(f"Warning: model expects {n} features, feature_names has {len(self.feature_names)}. Trimming.")
                self.feature_names = self.feature_names[:n]

        print("Model loaded: " + os.path.basename(self.model_path))

    def _transform(self, X_raw):
        X = X_raw.copy().astype(float)
        if self.imputer:
            X = self.imputer.transform(X)
        return self.scaler.transform(X)

    def predict_raw(self, X_raw):
        """Predict from a numpy array (1 x n_features)."""
        if self.model is None:
            self.load_model()
        X         = self._transform(X_raw)
        enc_pred  = self.model.predict(X)[0]
        food_name = self.label_encoder.inverse_transform([enc_pred])[0]
        proba     = self.model.predict_proba(X)[0]
        confidence = proba[enc_pred]
        return food_name, confidence, proba

    def predict(self, *args):
        """Predict from individual feature values (11 positional args)."""
        raw = np.array([list(args)])
        return self.predict_raw(raw)

    def predict_batch(self, df):
        """Predict from a DataFrame with FEATURE_COLS columns."""
        if self.model is None:
            self.load_model()
        X    = self._transform(df[self.feature_names].values)
        enc  = self.model.predict(X)
        names = self.label_encoder.inverse_transform(enc)
        conf  = np.max(self.model.predict_proba(X), axis=1)
        out  = df.copy()
        out['predicted_food'] = names
        out['confidence']     = conf
        return out

    def get_feature_importance(self):
        if self.model is None:
            self.load_model()
        if hasattr(self.model, 'feature_importances_'):
            imp = self.model.feature_importances_
            # match feature names length to actual importances length
            feat = self.feature_names[:len(imp)]
            return (pd.DataFrame({
                'feature':    feat,
                'importance': imp
            }).sort_values('importance', ascending=False).reset_index(drop=True))
        return None
