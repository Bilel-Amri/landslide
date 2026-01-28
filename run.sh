#!/bin/bash

# Landslide Risk Prediction App - Quick Start Script
# This script sets up and runs the Streamlit application

echo "🌍 Landslide Risk Prediction Application"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

echo ""
echo "🔧 Activating virtual environment..."
source venv/bin/activate

echo ""
echo "📥 Installing dependencies..."
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Check if Earth Engine is authenticated
if [ ! -d "$HOME/.config/earthengine" ]; then
    echo "🔐 Earth Engine authentication required"
    echo "Please run: earthengine authenticate"
    echo ""
    read -p "Have you authenticated with Earth Engine? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Authenticating now..."
        earthengine authenticate
    fi
fi

echo ""
echo "🚀 Starting Streamlit application..."
echo "The app will open in your browser at http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py
