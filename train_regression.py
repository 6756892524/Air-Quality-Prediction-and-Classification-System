"""
Train Regression Models for AQI Prediction
Compares multiple regression models and selects the best one
"""

import pandas as pd
import numpy as np
import pickle
import logging
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import xgboost as xgb
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RegressionTrainer:
    """Train and evaluate regression models for AQI prediction"""
    
    def __init__(self, models_dir="models"):
        self.models_dir = models_dir
        os.makedirs(models_dir, exist_ok=True)
        self.models = {}
        self.results = {}
        self.best_model = None
        self.best_model_name = None
    
    def create_models(self):
        """Initialize regression models"""
        self.models = {
            'Linear Regression': LinearRegression(),
            'Random Forest': RandomForestRegressor(
                n_estimators=100,
                max_depth=15,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            ),
            'XGBoost': xgb.XGBRegressor(
                n_estimators=100,
                max_depth=6,
                learning_rate=0.1,
                subsample=0.8,
                colsample_bytree=0.8,
                random_state=42,
                n_jobs=-1,
                verbosity=0
            ),
            'KNN': KNeighborsRegressor(
                n_neighbors=5,
                weights='distance',
                n_jobs=-1
            )
        }
        logger.info(f"Created {len(self.models)} regression models")
    
    def train_models(self, X_train, y_train):
        """Train all models"""
        for name, model in self.models.items():
            try:
                model.fit(X_train, y_train)
                logger.info(f"✓ {name} trained successfully")
            except Exception as e:
                logger.error(f"✗ Error training {name}: {str(e)}")
    
    def evaluate_models(self, X_test, y_test):
        """Evaluate all models and store results"""
        for name, model in self.models.items():
            try:
                y_pred = model.predict(X_test)
                
                mae = mean_absolute_error(y_test, y_pred)
                rmse = np.sqrt(mean_squared_error(y_test, y_pred))
                r2 = r2_score(y_test, y_pred)
                
                self.results[name] = {
                    'MAE': mae,
                    'RMSE': rmse,
                    'R2': r2,
                    'model': model
                }
                
                logger.info(f"{name} | MAE: {mae:.2f} | RMSE: {rmse:.2f} | R²: {r2:.4f}")
            except Exception as e:
                logger.error(f"Error evaluating {name}: {str(e)}")
    
    def select_best_model(self):
        """Select best model based on R² score"""
        if not self.results:
            raise ValueError("No models evaluated yet")
        
        # Sort by R² score (higher is better)
        best = max(self.results.items(), key=lambda x: x[1]['R2'])
        self.best_model_name = best[0]
        self.best_model = best[1]['model']
        
        logger.info(f"\n{'='*50}")
        logger.info(f"Best Regression Model: {self.best_model_name}")
        logger.info(f"MAE: {best[1]['MAE']:.2f}")
        logger.info(f"RMSE: {best[1]['RMSE']:.2f}")
        logger.info(f"R² Score: {best[1]['R2']:.4f}")
        logger.info(f"{'='*50}")
    
    def save_best_model(self):
        """Save best model to disk"""
        if self.best_model is None:
            raise ValueError("No model selected yet")
        
        model_path = os.path.join(self.models_dir, 'best_regression_model.pkl')
        with open(model_path, 'wb') as f:
            pickle.dump(self.best_model, f)
        
        logger.info(f"Best model saved to {model_path}")
        return model_path
    
    def get_results_dataframe(self):
        """Return results as DataFrame"""
        df_results = pd.DataFrame({
            'Model': list(self.results.keys()),
            'MAE': [self.results[m]['MAE'] for m in self.results.keys()],
            'RMSE': [self.results[m]['RMSE'] for m in self.results.keys()],
            'R2': [self.results[m]['R2'] for m in self.results.keys()]
        })
        return df_results.sort_values('R2', ascending=False)
    
    def train_and_save(self, X_train, X_test, y_train, y_test):
        """Complete training pipeline"""
        self.create_models()
        self.train_models(X_train, y_train)
        self.evaluate_models(X_test, y_test)
        self.select_best_model()
        self.save_best_model()
        
        return self.get_results_dataframe()


def train_regression(X_train, X_test, y_train, y_test):
    """Standalone training function"""
    trainer = RegressionTrainer()
    results_df = trainer.train_and_save(X_train, X_test, y_train, y_test)
    return trainer, results_df
