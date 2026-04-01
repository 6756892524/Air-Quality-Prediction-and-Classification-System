"""
Train Classification Models for AQI Category Prediction
Compares multiple classification models and selects the best one
"""

import pandas as pd
import numpy as np
import pickle
import logging
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import xgboost as xgb
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ClassificationTrainer:
    """Train and evaluate classification models for AQI category prediction"""
    
    def __init__(self, models_dir="models"):
        self.models_dir = models_dir
        os.makedirs(models_dir, exist_ok=True)
        self.models = {}
        self.results = {}
        self.best_model = None
        self.best_model_name = None
    
    def create_models(self):
        """Initialize classification models"""
        self.models = {
            'Logistic Regression': LogisticRegression(
                max_iter=1000,
                random_state=42,
                n_jobs=-1
            ),
            'Random Forest': RandomForestClassifier(
                n_estimators=100,
                max_depth=15,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            ),
            'XGBoost': xgb.XGBClassifier(
                n_estimators=100,
                max_depth=6,
                learning_rate=0.1,
                subsample=0.8,
                colsample_bytree=0.8,
                random_state=42,
                n_jobs=-1,
                verbosity=0
            ),
            'KNN': KNeighborsClassifier(
                n_neighbors=5,
                weights='distance',
                n_jobs=-1
            )
        }
        logger.info(f"Created {len(self.models)} classification models")
    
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
                
                accuracy = accuracy_score(y_test, y_pred)
                precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
                recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
                f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
                
                self.results[name] = {
                    'Accuracy': accuracy,
                    'Precision': precision,
                    'Recall': recall,
                    'F1': f1,
                    'model': model
                }
                
                logger.info(f"{name} | Accuracy: {accuracy:.4f} | F1: {f1:.4f}")
            except Exception as e:
                logger.error(f"Error evaluating {name}: {str(e)}")
    
    def select_best_model(self):
        """Select best model based on F1 score"""
        if not self.results:
            raise ValueError("No models evaluated yet")
        
        # Sort by F1 score (higher is better)
        best = max(self.results.items(), key=lambda x: x[1]['F1'])
        self.best_model_name = best[0]
        self.best_model = best[1]['model']
        
        logger.info(f"\n{'='*50}")
        logger.info(f"Best Classification Model: {self.best_model_name}")
        logger.info(f"Accuracy: {best[1]['Accuracy']:.4f}")
        logger.info(f"Precision: {best[1]['Precision']:.4f}")
        logger.info(f"Recall: {best[1]['Recall']:.4f}")
        logger.info(f"F1 Score: {best[1]['F1']:.4f}")
        logger.info(f"{'='*50}")
    
    def save_best_model(self):
        """Save best model to disk"""
        if self.best_model is None:
            raise ValueError("No model selected yet")
        
        model_path = os.path.join(self.models_dir, 'best_classification_model.pkl')
        with open(model_path, 'wb') as f:
            pickle.dump(self.best_model, f)
        
        logger.info(f"Best model saved to {model_path}")
        return model_path
    
    def get_results_dataframe(self):
        """Return results as DataFrame"""
        df_results = pd.DataFrame({
            'Model': list(self.results.keys()),
            'Accuracy': [self.results[m]['Accuracy'] for m in self.results.keys()],
            'Precision': [self.results[m]['Precision'] for m in self.results.keys()],
            'Recall': [self.results[m]['Recall'] for m in self.results.keys()],
            'F1': [self.results[m]['F1'] for m in self.results.keys()]
        })
        return df_results.sort_values('F1', ascending=False)
    
    def train_and_save(self, X_train, X_test, y_train, y_test):
        """Complete training pipeline"""
        self.create_models()
        self.train_models(X_train, y_train)
        self.evaluate_models(X_test, y_test)
        self.select_best_model()
        self.save_best_model()
        
        return self.get_results_dataframe()


def train_classification(X_train, X_test, y_train, y_test):
    """Standalone training function"""
    trainer = ClassificationTrainer()
    results_df = trainer.train_and_save(X_train, X_test, y_train, y_test)
    return trainer, results_df
