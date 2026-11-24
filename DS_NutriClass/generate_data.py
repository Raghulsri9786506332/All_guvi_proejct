"""
Generate synthetic_food_dataset_imbalanced
Target column: food_name (as per project specification)
Imbalanced class distribution to reflect real-world skew
"""
import pandas as pd
import numpy as np
import os

np.random.seed(42)

# Food items with their typical nutritional profiles
# Each food_name IS the target label
FOOD_PROFILES = {
    # --- Fruits (low cal, low protein, mod carbs, low fat, high fiber) ---
    'Apple':          dict(cal=(45,85),   pro=(0.2,0.5), carb=(11,16), fat=(0.1,0.4), fib=(2,4),   sug=(9,13),  sod=(0,5),   vitc=(4,8)),
    'Banana':         dict(cal=(80,110),  pro=(0.9,1.4), carb=(20,28), fat=(0.2,0.5), fib=(2,3.5), sug=(11,18), sod=(0,3),   vitc=(8,12)),
    'Orange':         dict(cal=(40,65),   pro=(0.7,1.1), carb=(10,15), fat=(0.1,0.3), fib=(2,3.5), sug=(9,13),  sod=(0,2),   vitc=(40,60)),
    'Mango':          dict(cal=(55,75),   pro=(0.5,1.0), carb=(13,18), fat=(0.1,0.4), fib=(1.5,3), sug=(11,16), sod=(0,4),   vitc=(25,45)),
    'Strawberry':     dict(cal=(28,40),   pro=(0.5,1.0), carb=(6,9),   fat=(0.2,0.5), fib=(1.5,3), sug=(4,7),   sod=(0,2),   vitc=(55,70)),
    'Grapes':         dict(cal=(60,80),   pro=(0.5,0.8), carb=(15,18), fat=(0.1,0.3), fib=(0.8,1.5),sug=(14,17),sod=(0,3),   vitc=(2,5)),
    'Pineapple':      dict(cal=(45,65),   pro=(0.4,0.8), carb=(11,15), fat=(0.1,0.3), fib=(1,2.5), sug=(9,13),  sod=(0,2),   vitc=(35,55)),

    # --- Vegetables (very low cal, low fat, high vitamins) ---
    'Broccoli':       dict(cal=(28,40),   pro=(2,3.5),   carb=(5,8),   fat=(0.2,0.5), fib=(2.4,3.5),sug=(1,2),  sod=(25,45), vitc=(80,100)),
    'Carrot':         dict(cal=(35,50),   pro=(0.8,1.2), carb=(8,12),  fat=(0.1,0.3), fib=(2.5,3.5),sug=(4,6),  sod=(50,80), vitc=(5,10)),
    'Spinach':        dict(cal=(18,28),   pro=(2,3),     carb=(2,4),   fat=(0.2,0.5), fib=(1.5,2.5),sug=(0.3,1),sod=(65,90), vitc=(25,35)),
    'Tomato':         dict(cal=(16,25),   pro=(0.8,1.2), carb=(3,5),   fat=(0.1,0.3), fib=(1,2),   sug=(2.5,4), sod=(4,10),  vitc=(15,25)),
    'Cucumber':       dict(cal=(10,18),   pro=(0.4,0.8), carb=(2,4),   fat=(0.1,0.2), fib=(0.5,1.5),sug=(1.5,3),sod=(1,5),   vitc=(2,5)),
    'Bell Pepper':    dict(cal=(25,38),   pro=(0.9,1.4), carb=(5,8),   fat=(0.2,0.4), fib=(1.5,2.5),sug=(3,5),  sod=(3,8),   vitc=(90,130)),

    # --- Grains (high carbs, moderate protein, low fat) ---
    'Rice':           dict(cal=(120,145), pro=(2.5,3.5), carb=(27,33), fat=(0.2,0.5), fib=(0.3,1),  sug=(0,0.5), sod=(0,5),   vitc=(0,1)),
    'Wheat Bread':    dict(cal=(240,270), pro=(8,10),    carb=(43,50), fat=(2,4),     fib=(2.5,4.5),sug=(4,7),  sod=(450,550),vitc=(0,1)),
    'Oats':           dict(cal=(360,390), pro=(13,17),   carb=(60,70), fat=(5,8),     fib=(9,11),   sug=(0.5,1.5),sod=(0,5),  vitc=(0,1)),
    'Quinoa':         dict(cal=(110,130), pro=(4,5.5),   carb=(18,22), fat=(1.5,2.5), fib=(2.5,3.5),sug=(0.5,1.5),sod=(5,15), vitc=(0,1)),
    'Pasta':          dict(cal=(155,185), pro=(5,8),     carb=(30,38), fat=(0.8,2),   fib=(1.5,3),  sug=(0.5,2), sod=(0,10),  vitc=(0,1)),
    'Corn':           dict(cal=(85,110),  pro=(3,4),     carb=(18,23), fat=(1,2),     fib=(2,3),    sug=(3,6),   sod=(10,20), vitc=(5,10)),

    # --- Proteins (high protein, low carbs) ---
    'Chicken Breast': dict(cal=(155,180), pro=(28,35),   carb=(0,2),   fat=(3,5),     fib=(0,0.1),  sug=(0,0.5), sod=(65,90), vitc=(0,2)),
    'Salmon':         dict(cal=(180,220), pro=(22,27),   carb=(0,1),   fat=(10,15),   fib=(0,0.1),  sug=(0,0.3), sod=(55,80), vitc=(0,4)),
    'Eggs':           dict(cal=(140,165), pro=(12,14),   carb=(0.5,2), fat=(9,13),    fib=(0,0.1),  sug=(0.3,1), sod=(130,160),vitc=(0,1)),
    'Beef':           dict(cal=(200,280), pro=(25,32),   carb=(0,2),   fat=(12,22),   fib=(0,0.1),  sug=(0,0.5), sod=(65,90), vitc=(0,2)),
    'Tofu':           dict(cal=(70,90),   pro=(7,10),    carb=(1,3),   fat=(3,6),     fib=(0.3,0.8),sug=(0.5,1.5),sod=(10,20),vitc=(0,1)),
    'Lentils':        dict(cal=(110,130), pro=(8,11),    carb=(18,22), fat=(0.3,0.8), fib=(7,10),   sug=(1,3),   sod=(3,10),  vitc=(1,3)),

    # --- Dairy (moderate protein, moderate fat) ---
    'Milk':           dict(cal=(55,70),   pro=(3,4),     carb=(4.5,5.5),fat=(3,5),    fib=(0,0.1),  sug=(4.5,5.5),sod=(40,55), vitc=(0,2)),
    'Yogurt':         dict(cal=(55,75),   pro=(4,6),     carb=(6,9),   fat=(0.5,4),   fib=(0,0.1),  sug=(5,8),   sod=(40,65), vitc=(0,2)),
    'Cheese':         dict(cal=(330,420), pro=(22,28),   carb=(1,4),   fat=(25,35),   fib=(0,0.1),  sug=(0.3,1.5),sod=(550,700),vitc=(0,1)),
    'Butter':         dict(cal=(700,750), pro=(0.5,1),   carb=(0,1),   fat=(78,84),   fib=(0,0.1),  sug=(0,0.5), sod=(600,750),vitc=(0,1)),
    'Cottage Cheese': dict(cal=(95,115),  pro=(11,14),   carb=(3,5),   fat=(4,7),     fib=(0,0.1),  sug=(2.5,4), sod=(350,450),vitc=(0,1)),
}

