"""
Main training script - preprocesses data and trains all models
"""

import pickle
import os
import logging
from data_preprocessing import DataPreprocessor
from train_regression import RegressionTrainer
from train_classification import ClassificationTrainer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Main training pipeline"""
    
    # Create models directory
    models_dir = "models"
    os.makedirs(models_dir, exist_ok=True)
    
    logger.info("="*60)
    logger.info("AIR QUALITY PREDICTION SYSTEM - TRAINING PIPELINE")
    logger.info("="*60)
    
    # Step 1: Data Preprocessing
    logger.info("\n📊 STEP 1: DATA PREPROCESSING")
    logger.info("-" * 60)
    
    preprocessor = DataPreprocessor("final_dataset.csv")
    preprocessor.preprocess_pipeline()
    
    X_train, X_test, y_aqi_train, y_aqi_test, y_cat_train, y_cat_test = preprocessor.get_train_test_split()
    X_train_scaled, X_test_scaled = preprocessor.fit_scaler_and_transform(X_train, X_test)
    
    # Save scaler
    scaler_path = os.path.join(models_dir, 'scaler.pkl')
    with open(scaler_path, 'wb') as f:
        pickle.dump(preprocessor.scaler, f)
    logger.info(f"✓ Scaler saved to {scaler_path}")
    
    # Step 2: Train Regression Models
    logger.info("\n🤖 STEP 2: TRAINING REGRESSION MODELS (AQI Prediction)")
    logger.info("-" * 60)
    
    reg_trainer = RegressionTrainer(models_dir)
    reg_results = reg_trainer.train_and_save(X_train_scaled, X_test_scaled, y_aqi_train, y_aqi_test)
    
    logger.info("\nRegression Model Results:")
    logger.info(reg_results.to_string())
    
    # Step 3: Train Classification Models
    logger.info("\n🎯 STEP 3: TRAINING CLASSIFICATION MODELS (Category Prediction)")
    logger.info("-" * 60)
    
    clf_trainer = ClassificationTrainer(models_dir)
    clf_results = clf_trainer.train_and_save(X_train_scaled, X_test_scaled, y_cat_train, y_cat_test)
    
    logger.info("\nClassification Model Results:")
    logger.info(clf_results.to_string())
    
    # Summary
    logger.info("\n" + "="*60)
    logger.info("✅ TRAINING COMPLETED SUCCESSFULLY")
    logger.info("="*60)
    logger.info(f"\n📁 Models saved to: {models_dir}/")
    logger.info(f"   • best_regression_model.pkl")
    logger.info(f"   • best_classification_model.pkl")
    logger.info(f"   • scaler.pkl")
    logger.info("\n🚀 Ready for predictions!")


if __name__ == "__main__":
    main()
