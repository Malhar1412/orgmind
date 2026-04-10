#!/bin/bash

# Linux/Mac setup script

echo "============================================"
echo "Org Memory & Reasoning Engine - Setup"
echo "============================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "Error: Node.js is not installed"
    exit 1
fi

echo "Setting up backend..."
cd backend

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing backend dependencies..."
pip install -r requirements.txt

if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "Please update .env with your API keys"
fi

cd ..

echo
echo "Setting up frontend..."
cd frontend

echo "Installing frontend dependencies..."
npm install

cd ..

echo
echo "============================================"
echo "Setup complete!"
echo "============================================"
echo
echo "To run the application:"
echo
echo "Terminal 1 (Backend):"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  python -m uvicorn app.main:app --reload"
echo
echo "Terminal 2 (Frontend):"
echo "  cd frontend"
echo "  npm run dev"
echo
echo "Then open http://localhost:3000 in your browser"
echo
