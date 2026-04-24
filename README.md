# 🌫️ Air Quality Index (AQI) Prediction & Classification System

 📌 Overview

This project is a Machine Learning–based Air Quality Index (AQI) Prediction and Classification System built using Python. It predicts air quality levels and classifies them into different AQI categories using trained ML models and provides an interactive web interface using Streamlit.

The system helps in understanding pollution levels in real time and supports environmental awareness and decision-making.

---

## 🚀 Features

* 📊 Data preprocessing and feature engineering on Air Quality dataset
* 🤖 Multiple ML models trained and compared:

  * Linear Regression
  * Logistic Regression
  * Random Forest
  * K-Nearest Neighbors (KNN)
  * XGBoost (Best Performing Model)
* 🏆 High-accuracy AQI classification using XGBoost
* 🌐 Interactive Streamlit web application
* 📈 Real-time AQI prediction and category classification
* 📉 Data visualization for pollution trends and insights

---

## 🛠️ Tech Stack

* Python 
* NumPy
* Pandas
* Scikit-learn
* XGBoost
* Plotly / Matplotlib
* Streamlit

---

## 📂 Project Structure

```
Air-Quality-Prediction/
│
├── app.py                  # Streamlit application
├── model.pkl              # Trained ML model
├── final_dataset.csv            # Air quality dataset
├── datapreprocessing.py       # Data cleaning and feature engineering
├── train.py            # Model training script
├── requirements.txt       # Dependencies
└── README.md              # Project documentation
```

---

 ▶️ How to Run the Project

### Run Streamlit App

```bash
streamlit run app.py
```

Then open the provided local URL in your browser.

---


## 🤖 Model Performance

* Best Model: XGBoost Classifier
* Achieved high accuracy after hyperparameter tuning
* Evaluated using accuracy, precision, recall, and F1-score

---

## 📈 Workflow

1. Data Collection
2. Data Cleaning & Preprocessing
3. Feature Engineering
4. Model Training
5. Model Evaluation
6. Deployment using Streamlit

---

## 🌍 Future Improvements

* Integrate real-time AQI API data
* Deploy on cloud platforms (Render / AWS / Hugging Face)
* Add location-based AQI prediction
* Improve UI with dashboards



