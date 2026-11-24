@echo off
echo ============================================================
echo DS_NutriClass - Food Classification System
echo ============================================================
echo.

echo [Step 1/4] Installing dependencies...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Warning: Some packages may not have installed correctly
)

echo.
echo [Step 2/4] Generating sample data...
python generate_data.py
if errorlevel 1 (
    echo Error: Failed to generate data
    pause
    exit /b 1
)

echo.
echo [Step 3/4] Training models...
python src\train_model.py
if errorlevel 1 (
    echo Error: Failed to train models
    pause
    exit /b 1
)

echo.
echo [Step 4/4] Launching web application...
echo ============================================================
echo Starting Streamlit Application...
echo The app will open in your browser shortly.
echo Press Ctrl+C to stop the application
echo ============================================================
echo.

python -m streamlit run app.py

pause
