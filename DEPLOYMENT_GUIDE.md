# 🌍 Air Quality Monitoring System - Deployment Guide

## Project Overview
This is a Streamlit-based Air Quality Index (AQI) prediction application powered by machine learning models (scikit-learn). The app provides real-time AQI predictions and health recommendations based on pollutant concentrations.

---

## 📋 Project Structure

```
Air Quality/
├── app.py                          # Main Streamlit application
├── predict.py                      # ML prediction pipeline
├── precautions.py                  # Health guidance engine
├── models/                         # ML model directory
│   ├── best_regression_model.pkl   # AQI value prediction model
│   ├── best_classification_model.pkl # AQI category classifier
│   └── scaler.pkl                  # Feature scaler
├── requirements.txt                # Python dependencies
├── .streamlit/config.toml          # Streamlit configuration
└── final_dataset.csv               # Training data (optional)
```

---

## ✅ Pre-Deployment Checklist

- [x] App runs locally without errors
- [x] All model files present in `models/` folder
- [x] Dependencies listed in `requirements.txt`
- [x] File paths are relative (no hardcoded system paths)
- [x] No API keys exposed in code
- [x] Streamlit config file created

---

## 🚀 Local Testing (Before Deployment)

### 1. Clone/Setup Project
```bash
cd "path/to/Air Quality"
```

### 2. Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate       # macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Verify Models
Ensure these files exist in the `models/` folder:
- `best_regression_model.pkl`
- `best_classification_model.pkl`
- `scaler.pkl`

### 5. Run the App Locally
```bash
streamlit run app.py
```

The app will be available at: **http://localhost:8501**

### 6. Test the App
- Click "📝 Manual Input" or "📋 Sample Data"
- Adjust pollutant values using sliders
- Click "🚀 PREDICT AIR QUALITY" button
- Verify predictions, health recommendations, and charts display correctly

---

## ☁️ Deployment Options

### Option 1: Deploy on Streamlit Cloud (Recommended - Free)

#### Step 1: Prepare GitHub Repository
```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Air Quality AQI Prediction App"

# Push to GitHub
git push origin main
```

#### Step 2: Create Streamlit Cloud Account
1. Visit: https://streamlit.io/cloud
2. Sign up with GitHub account
3. Authorize Streamlit to access your repositories

#### Step 3: Deploy
1. Click "New app" in Streamlit Cloud dashboard
2. Select your repository: `yourusername/air-quality-aqi`
3. Select branch: `main`
4. Select file: `app.py`
5. Click "Deploy"

**Deployment URL Example:**
```
https://yourappname.streamlit.app
```

#### Step 4: Verify Deployment
- Wait 2-3 minutes for deployment to complete
- Access your app URL
- Test with sample data and manual input

---

### Option 2: Deploy on Render (Free with Limits)

#### Step 1: Create Render Account
Visit: https://render.com and sign up

#### Step 2: Create `render.yaml` in Project Root
```yaml
services:
  - type: web
    name: air-quality-aqi
    runtime: python39
    buildCommand: pip install -r requirements.txt
    startCommand: streamlit run app.py --server.port=10000
    envVars:
      - key: STREAMLIT_SERVER_PORT
        value: 10000
```

#### Step 3: Connect GitHub Repository
1. Go to Render dashboard
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port=10000`
5. Click "Create Web Service"

---

### Option 3: Deploy on Heroku (Paid)

#### Step 1: Install Heroku CLI
Download from: https://devcenter.heroku.com/articles/heroku-cli

#### Step 2: Create `Procfile` in Project Root
```
web: streamlit run app.py
```

#### Step 3: Deploy
```bash
heroku login
heroku create your-app-name
git push heroku main
```

---

## 📦 Requirements.txt Contents

```
pandas==2.1.4
numpy==1.24.3
scikit-learn==1.3.2
xgboost==2.0.3
streamlit==1.28.1
plotly==5.18.0
requests==2.31.0
python-dotenv==1.0.0
```

**Note:** These versions are tested and compatible. Adjust if needed for your system.

---

## 🔧 Streamlit Configuration (.streamlit/config.toml)

Create `.streamlit/config.toml` in your project root:

```toml
[client]
showErrorDetails = true
showSidebarNavigation = false

[theme]
primaryColor = "#0D47A1"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F7FF"
textColor = "#2C3E50"
font = "sans serif"

