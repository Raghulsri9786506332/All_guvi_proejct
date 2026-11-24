"""
Complete setup and run script for DS_NutriClass
This script handles everything: data generation, model training, and app launch
"""
import pandas as pd
import numpy as np
import os
import sys

print("="*70)
print("DS_NutriClass: Food Classification Using Nutritional Data")
print("="*70)

# Step 1: Create directories
print("\n[1/4] Setting up directories...")
os.makedirs('data/raw', exist_ok=True)
os.makedirs('data/processed', exist_ok=True)
os.makedirs('models', exist_ok=True)
os.makedirs('src', exist_ok=True)
os.makedirs('notebooks', exist_ok=True)
print("✓ Directories created")

# Step 2: Generate data
print("\n[2/4] Generating sample nutritional data...")
np.random.seed(42)

def generate_food_data(n_samples=1000):
    categories = []
    data = []
    
    # Fruits
    for _ in range(n_samples // 5):
        categories.append('Fruits')
        data.append({
            'calories': np.random.uniform(30, 100),
            'protein_g': np.random.uniform(0.5, 2),
            'carbs_g': np.random.uniform(10, 25),
            'fat_g': np.random.uniform(0.1, 1),
            'fiber_g': np.random.uniform(1, 5),
            'sugar_g': np.random.uniform(8, 20),
            'sodium_mg': np.random.uniform(0, 10),
            'vitamin_c_mg': np.random.uniform(5, 50)
        })
    
    # Vegetables
    for _ in range(n_samples // 5):
        categories.append('Vegetables')
        data.append({
            'calories': np.random.uniform(15, 60),
            'protein_g': np.random.uniform(1, 4),
            'carbs_g': np.random.uniform(3, 15),
            'fat_g': np.random.uniform(0.1, 0.5),
            'fiber_g': np.random.uniform(1, 6),
            'sugar_g': np.random.uniform(1, 8),
            'sodium_mg': np.random.uniform(5, 100),
            'vitamin_c_mg': np.random.uniform(10, 100)
        })
    
    # Grains
    for _ in range(n_samples // 5):
        categories.append('Grains')
        data.append({
            'calories': np.random.uniform(100, 200),
            'protein_g': np.random.uniform(3, 8),
            'carbs_g': np.random.uniform(20, 45),
            'fat_g': np.random.uniform(0.5, 3),
            'fiber_g': np.random.uniform(2, 8),
            'sugar_g': np.random.uniform(0.5, 5),
            'sodium_mg': np.random.uniform(0, 300),
            'vitamin_c_mg': np.random.uniform(0, 5)
        })
    
    # Proteins
    for _ in range(n_samples // 5):
        categories.append('Proteins')
        data.append({
            'calories': np.random.uniform(150, 350),
            'protein_g': np.random.uniform(15, 35),
            'carbs_g': np.random.uniform(0, 10),
            'fat_g': np.random.uniform(5, 25),
            'fiber_g': np.random.uniform(0, 2),
            'sugar_g': np.random.uniform(0, 2),
            'sodium_mg': np.random.uniform(50, 500),
            'vitamin_c_mg': np.random.uniform(0, 5)
        })
    
    # Dairy
    n_dairy = n_samples - len(data)
    for _ in range(n_dairy):
        categories.append('Dairy')
        data.append({
            'calories': np.random.uniform(60, 180),
            'protein_g': np.random.uniform(5, 12),
            'carbs_g': np.random.uniform(8, 20),
            'fat_g': np.random.uniform(2, 12),
            'fiber_g': np.random.uniform(0, 1),
            'sugar_g': np.random.uniform(8, 18),
            'sodium_mg': np.random.uniform(50, 200),
            'vitamin_c_mg': np.random.uniform(0, 3)
        })
    
    df = pd.DataFrame(data)
    df['category'] = categories
    
    food_names = {
        'Fruits': ['Apple', 'Banana', 'Orange', 'Grapes', 'Strawberry', 'Mango', 'Pineapple'],
        'Vegetables': ['Broccoli', 'Carrot', 'Spinach', 'Tomato', 'Cucumber', 'Lettuce', 'Bell Pepper'],
        'Grains': ['Rice', 'Wheat Bread', 'Oats', 'Quinoa', 'Pasta', 'Corn', 'Barley'],
        'Proteins': ['Chicken Breast', 'Salmon', 'Tofu', 'Eggs', 'Beef', 'Turkey', 'Lentils'],
        'Dairy': ['Milk', 'Yogurt', 'Cheese', 'Butter', 'Cottage Cheese', 'Ice Cream', 'Cream']
    }
    
    df['food_name'] = df['category'].apply(lambda x: np.random.choice(food_names[x]))
    cols = ['food_name', 'category'] + [col for col in df.columns if col not in ['food_name', 'category']]
    df = df[cols]
    df = df.sample(frac=1).reset_index(drop=True)
    
    return df

df = generate_food_data(1000)
df.to_csv('data/raw/nutritional_data.csv', index=False)
print(f"✓ Dataset created: {df.shape[0]} samples, {df['category'].nunique()} categories")
print(f"  Category distribution: {dict(df['category'].value_counts())}")

# Step 3: Train models
print("\n[3/4] Training machine learning models...")
print("This may take a few minutes...")

try:
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler, LabelEncoder
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.svm import SVC
    from sklearn.linear_model import LogisticRegression
    from xgboost import XGBClassifier
    from sklearn.metrics import accuracy_score
    import joblib
    
    # Prepare data
    feature_cols = ['calories', 'protein_g', 'carbs_g', 'fat_g', 
                   'fiber_g', 'sugar_g', 'sodium_mg', 'vitamin_c_mg']
    X = df[feature_cols]
    y = df['category']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Encode labels
    label_encoder = LabelEncoder()
    y_train_encoded = label_encoder.fit_transform(y_train)
    y_test_encoded = label_encoder.transform(y_test)
    
    # Save preprocessors
    joblib.dump(scaler, 'models/scaler.pkl')
    joblib.dump(label_encoder, 'models/label_encoder.pkl')
    print("✓ Preprocessors saved")
    
    # Train models
    models = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
        'XGBoost': XGBClassifier(n_estimators=100, random_state=42, use_label_encoder=False, eval_metric='mlogloss'),
        'SVM': SVC(kernel='rbf', probability=True, random_state=42),
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42, multi_class='multinomial')
    }
    
    results = {}
    for name, model in models.items():
        print(f"  Training {name}...", end=' ')
        model.fit(X_train_scaled, y_train_encoded)
        y_pred = model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test_encoded, y_pred)
        results[name] = accuracy
        
        # Save model
        filename = name.replace(' ', '_').lower()
        joblib.dump(model, f'models/{filename}_model.pkl')
        print(f"Accuracy: {accuracy:.4f} ✓")
    
    # Save results
    results_df = pd.DataFrame(list(results.items()), columns=['Model', 'Accuracy'])
    results_df = results_df.sort_values('Accuracy', ascending=False)
    results_df.to_csv('models/model_comparison.csv', index=False)
    
    print(f"\n✓ All models trained successfully!")
    print(f"  Best model: {results_df.iloc[0]['Model']} ({results_df.iloc[0]['Accuracy']:.4f})")
    
except Exception as e:
    print(f"✗ Error during training: {e}")
    print("Please install required packages: pip install scikit-learn xgboost")
    sys.exit(1)

# Step 4: Launch Streamlit
print("\n[4/4] Launching Streamlit application...")
print("\n" + "="*70)
print("🚀 DS_NutriClass Web Application")
print("="*70)
print("\n📱 The application will open in your browser shortly...")
print("💡 Use the sidebar to navigate between pages")
print("🛑 Press Ctrl+C in the terminal to stop the application\n")
print("="*70)

import subprocess
try:
    subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'app.py'], check=True)
except KeyboardInterrupt:
    print("\n\n✅ Application stopped successfully")
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("Please install streamlit: pip install streamlit")
