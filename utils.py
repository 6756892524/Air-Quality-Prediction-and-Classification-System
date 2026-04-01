"""
Utility functions and configuration for the Air Quality System
"""

import logging
import os
from typing import Dict, List
from datetime import datetime


class Config:
    """Application configuration"""
    
    # Model configuration
    MODEL_DIR = "models"
    DATASET_PATH = "final_dataset.csv"
    
    # Feature configuration
    FEATURES = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'Ozone']
    FEATURE_UNITS = {
        'PM2.5': 'µg/m³',
        'PM10': 'µg/m³',
        'NO2': 'µg/m³',
        'SO2': 'µg/m³',
        'CO': 'mg/m³',
        'Ozone': 'µg/m³'
    }
    
    # AQI configuration
    MAX_AQI = 500
    MIN_AQI = 0
    
    # API configuration
    API_TIMEOUT = 5
    API_MAX_RETRIES = 3
    
    # Model parameters
    TEST_SIZE = 0.2
    RANDOM_STATE = 42
    
    # Logging configuration
    LOG_LEVEL = logging.INFO
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'


class Logger:
    """Custom logging configuration"""
    
    @staticmethod
    def setup(name: str) -> logging.Logger:
        """Setup logger with custom format"""
        logger = logging.getLogger(name)
        logger.setLevel(Config.LOG_LEVEL)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(Config.LOG_FORMAT)
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger


class ValidationUtils:
    """Utility functions for data validation"""
    
    @staticmethod
    def is_valid_pollutant_value(value, min_val=0, max_val=1000) -> bool:
        """Validate pollutant value"""
        if value is None:
            return False
        try:
            val = float(value)
            return min_val <= val <= max_val
        except (TypeError, ValueError):
            return False
    
    @staticmethod
    def is_valid_aqi(aqi_value) -> bool:
        """Validate AQI value"""
        return ValidationUtils.is_valid_pollutant_value(aqi_value, 0, Config.MAX_AQI)
    
    @staticmethod
    def are_all_features_present(data: Dict) -> bool:
        """Check if all required features are present"""
        return all(feature in data for feature in Config.FEATURES)
    
    @staticmethod
    def are_all_values_valid(data: Dict) -> bool:
        """Check if all feature values are valid"""
        for feature, value in data.items():
            if feature in Config.FEATURES:
                if not ValidationUtils.is_valid_pollutant_value(value):
                    return False
        return True


class FormattingUtils:
    """Utility functions for formatting output"""
    
    @staticmethod
    def format_aqi_value(aqi: float) -> str:
        """Format AQI value for display"""
        return f"{aqi:.1f}"
    
    @staticmethod
    def format_pollutant_value(value: float, pollutant: str) -> str:
        """Format pollutant value with unit"""
        if value is None:
            return "N/A"
        unit = Config.FEATURE_UNITS.get(pollutant, "")
        return f"{value:.2f} {unit}".strip()
    
    @staticmethod
    def get_timestamp() -> str:
        """Get formatted current timestamp"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    @staticmethod
    def format_prediction_report(result: Dict) -> str:
        """Format prediction result as report"""
        report = f"""
        ╔══════════════════════════════════════════════════════════╗
        ║          AIR QUALITY PREDICTION REPORT                   ║
        ╠══════════════════════════════════════════════════════════╣
        ║ Timestamp: {FormattingUtils.get_timestamp():45} ║
        ║ AQI Value: {result['aqi']:45.1f} ║
        ║ Category:  {result.get('category', 'Unknown'):45} ║
        ║ Confidence: {str(result.get('confidence', 'N/A')):44} ║
        ╚══════════════════════════════════════════════════════════╝
        """
        return report


class ConversionUtils:
    """Utility functions for unit conversions and transformations"""
    
    @staticmethod
    def aqi_to_category(aqi: float) -> int:
        """Convert AQI value to category ID"""
        if aqi <= 50:
            return 0
        elif aqi <= 100:
            return 1
        elif aqi <= 200:
            return 2
        elif aqi <= 300:
            return 3
        elif aqi <= 400:
            return 4
        else:
            return 5
    
    @staticmethod
    def category_to_color(category_id: int) -> str:
        """Get color code for category"""
        colors = {
            0: '#00E400',  # Green
            1: '#FFFF00',  # Yellow
            2: '#FF7E00',  # Orange
            3: '#FF0000',  # Red
            4: '#8B0000',  # Dark Red
            5: '#4B0000'   # Dark Dark Red
        }
        return colors.get(category_id, '#CCCCCC')
    
    @staticmethod
    def category_to_name(category_id: int) -> str:
        """Get category name"""
        names = {
            0: 'Good',
            1: 'Satisfactory',
            2: 'Moderate',
            3: 'Poor',
            4: 'Very Poor',
            5: 'Severe'
        }
        return names.get(category_id, 'Unknown')


class FileUtils:
    """Utility functions for file operations"""
    
    @staticmethod
    def ensure_dir_exists(dir_path: str) -> bool:
        """Ensure directory exists"""
        try:
            os.makedirs(dir_path, exist_ok=True)
            return True
        except Exception:
            return False
    
    @staticmethod
    def file_exists(file_path: str) -> bool:
        """Check if file exists"""
        return os.path.isfile(file_path)
    
    @staticmethod
    def get_model_path(model_name: str) -> str:
        """Get full path to model file"""
        return os.path.join(Config.MODEL_DIR, f"{model_name}.pkl")


class PerformanceMetrics:
    """Performance metrics calculation"""
    
    @staticmethod
    def calculate_accuracy(y_true: List, y_pred: List) -> float:
        """Calculate accuracy"""
        if len(y_true) == 0:
            return 0.0
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    @staticmethod
    def calculate_mae(y_true: List, y_pred: List) -> float:
        """Calculate Mean Absolute Error"""
        if len(y_true) == 0:
            return 0.0
        return sum(abs(t - p) for t, p in zip(y_true, y_pred)) / len(y_true)
    
    @staticmethod
    def calculate_rmse(y_true: List, y_pred: List) -> float:
        """Calculate Root Mean Squared Error"""
        if len(y_true) == 0:
            return 0.0
        mse = sum((t - p) ** 2 for t, p in zip(y_true, y_pred)) / len(y_true)
        return mse ** 0.5


# Initialize logger
logger = Logger.setup(__name__)
