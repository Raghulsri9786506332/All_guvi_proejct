"""
Data Preprocessing Module
Handles: missing values, duplicates, outliers, scaling, encoding, PCA
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
import joblib
import os


FEATURE_COLS = ['calories', 'protein_g', 'carbs_g', 'fat_g',
                'fiber_g', 'sugar_g', 'sodium_mg', 'vitamin_c_mg']


class DataPreprocessor:

    def __init__(self):
        self.scaler        = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.pca           = None          # set only if use_pca=True
        self.feature_names = FEATURE_COLS
        self.pca_components = None

    # ------------------------------------------------------------------
    # 1. Clean
    # ------------------------------------------------------------------
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        before = len(df)

        # Drop duplicates
        df.drop_duplicates(inplace=True)
        print(f"  Duplicates removed : {before - len(df)}")

        # Impute missing values with column median
        missing_before = df[FEATURE_COLS].isnull().sum().sum()
        for col in FEATURE_COLS:
            if df[col].isnull().any():
                df[col].fillna(df[col].median(), inplace=True)
        print(f"  Missing values imputed : {missing_before}")

        # Cap outliers (IQR method) on numeric features
        capped = 0
        for col in FEATURE_COLS:
            Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
            IQR = Q3 - Q1
            lo, hi = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
            before_col = ((df[col] < lo) | (df[col] > hi)).sum()
            df[col] = df[col].clip(lower=lo, upper=hi)
            capped += before_col
        print(f"  Outlier values capped  : {capped}")

        return df

    # ------------------------------------------------------------------
    # 2. Split + scale + encode  (+optional PCA)
    # ------------------------------------------------------------------
    def prepare_data(self, X: pd.DataFrame, y: pd.Series,
                     test_size: float = 0.2, random_state: int = 42,
                     use_pca: bool = False, n_components: int = 6):

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=y
        )
        print(f"  Train / Test split  : {len(X_train)} / {len(X_test)}")

        # Scale
        X_train_sc = self.scaler.fit_transform(X_train)
        X_test_sc  = self.scaler.transform(X_test)

        # Optional PCA
        if use_pca:
            self.pca = PCA(n_components=n_components, random_state=random_state)
            X_train_sc = self.pca.fit_transform(X_train_sc)
            X_test_sc  = self.pca.transform(X_test_sc)
            self.pca_components = self.pca.explained_variance_ratio_
            print(f"  PCA variance explained : {self.pca_components.sum():.3f}")

        # Encode labels
        y_train_enc = self.label_encoder.fit_transform(y_train)
        y_test_enc  = self.label_encoder.transform(y_test)

        return X_train_sc, X_test_sc, y_train_enc, y_test_enc

    # ------------------------------------------------------------------
    # 3. Persist / restore
    # ------------------------------------------------------------------
    def save(self, path: str = 'models'):
        os.makedirs(path, exist_ok=True)
        joblib.dump(self.scaler,        os.path.join(path, 'scaler.pkl'))
        joblib.dump(self.label_encoder, os.path.join(path, 'label_encoder.pkl'))
        if self.pca:
            joblib.dump(self.pca,       os.path.join(path, 'pca.pkl'))
        print(f"  Preprocessors saved → {path}/")

    def load(self, path: str = 'models'):
        self.scaler        = joblib.load(os.path.join(path, 'scaler.pkl'))
        self.label_encoder = joblib.load(os.path.join(path, 'label_encoder.pkl'))
        pca_path = os.path.join(path, 'pca.pkl')
        if os.path.exists(pca_path):
            self.pca = joblib.load(pca_path)
        print("  Preprocessors loaded.")

    # ------------------------------------------------------------------
    # Legacy aliases kept for backward compatibility
    # ------------------------------------------------------------------
    def save_preprocessors(self, path='models'):
        self.save(path)

    def load_preprocessors(self, path='models'):
        self.load(path)

    def get_category_mapping(self):
        return dict(enumerate(self.label_encoder.classes_))
