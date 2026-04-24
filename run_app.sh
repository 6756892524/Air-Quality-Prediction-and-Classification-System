#!/bin/bash
# Air Quality Prediction App - macOS/Linux Launcher
# This script activates the virtual environment and runs the Streamlit app

echo ""
echo "======================================================"
echo "   🌍 Air Quality Prediction System"
echo "======================================================"
echo ""

# Check if virtual environment exists
if [ ! -f ".venv/bin/activate" ]; then
    echo "❌ Virtual environment not found!"
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv .venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Check if requirements are installed
echo ""
echo "Checking dependencies..."
if ! pip show streamlit > /dev/null 2>&1; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    echo "✅ Dependencies installed"
else
    echo "✅ Dependencies already installed"
fi

# Run the app
echo ""
echo "======================================================"
echo "🚀 Starting Air Quality Prediction App..."
echo "======================================================"
echo ""
echo "📱 Open your browser and go to: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the app"
echo ""

streamlit run app.py

echo ""
echo "App stopped."