# IMBALANCED distribution - some foods appear much more than others
FOOD_COUNTS = {
    'Apple': 180, 'Banana': 160, 'Orange': 90, 'Mango': 60,
    'Strawberry': 40, 'Grapes': 35, 'Pineapple': 30,
    'Broccoli': 150, 'Carrot': 120, 'Spinach': 80, 'Tomato': 100,
    'Cucumber': 50, 'Bell Pepper': 45,
    'Rice': 170, 'Wheat Bread': 90, 'Oats': 60, 'Quinoa': 35,
    'Pasta': 70, 'Corn': 55,
    'Chicken Breast': 200, 'Salmon': 80, 'Eggs': 160, 'Beef': 70,
    'Tofu': 40, 'Lentils': 50,
    'Milk': 140, 'Yogurt': 110, 'Cheese': 60, 'Butter': 25,
    'Cottage Cheese': 45,
}

CATEGORY_MAP = {
    'Apple': 'Fruits', 'Banana': 'Fruits', 'Orange': 'Fruits',
    'Mango': 'Fruits', 'Strawberry': 'Fruits', 'Grapes': 'Fruits', 'Pineapple': 'Fruits',
    'Broccoli': 'Vegetables', 'Carrot': 'Vegetables', 'Spinach': 'Vegetables',
    'Tomato': 'Vegetables', 'Cucumber': 'Vegetables', 'Bell Pepper': 'Vegetables',
    'Rice': 'Grains', 'Wheat Bread': 'Grains', 'Oats': 'Grains',
    'Quinoa': 'Grains', 'Pasta': 'Grains', 'Corn': 'Grains',
    'Chicken Breast': 'Proteins', 'Salmon': 'Proteins', 'Eggs': 'Proteins',
    'Beef': 'Proteins', 'Tofu': 'Proteins', 'Lentils': 'Proteins',
    'Milk': 'Dairy', 'Yogurt': 'Dairy', 'Cheese': 'Dairy',
    'Butter': 'Dairy', 'Cottage Cheese': 'Dairy',
}


