#!/bin/bash

echo "Universal Language Translator - Installation Script"
echo "==============================================="

echo ""
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "ERROR: Python is not installed"
        echo "Please install Python 3.7+ from https://python.org"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

$PYTHON_CMD --version

echo ""
echo "Installing required packages..."
$PYTHON_CMD -m pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install required packages"
    echo "Please check your internet connection and try again"
    exit 1
fi

echo ""
echo "Installation completed successfully!"
echo ""
echo "To run the translator:"
echo "  - GUI mode: $PYTHON_CMD translator.py"
echo "  - Console mode: $PYTHON_CMD translator.py --console"
echo ""
