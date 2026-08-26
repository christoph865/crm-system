#!/bin/bash

# Django CRM Setup Script
# This script automates the initial setup of the Django CRM application

set -e

echo "🚀 Django CRM Setup Script"
echo "===================================="

# Check Python version
echo "✓ Checking Python version..."
python_version=$(python --version 2>&1 | awk '{print $2}')
echo "  Python version: $python_version"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "✓ Creating virtual environment..."
    python -m venv venv
    echo "  Virtual environment created"
fi

# Activate virtual environment
echo "✓ Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "✓ Installing dependencies..."
pip install -q -r requirements.txt
echo "  Dependencies installed"

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "✓ Creating .env file..."
    cp .env.example .env
    echo "  .env file created (please update with your settings)"
fi

# Apply migrations
echo "✓ Applying database migrations..."
python manage.py migrate --noinput

# Collect static files
echo "✓ Collecting static files..."
python manage.py collectstatic --noinput -q

# Create superuser
echo ""
echo "✓ Creating superuser account..."
echo "  Please provide superuser credentials:"
python manage.py createsuperuser

echo ""
echo "===================================="
echo "✅ Setup completed successfully!"
echo ""
echo "Next steps:"
echo "1. Run the development server:"
echo "   python manage.py runserver"
echo ""
echo "2. Access the application:"
echo "   - Main app: http://localhost:8000"
echo "   - Admin panel: http://localhost:8000/admin"
echo ""
echo "Happy CRM-ing! 🎉"
