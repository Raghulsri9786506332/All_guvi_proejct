"""
Data Loading Module
Default dataset: synthetic_food_dataset_imbalanced.csv
Target column  : food_name
"""
import pandas as pd
import os

FEATURE_COLS = ['calories', 'protein_g', 'carbs_g', 'fat_g',
                'fiber_g', 'sugar_g', 'sodium_mg', 'vitamin_c_mg']
TARGET_COL   = 'food_name'


class DataLoader:

    def __init__(self, data_path: str = 'data/raw/synthetic_food_dataset_imbalanced.csv'):
        self.data_path = data_path
        self.df: pd.DataFrame | None = None

    def load_data(self) -> pd.DataFrame:
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(
                f"Dataset not found: {self.data_path}\n"
                "Run  python generate_data.py  first."
            )
        self.df = pd.read_csv(self.data_path)
        print(f"Data loaded  → {self.df.shape[0]} rows, {self.df.shape[1]} cols")
        return self.df

    def get_features_and_target(self):
        if self.df is None:
            self.load_data()
        X = self.df[FEATURE_COLS]
        y = self.df[TARGET_COL]
        return X, y

    def get_data_info(self):
        if self.df is None:
            self.load_data()
        print("\n" + "="*55)
        print("DATASET INFO")
        print("="*55)
        print(f"Shape   : {self.df.shape}")
        print(f"Columns : {list(self.df.columns)}")
        print(f"\nMissing values:\n{self.df.isnull().sum()}")
        print(f"\nClass distribution (food_name):\n{self.df[TARGET_COL].value_counts().to_string()}")
        print(f"\nCategory distribution:\n{self.df['category'].value_counts().to_string()}")
        print(f"\nBasic stats:\n{self.df[FEATURE_COLS].describe().to_string()}")
