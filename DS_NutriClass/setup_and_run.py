"""
Setup and run script for DS_NutriClass project
"""
import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and display status"""
    print(f"\n{'='*60}")
    print(f"{description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(e.stderr)
        return False

def main():
    """Main setup and run function"""
    print("="*60)
    print("DS_NutriClass - Food Classification Project Setup")
    print("="*60)
    
    # Check Python version
    print(f"\nPython version: {sys.version}")
    
    # Step 1: Install requirements
    print("\n[1/4] Installing required packages...")
    if not run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing Dependencies"
    ):
        print("⚠️ Warning: Some packages may not have installed correctly")
    
    # Step 2: Generate data
    print("\n[2/4] Generating sample nutritional data...")
    if not run_command(
        f"{sys.executable} generate_data.py",
        "Generating Dataset"
    ):
        print("❌ Failed to generate data")
        return
    
    # Step 3: Train models
    print("\n[3/4] Training machine learning models...")
    if not run_command(
        f"{sys.executable} src/train_model.py",
        "Training Models"
    ):
        print("❌ Failed to train models")
        return
    
    # Step 4: Launch Streamlit app
    print("\n[4/4] Launching Streamlit application...")
    print("\n" + "="*60)
    print("🚀 Starting DS_NutriClass Web Application")
    print("="*60)
    print("\nThe application will open in your browser shortly...")
    print("Press Ctrl+C to stop the application\n")
    
    try:
        subprocess.run(
            f"{sys.executable} -m streamlit run app.py",
            shell=True,
            check=True
        )
    except KeyboardInterrupt:
        print("\n\n✅ Application stopped successfully")
    except Exception as e:
        print(f"\n❌ Error running Streamlit: {e}")

if __name__ == "__main__":
    main()