[server]
port = 8501
headless = true
runOnSave = true
maxUploadSize = 200

[logger]
level = "info"
```

---

## 🐛 Troubleshooting

### Issue 1: Models Not Loading
```
Error: Regression model not found
```
**Solution:**
- Ensure `models/` folder contains all three pickle files
- Check file names exactly match: `best_regression_model.pkl`, `best_classification_model.pkl`, `scaler.pkl`
- Verify file paths in `predict.py` use relative paths (not absolute C:\ paths)

### Issue 2: Import Errors
```
ModuleNotFoundError: No module named 'streamlit'
```
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue 3: Memory Issues on Deployment
**Solution:** 
- Use Render's paid tier or Streamlit Cloud
- Optimize pickle files size (model compression)

### Issue 4: Slow Performance
**Solution:**
- Models are loaded once at startup (cached)
- Use Streamlit's `@st.cache_resource` decorator (already used)
- Check internet connection for chart rendering (plotly)

### Issue 5: Features Not Loading in Sidebar
**Solution:**
The sidebar is intentionally hidden in CSS for a cleaner UI. This is by design.

---

## 📊 Features

- **Real-time AQI Prediction** using ML models
- **Manual Input** with sliders for 6 pollutants:
  - PM2.5 (Fine Particulate Matter)
  - PM10 (Coarse Particulate Matter)
  - NO2 (Nitrogen Dioxide)
  - SO2 (Sulfur Dioxide)
  - CO (Carbon Monoxide)
  - Ozone

- **Sample Data** for testing (Good, Moderate, Severe scenarios)
- **Interactive Charts** with Plotly
- **Health Recommendations** based on AQI category
- **Pollutant Analysis** with health effects information
- **Responsive Design** - works on desktop and mobile
- **AQI Reference Guide** - category definitions and recommendations

---

## 🎯 AQI Categories

| Range | Category | Status | Recommendation |
|-------|----------|--------|-----------------|
| 0-50 | Good | ✅ Safe | All outdoor activities allowed |
| 51-100 | Satisfactory | ✓ Acceptable | Sensitive groups limit exposure |
| 101-200 | Moderate | ⚠️ Moderate | Limit strenuous outdoor activities |
| 201-300 | Poor | 🚫 Unhealthy | Wear mask, stay mostly indoors |
| 301-400 | Very Poor | 🚨 Very Unhealthy | Stay indoors, use air purifier |
| 401+ | Severe | 🆘 Hazardous | STAY INDOORS, seek medical help |

---

## 📝 Environment Variables (Optional)

Create `.env` file for local testing (not needed for deployment):
```
DEBUG=False
LOG_LEVEL=info
```

Load in your Python code:
```python
from dotenv import load_dotenv
import os

load_dotenv()
debug = os.getenv('DEBUG', 'False') == 'True'
```

---

## 🔐 Security Notes

✅ **What's Already Done:**
- No sensitive credentials in code
- Models are encrypted pickles
- All file paths are relative
- No API keys exposed

⚠️ **Best Practices:**
- Use environment variables for any API keys
- Don't expose `.env` file (add to `.gitignore`)
- Regularly update dependencies: `pip install --upgrade -r requirements.txt`

---

## 📱 Mobile Compatibility

The app is fully responsive and works on:
- ✅ Desktop (Windows, macOS, Linux)
- ✅ Tablet (iPad, Android Tablets)
- ✅ Mobile (iPhone, Android Phones)

CSS media queries ensure optimal display on all screen sizes.

---

## 🎓 Learning Resources

- **Streamlit Docs:** https://docs.streamlit.io
- **Plotly Charts:** https://plotly.com/python/
- **Scikit-learn Models:** https://scikit-learn.org/
- **AQI Information:** https://www.iqair.com/air-quality-monitoring

---

## 👨‍💻 Contributing & Improvements

Future enhancements:
1. Add real-time API data integration
2. Implement geographic visualization
3. Add historical AQI trends
4. Export predictions as PDF reports
5. Multi-language support

---

## 📞 Support

For issues or questions:
1. Check troubleshooting section above
2. Review Streamlit documentation
3. Check model files existence and paths
4. Verify all dependencies installed

---

## 📄 License

This project is free to use for educational and personal purposes.

---

**Last Updated:** April 24, 2026
**Status:** ✅ Production Ready
**Version:** 1.0.0
