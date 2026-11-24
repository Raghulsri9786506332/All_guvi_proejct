"""
Prediction Module
Target: food_name  (per project spec)
Loads the best available model from the models/ directory.
"""
import os
import numpy as np
import pandas as pd
import joblib

FEATURE_COLS = ['calories', 'protein_g', 'carbs_g', 'fat_g',
                'fiber_g', 'sugar_g', 'sodium_mg', 'vitamin_c_mg']

# Preference order – first file found wins
MODEL_PREFERENCE = [
    'random_forest_model.pkl',
    'gradient_boosting_model.pkl',
    'xgboost_model.pkl',
    'decision_tree_model.pkl',
    'knn_model.pkl',
    'svm_model.pkl',
    'logistic_regression_model.pkl',
]


def _find_model_path(model_dir: str = 'models') -> str:
    for fname in MODEL_PREFERENCE:
        p = os.path.join(model_dir, fname)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(
        f"No trained model found in '{model_dir}'.\n"
        "Run  python src/train_model.py  first."
    )


class FoodClassifier:

    def __init__(self, model_path: str | None = None, model_dir: str = 'models'):
        self.model_dir   = model_dir
        self.model_path  = model_path
        self.model       = None
        self.scaler      = None
        self.label_encoder = None
        self.pca         = None
        self.imputer     = None
        self.feature_names = FEATURE_COLS

    # ------------------------------------------------------------------
    def load_model(self):
        if self.model_path is None:
            self.model_path = _find_model_path(self.model_dir)

        self.model         = joblib.load(self.model_path)
        self.scaler        = joblib.load(os.path.join(self.model_dir, 'scaler.pkl'))
        self.label_encoder = joblib.load(os.path.join(self.model_dir, 'label_encoder.pkl'))

        # load imputer if saved (new pipeline)
        imp_path = os.path.join(self.model_dir, 'imputer.pkl')
        if os.path.exists(imp_path):
            self.imputer = joblib.load(imp_path)
        else:
            self.imputer = None

        pca_path = os.path.join(self.model_dir, 'pca.pkl')
        if os.path.exists(pca_path):
            self.pca = joblib.load(pca_path)

        print("Model loaded : " + os.path.basename(self.model_path))

    # ------------------------------------------------------------------
    def _transform(self, X_raw: np.ndarray) -> np.ndarray:
        X = X_raw.copy()
        if self.imputer:
            X = self.imputer.transform(X)
        X = self.scaler.transform(X)
        if self.pca:
            X = self.pca.transform(X)
        return X

    # ------------------------------------------------------------------
    def predict(self, calories, protein_g, carbs_g, fat_g,
                fiber_g, sugar_g, sodium_mg, vitamin_c_mg):
        if self.model is None:
            self.load_model()

        raw = np.array([[calories, protein_g, carbs_g, fat_g,
                         fiber_g, sugar_g, sodium_mg, vitamin_c_mg]])
        X   = self._transform(raw)

        enc_pred   = self.model.predict(X)[0]
        food_name  = self.label_encoder.inverse_transform([enc_pred])[0]
        proba      = self.model.predict_proba(X)[0]
        confidence = proba[enc_pred]

        return food_name, confidence, proba

    # ------------------------------------------------------------------
    def predict_batch(self, df: pd.DataFrame) -> pd.DataFrame:
        if self.model is None:
            self.load_model()

        X     = self._transform(df[self.feature_names].values)
        enc   = self.model.predict(X)
        names = self.label_encoder.inverse_transform(enc)
        conf  = np.max(self.model.predict_proba(X), axis=1)

        out = df.copy()
        out['predicted_food'] = names
        out['confidence']     = conf
        return out

    # ------------------------------------------------------------------
    def get_feature_importance(self) -> pd.DataFrame | None:
        if self.model is None:
            self.load_model()
        if hasattr(self.model, 'feature_importances_'):
            return (pd.DataFrame({'feature': self.feature_names,
                                  'importance': self.model.feature_importances_})
                    .sort_values('importance', ascending=False)
                    .reset_index(drop=True))
        return None
