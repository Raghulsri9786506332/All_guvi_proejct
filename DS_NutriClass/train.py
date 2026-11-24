"""Simple training script"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

print("="*70)
print("Training Food Classification Models")
print("="*70)

# Load data
print("\nLoading data...")
df = pd.read_csv('data/raw/nutritional_data.csv')
print(f"Data loaded: {df.shape}")

# Prepare features
feature_cols = ['calories', 'protein_g', 'carbs_g', 'fat_g', 
               'fiber_g', 'sugar_g', 'sodium_mg', 'vitamin_c_mg']
X = df[feature_cols]
y = df['category']

# Split data
print("\nSplitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"Train: {X_train.shape[0]}, Test: {X_test.shape[0]}")

# Scale features
print("\nScaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Encode labels
print("Encoding labels...")
label_encoder = LabelEncoder()
y_train_encoded = label_encoder.fit_transform(y_train)
y_test_encoded = label_encoder.transform(y_test)

# Save preprocessors
os.makedirs('models', exist_ok=True)
joblib.dump(scaler, 'models/scaler.pkl')
joblib.dump(label_encoder, 'models/label_encoder.pkl')
print("✓ Preprocessors saved")

# Train models
print("\n" + "="*70)
print("Training Models")
print("="*70)

models = {
    'random_forest': RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1),
    'xgboost': XGBClassifier(n_estimators=100, max_depth=6, random_state=42, use_label_encoder=False, eval_metric='mlogloss'),
    'svm': SVC(kernel='rbf', C=1.0, probability=True, random_state=42),
    'logistic_regression': LogisticRegression(max_iter=1000, random_state=42, multi_class='multinomial')
}

results = []

for name, model in models.items():
    print(f"\n{name.replace('_', ' ').title()}")
    print("-" * 40)
    
    # Train
    model.fit(X_train_scaled, y_train_encoded)
    
    # Predict
    y_pred = model.predict(X_test_scaled)
    
    # Evaluate
    accuracy = accuracy_score(y_test_encoded, y_pred)
    print(f"Accuracy: {accuracy:.4f}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(y_test_encoded, y_pred, target_names=label_encoder.classes_))
    
    # Save model
    filename = f'models/{name}_model.pkl'
    joblib.dump(model, filename)
    print(f"✓ Model saved: {filename}")
    
    results.append({'Model': name, 'Accuracy': accuracy})

# Save results
results_df = pd.DataFrame(results)
results_df = results_df.sort_values('Accuracy', ascending=False)
results_df.to_csv('models/model_comparison.csv', index=False)

print("\n" + "="*70)
print("Training Complete!")
print("="*70)
print("\nModel Performance Summary:")
print(results_df.to_string(index=False))
print(f"\nBest Model: {results_df.iloc[0]['Model']} ({results_df.iloc[0]['Accuracy']:.4f})")
print("\n✅ All models saved to 'models/' directory")