def sample_food(food_name, n):
    p = FOOD_PROFILES[food_name]
    rows = []
    for _ in range(n):
        rows.append({
            'food_name':    food_name,
            'category':     CATEGORY_MAP[food_name],
            'calories':     round(np.random.uniform(*p['cal']), 2),
            'protein_g':    round(np.random.uniform(*p['pro']), 2),
            'carbs_g':      round(np.random.uniform(*p['carb']), 2),
            'fat_g':        round(np.random.uniform(*p['fat']), 2),
            'fiber_g':      round(np.random.uniform(*p['fib']), 2),
            'sugar_g':      round(np.random.uniform(*p['sug']), 2),
            'sodium_mg':    round(np.random.uniform(*p['sod']), 2),
            'vitamin_c_mg': round(np.random.uniform(*p['vitc']), 2),
        })
    return rows


def generate_imbalanced_dataset():
    all_rows = []
    for food, count in FOOD_COUNTS.items():
        all_rows.extend(sample_food(food, count))

    df = pd.DataFrame(all_rows)

    # Inject ~3% missing values to make preprocessing realistic
    rng = np.random.default_rng(42)
    n_missing = int(0.03 * len(df) * 8)   # 8 numeric cols
    num_cols = ['calories','protein_g','carbs_g','fat_g','fiber_g','sugar_g','sodium_mg','vitamin_c_mg']
    for _ in range(n_missing):
        r = rng.integers(0, len(df))
        c = rng.choice(num_cols)
        df.at[r, c] = np.nan

    # Inject ~1% duplicate rows
    n_dups = int(0.01 * len(df))
    dup_idx = rng.choice(len(df), n_dups, replace=False)
    df = pd.concat([df, df.iloc[dup_idx]], ignore_index=True)

    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    return df


if __name__ == "__main__":
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    os.makedirs('src', exist_ok=True)
    os.makedirs('notebooks', exist_ok=True)

    print("Generating synthetic_food_dataset_imbalanced ...")
    df = generate_imbalanced_dataset()

    out = 'data/raw/synthetic_food_dataset_imbalanced.csv'
    df.to_csv(out, index=False)

    print(f"Saved → {out}  |  shape: {df.shape}")
    print(f"\nClass distribution (food_name):\n{df['food_name'].value_counts().to_string()}")
    print(f"\nCategory distribution:\n{df['category'].value_counts().to_string()}")
    print(f"\nMissing values per column:\n{df.isnull().sum().to_string()}")
    print(f"\nDuplicate rows: {df.duplicated().sum()}")
    print(f"\nSample rows:\n{df.head(5).to_string()}")
