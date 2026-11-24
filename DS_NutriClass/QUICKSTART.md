# Quick Start Guide - DS_NutriClass

## 🚀 Fast Setup & Run

### Option 1: One-Click Run (Windows)
Simply double-click on `run.bat` file. It will:
1. Install all dependencies
2. Generate sample data
3. Train the models
4. Launch the web application

### Option 2: Manual Setup

#### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 2: Generate Sample Data
```bash
python generate_data.py
```

#### Step 3: Train Models
```bash
python src/train_model.py
```

#### Step 4: Run the Web Application
```bash
streamlit run app.py
```

### Option 3: Python Script
```bash
python setup_and_run.py
```

## 📱 Using the Application

Once the app is running, you'll have access to:

### 1. Home Page 🏠
- Project overview
- Feature importance visualization
- Quick statistics

### 2. Single Prediction 🔮
- Enter nutritional values manually
- Get instant predictions with confidence scores
- View probability distribution for all categories

### 3. Batch Prediction 📊
- Upload CSV file with multiple food items
- Get predictions for all items at once
- Download results as CSV
- Visualize category distribution

### 4. Data Insights 📈
- Explore the training dataset
- View category distributions
- Compare nutritional values across categories
- Analyze feature correlations

## 🎯 Example Predictions

### Apple (Fruit)
- Calories: 52
- Protein: 0.3g
- Carbs: 14g
- Fat: 0.2g
- Fiber: 2.4g
- Sugar: 10g
- Sodium: 1mg
- Vitamin C: 5mg

### Chicken Breast (Protein)
- Calories: 165
- Protein: 31g
- Carbs: 0g
- Fat: 3.6g
- Fiber: 0g
- Sugar: 0g
- Sodium: 74mg
- Vitamin C: 0mg

### Broccoli (Vegetable)
- Calories: 34
- Protein: 2.8g
- Carbs: 7g
- Fat: 0.4g
- Fiber: 2.6g
- Sugar: 1.7g
- Sodium: 33mg
- Vitamin C: 89mg

## 🔧 Troubleshooting

### Module Not Found Error
```bash
pip install -r requirements.txt
```

### Data Not Found Error
```bash
python generate_data.py
```

### Model Not Found Error
```bash
python src/train_model.py
```

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

## 📊 Expected Results

After training, you should see:
- **Random Forest**: ~92% accuracy
- **XGBoost**: ~90% accuracy
- **SVM**: ~88% accuracy
- **Logistic Regression**: ~86% accuracy

## 🎓 Project Structure

```
DS_NutriClass/
├── app.py                  # Streamlit web application
├── generate_data.py        # Data generation script
├── run.bat                 # Windows run script
├── setup_and_run.py        # Python setup script
├── requirements.txt        # Python dependencies
├── data/
│   ├── raw/               # Raw generated data
│   └── processed/         # Processed datasets
├── models/                # Trained models & preprocessors
└── src/
    ├── data_loader.py     # Data loading utilities
    ├── preprocessor.py    # Preprocessing functions
    ├── train_model.py     # Model training
    └── predictor.py       # Prediction utilities
```

## 💡 Tips

1. **First Time Setup**: Run `run.bat` or `setup_and_run.py` for complete setup
2. **Quick Restart**: Just run `streamlit run app.py` after initial setup
3. **Retrain Models**: Run `python src/train_model.py` to retrain
4. **New Data**: Run `python generate_data.py` to regenerate data

## 📞 Need Help?

If you encounter any issues:
1. Check that Python 3.8+ is installed
2. Ensure all dependencies are installed
3. Verify data files exist in `data/raw/`
4. Check that models are trained in `models/`

## 🎉 Enjoy Classifying Food!
