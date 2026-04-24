"""
Data Preprocessing Module for Air Quality Dataset
Handles loading, cleaning, and transforming air quality data
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataPreprocessor:
    """Comprehensive data preprocessing for air quality data"""
    
    def __init__(self, dataset_path="final_dataset.csv"):
        self.dataset_path = dataset_path
        self.df = None
        self.scaler = StandardScaler()
        self.feature_columns = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'Ozone']
        
    def load_dataset(self):
        """Load dataset with error handling"""
        try:
            self.df = pd.read_csv(self.dataset_path) #loading of the dataset
            logger.info(f"Dataset loaded successfully. Shape: {self.df.shape}")
            return self.df
        except FileNotFoundError:
            logger.error(f"Dataset file not found: {self.dataset_path}")
            raise
        except Exception as e:
            logger.error(f"Error loading dataset: {str(e)}")
            raise
    
    def handle_missing_values(self):
        """Handle missing values in dataset"""
        if self.df is None:
            raise ValueError("Dataset not loaded. Call load_dataset() first.")
            
        initial_missing = self.df.isnull().sum().sum()
        
        # Fill missing values with median for numerical columns
        for col in self.feature_columns:
            if col in self.df.columns:
                self.df[col] = self.df[col].fillna(self.df[col].median())
        
        # Fill AQI with median if missing
        if 'AQI' in self.df.columns:
            self.df['AQI'] = self.df['AQI'].fillna(self.df['AQI'].median())
        
        final_missing = self.df.isnull().sum().sum()
        logger.info(f"Missing values handled. Before: {initial_missing}, After: {final_missing}")
        
    def remove_duplicates(self):
        """Remove duplicate rows"""
        initial_rows = len(self.df)
        self.df = self.df.drop_duplicates()
        logger.info(f"Duplicates removed. Rows: {initial_rows} → {len(self.df)}")
    
    def handle_negative_values(self):
        """Replace negative pollutant values with median"""
        for col in self.feature_columns:
            if col in self.df.columns:
                negative_count = (self.df[col] < 0).sum()
                if negative_count > 0:
                    median_val = self.df[col][self.df[col] >= 0].median()
                    self.df[col] = self.df[col].where(self.df[col] >= 0, median_val)
                    logger.info(f"Fixed {negative_count} negative values in {col}")
    
    def handle_outliers_iqr(self, multiplier=1.5):
        """Detect and handle outliers using IQR method"""
        outliers_info = {}
        
        for col in self.feature_columns:
            if col in self.df.columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                
                lower_bound = Q1 - multiplier * IQR
                upper_bound = Q3 + multiplier * IQR
                
                outlier_count = ((self.df[col] < lower_bound) | (self.df[col] > upper_bound)).sum()
                
                if outlier_count > 0:
                    # Replace outliers with bounds
                    self.df[col] = self.df[col].clip(lower=lower_bound, upper=upper_bound)
                    outliers_info[col] = int(outlier_count)
        
        if outliers_info:
            logger.info(f"Outliers handled: {outliers_info}")
    
    def validate_aqi_range(self, max_aqi=500):
        """Validate and trim extreme AQI values"""
        if 'AQI' in self.df.columns:
            extreme_aqi = (self.df['AQI'] > max_aqi).sum()
            if extreme_aqi > 0:
                self.df.loc[self.df['AQI'] > max_aqi, 'AQI'] = max_aqi
                logger.info(f"Capped {extreme_aqi} AQI values at {max_aqi}")
    
    def create_category_column(self):
        """Create AQI category from AQI value"""
        def categorize_aqi(aqi):
            if aqi <= 50:
                return 0  # Good
            elif aqi <= 100:
                return 1  # Satisfactory
            elif aqi <= 200:
                return 2  # Moderate
            elif aqi <= 300:
                return 3  # Poor
            elif aqi <= 400:
                return 4  # Very Poor
            else:
                return 5  # Severe
        
        if 'AQI' in self.df.columns:
            self.df['Category'] = self.df['AQI'].apply(categorize_aqi)
            logger.info("Category column created")
    
    def drop_unnecessary_columns(self):  #isme already faltu ke colums hata chuke hai >>
        """Drop unnecessary columns"""
        cols_to_drop = ['Date', 'Month', 'Year', 'Holidays_Count', 'Days']
        existing_cols = [col for col in cols_to_drop if col in self.df.columns]
        self.df = self.df.drop(columns=existing_cols, errors='ignore')
        logger.info(f"Dropped columns: {existing_cols}")
    
    def check_zero_variance(self):
        """Identify and report zero variance features"""
        for col in self.feature_columns:
            if col in self.df.columns:
                if self.df[col].var() == 0:
                    logger.warning(f"Zero variance detected in {col}")
    
    def validate_numeric_inputs(self):
        """Ensure all feature columns are numeric"""
        for col in self.feature_columns:
            if col in self.df.columns:
                try:
                    self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
                except:
                    logger.error(f"Could not convert {col} to numeric")
    
    def get_train_test_split(self, test_size=0.2, random_state=42):
        """Get train-test split"""
        if self.df is None or len(self.df) == 0:
            raise ValueError("Dataset is empty. Preprocessing failed.")
        
        X = self.df[self.feature_columns].copy()
        y_aqi = self.df['AQI'].copy()
        y_category = self.df['Category'].copy()
        
        # Remove rows with any NaN values
        valid_idx = ~(X.isnull().any(axis=1) | y_aqi.isnull() | y_category.isnull())
        X = X[valid_idx]
        y_aqi = y_aqi[valid_idx]
        y_category = y_category[valid_idx]
        
        X_train, X_test, y_aqi_train, y_aqi_test, y_cat_train, y_cat_test = train_test_split(
            X, y_aqi, y_category,
            test_size=test_size,
            random_state=random_state
        )
        
        logger.info(f"Train-test split (80-20): Train: {X_train.shape[0]}, Test: {X_test.shape[0]}")
        
        return (X_train, X_test, y_aqi_train, y_aqi_test, y_cat_train, y_cat_test)
    
    def fit_scaler_and_transform(self, X_train, X_test):
        """Fit scaler on training data and transform both sets"""
        self.scaler.fit(X_train)
        X_train_scaled = self.scaler.transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        logger.info("Scaler fitted and data transformed")
        return X_train_scaled, X_test_scaled
    
    def preprocess_pipeline(self):
        """Execute full preprocessing pipeline"""
        try:
            self.load_dataset()
            self.validate_numeric_inputs()
            self.handle_missing_values()
            self.remove_duplicates()
            self.handle_negative_values()
            self.handle_outliers_iqr()
            self.validate_aqi_range()
            self.create_category_column()
            self.drop_unnecessary_columns()
            self.check_zero_variance()
            
            logger.info("Preprocessing pipeline completed successfully")
            return True
        except Exception as e:
            logger.error(f"Preprocessing pipeline failed: {str(e)}")
            raise


def preprocess():
    """Legacy function for backward compatibility"""
    preprocessor = DataPreprocessor("final_dataset.csv")
    preprocessor.preprocess_pipeline()
    X_train, X_test, y_aqi_train, y_aqi_test, y_cat_train, y_cat_test = preprocessor.get_train_test_split()
    X_train_scaled, X_test_scaled = preprocessor.fit_scaler_and_transform(X_train, X_test)
    
    return (X_train_scaled, X_test_scaled, y_aqi_train, y_aqi_test, 
            y_cat_train, y_cat_test, preprocessor.scaler)