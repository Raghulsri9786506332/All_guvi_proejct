"""
Full pipeline: generate data → train all 7 models
Run from anywhere: python run_pipeline.py
"""
import os, sys

# Always work from project root
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

print(f"Working directory: {ROOT}\n")

# ── Step 1: Generate dataset ──────────────────────────────────────────
print("=" * 65)
print("STEP 1 / 2  –  Generating synthetic_food_dataset_imbalanced")
print("=" * 65)
exec(open(os.path.join(ROOT, 'generate_data.py')).read())

# ── Step 2: Train all 7 models ────────────────────────────────────────
print("\n" + "=" * 65)
print("STEP 2 / 2  –  Training 7 classifiers")
print("=" * 65)
from src.train_model import main as train_main
train_main()

print("\n" + "=" * 65)
print("PIPELINE COMPLETE  –  Run:  streamlit run app.py")
print("=" * 65)
