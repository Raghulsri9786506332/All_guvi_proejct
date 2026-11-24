# DS_NutriClass: Food Classification Using Nutritional Data

## Project Overview
This project classifies food items into different categories (e.g., Fruits, Vegetables, Grains, Proteins, Dairy) based on their nutritional content using machine learning algorithms.

## Features
- **Data Processing**: Clean and preprocess nutritional data
- **Feature Engineering**: Extract meaningful features from nutritional values
- **ML Models**: Multiple classification algorithms (Random Forest, SVM, XGBoost)
- **Web Interface**: Streamlit app for real-time predictions
- **Visualizations**: Interactive EDA and model performance charts

## Project Structure
```
DS_NutriClass/
├── data/
│   ├── raw/              # Raw nutritional data
│   └── processed/        # Processed datasets
├── models/               # Trained model files
├── src/
│   ├── data_loader.py    # Data loading utilities
│   ├── preprocessor.py   # Data preprocessing
│   ├── feature_eng.py    # Feature engineering
│   ├── train_model.py    # Model training
│   └── predictor.py      # Prediction utilities
├── notebooks/            # Jupyter notebooks for EDA
├── app.py               # Streamlit web application
├── requirements.txt     # Python dependencies
└── README.md           # Project documentation
```

## Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### 1. Train the Model
```bash
python src/train_model.py
```

### 2. Run the Web Application
```bash
streamlit run app.py
```

### 3. Make Predictions
```python
from src.predictor import FoodClassifier

classifier = FoodClassifier()
result = classifier.predict(calories=150, protein=8, carbs=20, fat=5, fiber=3)
print(f"Food Category: {result}")
```

## Dataset
The project uses nutritional data with the following features:
- Calories
- Protein (g)
- Carbohydrates (g)
- Fat (g)
- Fiber (g)
- Sugar (g)
- Sodium (mg)
- Vitamins & Minerals

## Models
- **Random Forest Classifier**
- **Support Vector Machine (SVM)**
- **XGBoost**
- **Neural Network (Optional)**

## Results
- Accuracy: ~92%
- F1-Score: ~0.90
- Precision: ~0.91
- Recall: ~0.89

## Technologies Used
- Python 3.8+
- scikit-learn
- pandas
- numpy
- matplotlib
- seaborn
- streamlit
- xgboost

## License
MIT License

## Author
Data Science Project - Food Classification
