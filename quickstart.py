"""
Quick start script - One command to setup and run the entire system
"""

import os
import subprocess
import sys
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def print_banner():
    """Print welcome banner"""
    banner = """
    ╔════════════════════════════════════════════════════════════════════╗
    ║                                                                    ║
    ║     🌍 AIR QUALITY PREDICTION AND CLASSIFICATION SYSTEM 🌍        ║
    ║                                                                    ║
    ║                    Production-Ready ML System                      ║
    ║                   Powered by Python & Streamlit                    ║
    ║                                                                    ║
    ╚════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def check_dependencies():
    """Check if all required packages are installed"""
    try:
        import pandas
        import sklearn
        import xgboost
        import streamlit
        import plotly
        logger.info("✓ All required packages installed")
        return True
    except ImportError as e:
        logger.error(f"✗ Missing package: {e}")
        logger.info("Install dependencies with: pip install -r requirements.txt")
        return False


def train_models():
    """Train models"""
    logger.info("\n" + "="*70)
    logger.info("STEP 1: TRAINING MODELS")
    logger.info("="*70)
    
    try:
        subprocess.run([sys.executable, "train.py"], check=True)
        logger.info("\n✓ Models trained successfully!")
        return True
    except subprocess.CalledProcessError:
        logger.error("\n✗ Error training models")
        return False


def launch_dashboard():
    """Launch Streamlit dashboard"""
    logger.info("\n" + "="*70)
    logger.info("STEP 2: LAUNCHING DASHBOARD")
    logger.info("="*70)
    logger.info("\n🚀 Starting Streamlit app...")
    logger.info("📱 Dashboard will open at: http://localhost:8501")
    logger.info("Press Ctrl+C to stop the server\n")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        logger.info("\n\n✓ Dashboard stopped")


def main():
    """Main entry point"""
    print_banner()
    
    # Check dependencies
    logger.info("\n📦 Checking dependencies...")
    if not check_dependencies():
        sys.exit(1)
    
    # Ask user what to do
    print("\n" + "="*70)
    print("QUICK START OPTIONS")
    print("="*70)
    print("1. Train models (first time only)")
    print("2. Launch dashboard")
    print("3. Do both (recommended)")
    print("4. Exit")
    print("="*70)
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice == "1":
        train_models()
    elif choice == "2":
        if not os.path.exists("models/best_regression_model.pkl"):
            logger.warning("⚠️ Models not trained yet. Training now...")
            if not train_models():
                sys.exit(1)
        launch_dashboard()
    elif choice == "3":
        if not train_models():
            sys.exit(1)
        launch_dashboard()
    else:
        logger.info("Exiting...")
        sys.exit(0)


if __name__ == "__main__":
    main()
