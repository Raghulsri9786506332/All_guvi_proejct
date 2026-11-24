"""
Model Training Module
Trains 7 classifiers as per project specification:
  Logistic Regression, Decision Tree, Random Forest,
  K-Nearest Neighbors, SVM, XGBoost, Gradient Boosting
Evaluation: Accuracy, Precision, Recall, F1, Confusion Matrix
Validation : Stratified 5-fold cross-validation
"""
import os, sys
import pandas as pd
import numpy as np
from sklearn.linear_model  import LogisticRegression
from sklearn.tree          import DecisionTreeClassifier
from sklearn.ensemble      import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neighbors     import KNeighborsClassifier
from sklearn.svm           import SVC
from xgboost               import XGBClassifier
from sklearn.metrics       import (accuracy_score, precision_score, recall_score,
                                   f1_score, classification_report, confusion_matrix)
from sklearn.model_selection import StratifiedKFold, cross_val_score
import joblib
import warnings
warnings.filterwarnings('ignore')

# Allow running from project root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.data_loader  import DataLoader
from src.preprocessor import DataPreprocessor


# ── Model definitions ───────────────────────────────────────────────────
def get_models():
    return {
        'Logistic Regression':    LogisticRegression(max_iter=1000, random_state=42, solver='lbfgs'),
        'Decision Tree':          DecisionTreeClassifier(max_depth=12, random_state=42),
        'Random Forest':          RandomForestClassifier(n_estimators=200, max_depth=15,
                                                          random_state=42, n_jobs=-1),
        'KNN':                    KNeighborsClassifier(n_neighbors=7, metric='euclidean'),
        'SVM':                    SVC(kernel='rbf', C=1.0, probability=True, random_state=42),
        'XGBoost':                XGBClassifier(n_estimators=200, max_depth=6, learning_rate=0.1,
                                                 random_state=42,
                                                 eval_metric='mlogloss', verbosity=0),
        'Gradient Boosting':      GradientBoostingClassifier(n_estimators=200, max_depth=5,
                                                               learning_rate=0.1, random_state=42),
    }


# ── Helpers ──────────────────────────────────────────────────────────────
def evaluate(model, X_test, y_test, label_encoder):
    y_pred = model.predict(X_test)
    return {
        'accuracy':  round(accuracy_score(y_test, y_pred),  4),
        'precision': round(precision_score(y_test, y_pred, average='weighted', zero_division=0), 4),
        'recall':    round(recall_score(y_test, y_pred,    average='weighted', zero_division=0), 4),
        'f1':        round(f1_score(y_test, y_pred,        average='weighted', zero_division=0), 4),
        'y_pred':    y_pred,
        'cm':        confusion_matrix(y_test, y_pred),
        'report':    classification_report(y_test, y_pred,
                                           target_names=label_encoder.classes_,
                                           zero_division=0),
    }


def cross_validate(model, X_train, y_train, cv=5):
    skf    = StratifiedKFold(n_splits=cv, shuffle=True, random_state=42)
    scores = cross_val_score(model, X_train, y_train, cv=skf,
                             scoring='accuracy', n_jobs=-1)
    return scores.mean(), scores.std()


# ── Main training pipeline ───────────────────────────────────────────────
def main():
    print("=" * 65)
    print("NutriClass – Food Classification Model Training")
    print("=" * 65)

    # 1. Load
    print("\n[1/4] Loading dataset ...")
    loader = DataLoader()
    df     = loader.load_data()
    X, y   = loader.get_features_and_target()

    # 2. Preprocess
    print("\n[2/4] Preprocessing ...")
    prep = DataPreprocessor()
    df   = prep.clean_data(df)

    # re-extract after cleaning (duplicates removed)
    from src.data_loader import FEATURE_COLS, TARGET_COL
    X = df[FEATURE_COLS]
    y = df[TARGET_COL]

    X_train, X_test, y_train, y_test = prep.prepare_data(X, y, use_pca=False)
    prep.save()

    # 3. Train + evaluate
    print("\n[3/4] Training & evaluating 7 models ...")
    models   = get_models()
    results  = {}
    best_name, best_score, best_model = None, 0, None

    for name, model in models.items():
        print(f"\n  ── {name}")

        # Cross-validation
        cv_mean, cv_std = cross_validate(model, X_train, y_train)
        print(f"     CV accuracy : {cv_mean:.4f} ± {cv_std:.4f}")

        # Fit on full train set
        model.fit(X_train, y_train)

        # Test-set metrics
        m = evaluate(model, X_test, y_test, prep.label_encoder)
        m['cv_mean'] = round(cv_mean, 4)
        m['cv_std']  = round(cv_std,  4)
        results[name] = m

        print(f"     Accuracy  : {m['accuracy']}")
        print(f"     Precision : {m['precision']}")
        print(f"     Recall    : {m['recall']}")
        print(f"     F1-score  : {m['f1']}")
        print(f"\n     Classification Report:\n{m['report']}")

        if m['accuracy'] > best_score:
            best_score = m['accuracy']
            best_name  = name
            best_model = model

    # 4. Save
    print("\n[4/4] Saving models ...")
    os.makedirs('models', exist_ok=True)
    for name, model in models.items():
        fname = name.lower().replace(' ', '_') + '_model.pkl'
        joblib.dump(model, os.path.join('models', fname))
        print(f"  Saved → models/{fname}")

    # Save comparison CSV
    rows = []
    for name, m in results.items():
        rows.append({'Model': name,
                     'CV_Accuracy': m['cv_mean'], 'CV_Std': m['cv_std'],
                     'Test_Accuracy': m['accuracy'], 'Precision': m['precision'],
                     'Recall': m['recall'], 'F1': m['f1']})
    df_res = pd.DataFrame(rows).sort_values('Test_Accuracy', ascending=False)
    df_res.to_csv('models/model_comparison.csv', index=False)

    print("\n" + "=" * 65)
    print("TRAINING COMPLETE")
    print("=" * 65)
    print(f"\nModel Comparison:\n{df_res.to_string(index=False)}")
    print(f"\n✅ Best Model : {best_name}  (Test Accuracy = {best_score:.4f})")
    print("   Run  streamlit run app.py  to launch the web app.")


if __name__ == '__main__':
    main()
