"""
Prediction Pipeline for Air Quality
Handles loading models and making predictions on new data
"""

import pickle
import os
import logging
import numpy as np
import pandas as pd
from typing import Dict, Tuple, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PredictionPipeline:
    """End-to-end prediction pipeline"""
    
    def __init__(self, models_dir="models"):
        self.models_dir = models_dir
        self.regression_model = None
        self.classification_model = None
        self.scaler = None
        self.features = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'Ozone']
        self.load_all_models()
    
    def load_all_models(self) -> bool:
        """Load regression, classification, and scaler models"""
        try:
            reg_path = os.path.join(self.models_dir, 'best_regression_model.pkl')
            clf_path = os.path.join(self.models_dir, 'best_classification_model.pkl')
            scaler_path = os.path.join(self.models_dir, 'scaler.pkl')
            
            if os.path.exists(reg_path):
                with open(reg_path, 'rb') as f:
                    self.regression_model = pickle.load(f)
                logger.info("Regression model loaded")
            else:
                logger.warning(f"Regression model not found at {reg_path}")
            
            if os.path.exists(clf_path):
                with open(clf_path, 'rb') as f:
                    self.classification_model = pickle.load(f)
                logger.info("Classification model loaded")
            else:
                logger.warning(f"Classification model not found at {clf_path}")
            
            if os.path.exists(scaler_path):
                with open(scaler_path, 'rb') as f:
                    self.scaler = pickle.load(f)
                logger.info("Scaler loaded")
            else:
                logger.warning(f"Scaler not found at {scaler_path}")
            
            return bool(self.regression_model and self.classification_model and self.scaler)
        except Exception as e:
            logger.error(f"Error loading models: {str(e)}")
            return False
    
    def validate_input(self, input_data: Dict) -> Tuple[bool, str]:
        """Validate input data"""
        if not input_data:
            return False, "Empty input data"
        
        missing_features = []
        for feature in self.features:
            if feature not in input_data:
                missing_features.append(feature)
        
        if missing_features:
            return False, f"Missing features: {missing_features}"
        
        # Validate values
        for feature, value in input_data.items():
            if feature in self.features:
                try:
                    val = float(value)
                    if val < 0:
                        return False, f"Negative value for {feature}: {val}"
                except (TypeError, ValueError):
                    return False, f"Invalid value for {feature}: {value}"
        
        return True, ""
    
    def prepare_input(self, input_data: Dict) -> Optional[np.ndarray]:
        """Prepare input data for prediction"""
        try:
            # Create feature vector
            X = np.array([[
                input_data.get('PM2.5', 0),
                input_data.get('PM10', 0),
                input_data.get('NO2', 0),
                input_data.get('SO2', 0),
                input_data.get('CO', 0),
                input_data.get('Ozone', 0)
            ]])
            
            # Scale features
            if self.scaler:
                # Create DataFrame with proper column names to match scaler training
                X_df = pd.DataFrame(X, columns=self.features)
                X_scaled = self.scaler.transform(X_df)
            else:
                logger.warning("Scaler not available, using unscaled data")
                X_scaled = X
            
            return X_scaled
        except Exception as e:
            logger.error(f"Error preparing input: {str(e)}")
            return None
    
    def predict_aqi(self, X_scaled: np.ndarray) -> Optional[float]:
        """Predict AQI value"""
        if self.regression_model is None:
            logger.error("Regression model not loaded")
            return None
        
        try:
            aqi_prediction = self.regression_model.predict(X_scaled)[0]
            # Ensure AQI is within reasonable range
            aqi_prediction = max(0, min(aqi_prediction, 500))
            return float(aqi_prediction)
        except Exception as e:
            logger.error(f"Error predicting AQI: {str(e)}")
            return None
    
    def predict_category(self, X_scaled: np.ndarray) -> Optional[int]:
        """Predict AQI category"""
        if self.classification_model is None:
            logger.error("Classification model not loaded")
            return None
        
        try:
            category_prediction = self.classification_model.predict(X_scaled)[0]
            return int(category_prediction)
        except Exception as e:
            logger.error(f"Error predicting category: {str(e)}")
            return None
    
    def get_prediction_confidence(self, X_scaled: np.ndarray) -> Optional[float]:
        """Get confidence score for classification"""
        if self.classification_model is None:
            return None
        
        try:
            if hasattr(self.classification_model, 'predict_proba'):
                probabilities = self.classification_model.predict_proba(X_scaled)[0]
                confidence = max(probabilities)
                return float(confidence)
        except:
            pass
        
        return None
    
    def predict(self, input_data: Dict) -> Dict:
        """
        Complete prediction pipeline
        
        Args:
            input_data: Dictionary with pollutant values
        
        Returns:
            Dictionary with predictions and metadata
        """
        # Validate input
        is_valid, error_msg = self.validate_input(input_data)
        if not is_valid:
            logger.error(f"Validation error: {error_msg}")
            return {
                'success': False,
                'error': error_msg,
                'aqi': None,
                'category': None,
                'confidence': None
            }
        
        # Prepare input
        X_scaled = self.prepare_input(input_data)
        if X_scaled is None:
            return {
                'success': False,
                'error': 'Error preparing input data',
                'aqi': None,
                'category': None,
                'confidence': None
            }
        
        # Make predictions
        aqi = self.predict_aqi(X_scaled)
        category = self.predict_category(X_scaled)
        confidence = self.get_prediction_confidence(X_scaled)
        
        if aqi is None or category is None:
            return {
                'success': False,
                'error': 'Error making predictions',
                'aqi': None,
                'category': None,
                'confidence': None
            }
        
        return {
            'success': True,
            'error': None,
            'aqi': round(aqi, 2),
            'category': category,
            'confidence': round(confidence, 4) if confidence else None,
            'input_data': input_data
        }


def load_models():
    """Standalone function to load models"""
    pipeline = PredictionPipeline()
    return pipeline
