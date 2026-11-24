import sys
print(f"Python: {sys.version}")
print(f"Path: {sys.executable}")

pkgs = ['pandas','numpy','sklearn','xgboost','streamlit','plotly','joblib']
for p in pkgs:
    try:
        m = __import__(p if p != 'sklearn' else 'sklearn')
        print(f"  OK  {p}")
    except Exception as e:
        print(f"  FAIL {p}: {e}")
