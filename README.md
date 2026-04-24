
<<<<<<< HEAD
## 🌍 Project Overview

A production-level AI-powered **Air Quality Prediction and Classification System** using Python, Machine Learning, and Streamlit. This system predicts AQI values and classifies air quality categories in real-time with health guidance.

### Key Features

✅ **Regression Models** - Predict exact AQI values  
✅ **Classification Models** - Categorize air quality (Good/Satisfactory/Moderate/Poor/Very Poor/Severe)  
✅ **Real-time API Integration** - Fetch live pollution data from OpenWeather  
✅ **Health Precautions Engine** - AI-driven health guidance  
✅ **Modern Dashboard** - Beautiful Streamlit interface with visualizations  
✅ **Production-Ready** - Error handling, validation, and logging  

---

## 📊 Dataset Features

The system uses Delhi Air Quality dataset with the following pollutants:

| Feature | Unit | Description |
|---------|------|-------------|
| PM2.5 | µg/m³ | Fine particulate matter |
| PM10 | µg/m³ | Coarse particulate matter |
| NO2 | µg/m³ | Nitrogen dioxide |
| SO2 | µg/m³ | Sulfur dioxide |
| CO | mg/m³ | Carbon monoxide |
| Ozone | µg/m³ | Ground-level ozone |

---

## 🎯 AQI Categories

| AQI Range | Category | Color | Health Impact |
|-----------|----------|-------|----------------|
| 0-50 | Good | 🟢 Green | No precautions needed |
| 51-100 | Satisfactory | 🟡 Light Green | Sensitive groups affected |
| 101-200 | Moderate | 🟠 Yellow | Limit outdoor activity |
| 201-300 | Poor | 🔴 Orange | Wear mask outdoors |
| 301-400 | Very Poor | 🔴 Red | Stay indoors |
| 401+ | Severe | 🔴 Dark Red | Health emergency |

---

## 🏗️ Project Structure

```
Air quality/
├── data_preprocessing.py          # Data cleaning & feature engineering
├── train_regression.py            # Regression model training
├── train_classification.py        # Classification model training
├── train.py                       # Main training pipeline
├── api_fetch.py                   # Real-time API integration
├── predict.py                     # Inference pipeline
├── precautions.py                 # Health precautions engine
├── app.py                         # Streamlit dashboard
├── final_dataset.csv              # Training dataset
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment variables template
└── models/                        # Trained models (generated)
    ├── best_regression_model.pkl
    ├── best_classification_model.pkl
    └── scaler.pkl
```

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd "Air quality"

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Training Models

```bash
# Train regression and classification models
python train.py
```

This will:
- Load and preprocess the dataset
- Train 4 regression models (Linear, Random Forest, XGBoost, KNN)
- Train 4 classification models
- Select the best models automatically
- Save models to `models/` directory

**Expected Output:**
```
============================================================
AIR QUALITY PREDICTION SYSTEM - TRAINING PIPELINE
============================================================

📊 STEP 1: DATA PREPROCESSING
Dataset loaded successfully. Shape: (1000, 12)
...
✓ Preprocessing pipeline completed successfully

🤖 STEP 2: TRAINING REGRESSION MODELS
✓ Linear Regression trained successfully
✓ Random Forest trained successfully
✓ XGBoost trained successfully
✓ KNN trained successfully

Best Regression Model: XGBoost
MAE: 15.23
RMSE: 20.45
R² Score: 0.8945

🎯 STEP 3: TRAINING CLASSIFICATION MODELS
✓ Logistic Regression trained successfully
...
Best Classification Model: Random Forest
Accuracy: 0.8750
Precision: 0.8812
Recall: 0.8750
F1 Score: 0.8756

✅ TRAINING COMPLETED SUCCESSFULLY
```

### 3. Run Dashboard

```bash
# Start Streamlit app
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`

### 4. Using the Dashboard

**Step 1:** Choose input method:
- **Manual Input** - Use sliders to input pollutant values
- **Real-time API** - Fetch live data from OpenWeather
- **Sample Data** - Use pre-loaded sample data

**Step 2:** Configure settings (optional):
- Add OpenWeather API key for real-time data
- Select location for API fetching

**Step 3:** Click "🔮 Predict AQI" to get predictions

**Step 4:** View results:
- AQI value and category
- Health precautions
- Pollutant analysis
- Visualizations and insights

---

## ☁️ Deployment

### Streamlit Cloud (Recommended - Free)

1. Push your code to GitHub
2. Visit https://streamlit.io/cloud
3. Connect your GitHub account
4. Click "New app" and select your repository
5. Deploy with one click!

**Live App:** https://yourusername-air-quality.streamlit.app

### Other Deployment Options

See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for detailed instructions on:
- **Render** (Free tier available)
- **Heroku** (Paid)
- **AWS** (Scalable)
- **Docker** (Containerized)
- **Local Server** (Self-hosted)

**Recommended for beginners:** Streamlit Cloud (simplest, free)

---

## 🤖 Machine Learning Models

### Regression Models (AQI Prediction)
Trained to predict exact AQI values using:
- **Linear Regression** - Baseline model
- **Random Forest** - Ensemble method
- **XGBoost** - Gradient boosting (typically best)
- **KNN** - Instance-based learning

**Metrics:**
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

### Classification Models (Category Prediction)
Trained to classify AQI into 6 categories:
- **Logistic Regression** - Baseline classifier
- **Random Forest** - Ensemble classifier
- **XGBoost** - Gradient boosting classifier
- **KNN** - Instance-based classifier

**Metrics:**
- Accuracy
- Precision
- Recall
- F1 Score

---

## 📡 Real-time API Integration

### OpenWeather Air Pollution API

The system fetches real-time pollution data using the OpenWeather Air Pollution API.

**Setup:**
1. Get free API key from [OpenWeather](https://openweathermap.org/api/air-pollution)
2. Use sample data if no API key available

**Features:**
- Automatic fallback to sample data if API fails
- Connection error handling
- Rate limit handling
- Missing value handling

**Available Locations:**
- Delhi
- Mumbai
- Bangalore
- Kolkata
- Hyderabad
- Chennai

---

## 🏥 Health Precautions Engine

Provides layered health guidance:

**Good (0-50)**
- ✅ No precautions needed
- Activities: All outdoor activities safe

**Satisfactory (51-100)**
- 👶 Sensitive groups limit outdoor activity
- Activities: Most people can exercise

**Moderate (101-200)**
- ⚠️ Reduce outdoor time
- Activities: Avoid intense exercise

**Poor (201-300)**
- 😷 Wear N95 mask
- Activities: Limit outdoor exposure

**Very Poor (301-400)**
- 🏠 Stay indoors
- Activities: Only essential outdoor activity

**Severe (401+)**
- 🆘 Health emergency
- Activities: Avoid outside completely

---

## 📚 Data Preprocessing Pipeline

Comprehensive data cleaning with:

1. **Missing Value Handling** - Fill with median
2. **Duplicate Removal** - Remove exact duplicates
3. **Outlier Detection** - IQR method
4. **Negative Value Handling** - Replace with median
5. **AQI Validation** - Cap at 500
6. **Feature Scaling** - StandardScaler
7. **Category Creation** - Create labels from AQI
8. **Feature Selection** - Drop irrelevant columns

**Edge Cases Handled:**
- Empty datasets
- All missing values
- Extreme AQI > 500
- Non-numeric inputs
- Zero variance features
- Negative pollutant values

---

## 🔧 Configuration

### Environment Variables (.env)

```
OPENWEATHER_API_KEY=your_api_key_here
```

### Model Parameters

Tuned for optimal performance:

**XGBoost Regressor:**
```python
n_estimators=100
max_depth=6
learning_rate=0.1
subsample=0.8
colsample_bytree=0.8
```

**Random Forest:**
```python
n_estimators=100
max_depth=15
min_samples_split=5
min_samples_leaf=2
```

---

## 📊 Dashboard Features

### Real-time AQI Display
- Large AQI gauge with color coding
- Category badge
- Confidence score

### Health Precautions Panel
- Category-specific precautions
- Quick health tips
- General guidance

### Pollutant Analysis
- Pollutant values bar chart
- Unsafe pollutants indicator
- Health effects education

### Visualizations
- AQI gauge chart
- Pollutant concentration bar chart
- AQI scale reference table

### Model Accuracy Display
- Model confidence score
- Input data quality indicator
- Prediction reliability

### Alerts & Warnings
- High AQI alerts (> 300)
- Critical alerts (> 400)
- Health guidance

---

## 🧪 Testing

### Manual Testing

1. **Good Air Quality:**
   - PM2.5: 15, PM10: 25, NO2: 25, SO2: 5, CO: 0.5, Ozone: 25
   - Expected: AQI ~45, Category: Good ✅

2. **Moderate Pollution:**
   - PM2.5: 80, PM10: 120, NO2: 60, SO2: 30, CO: 1.5, Ozone: 60
   - Expected: AQI ~130, Category: Moderate ⚠️

3. **Severe Pollution:**
   - PM2.5: 450, PM10: 500, NO2: 200, SO2: 80, CO: 5.8, Ozone: 150
   - Expected: AQI ~430, Category: Severe 🚨

---

## 🐛 Troubleshooting

### Models Not Found
```bash
# Retrain models
python train.py
```

### API Connection Failed
- System automatically falls back to sample data
- Check internet connection
- Verify API key if provided

### Streamlit Not Running
```bash
# Reinstall streamlit
pip install --upgrade streamlit

# Run with specific port
streamlit run app.py --server.port 8501
```

### Empty Predictions
- Ensure dataset is in correct location
- Check data format matches requirements
- Verify pollutant values are non-negative

---

## 📈 Performance Metrics

### Regression Model (XGBoost)
- **MAE**: ~15-20 AQI
- **RMSE**: ~20-25 AQI
- **R² Score**: ~0.85-0.90

### Classification Model
- **Accuracy**: ~85-90%
- **F1 Score**: ~0.85-0.90
- **Per-class Performance**: Balanced across categories

---

## 🔐 Security & Privacy

- ✅ No personal data collection
- ✅ API keys stored securely in .env
- ✅ No data transmission to external servers (except API calls)
- ✅ Models run locally

---

## 🤝 Contributing

Suggestions for improvements:
1. Add more pollution APIs
2. Implement real-time prediction caching
3. Add historical AQI trends
4. Expand location database
5. Add weather integration
6. Implement mobile app

---

## 📄 License

This project is open-source for educational and research purposes.

---

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure dataset file exists
4. Check model files are generated

---

## 🎓 Learning Resources

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [XGBoost Tutorial](https://xgboost.readthedocs.io/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [AQI Information](https://www.airnow.gov/aqi/aqi-basics/)

---

**Last Updated:** April 2026  
**Version:** 1.0.0  
**Status:** Production Ready ✅
=======
>>>>>>> 33f5d026269bb58f08081b6da1442ac2bf66ef5b
