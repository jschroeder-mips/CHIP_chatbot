#!/bin/bash
# Chip Performance Analyzer - Installation Script
# Supports both uv (preferred) and pip fallback

set -e

echo "🔬 Chip Performance Analyzer Installation"
echo "=========================================="

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "✅ Python $python_version detected"

if python3 -c "import sys; exit(0 if sys.version_info >= (3,9) else 1)"; then
    echo "✅ Python version is compatible"
else
    echo "❌ Python 3.9 or higher required"
    exit 1
fi

# Check for uv
if command -v uv &> /dev/null; then
    echo "🚀 uv found - using for fast installation"
    
    # Install dependencies using requirements.txt
    echo "📦 Installing dependencies with uv..."
    uv pip install -r requirements.txt
    
    echo "✅ Dependencies installed with uv"
    
else
    echo "📦 uv not found - installing with pip"
    echo "💡 Consider installing uv for faster dependency management:"
    echo "   curl -LsSf https://astral.sh/uv/install.sh | sh"
    
    # Create virtual environment if it doesn't exist
    if [ ! -d "venv" ]; then
        echo "🏗️  Creating virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate virtual environment and install
    source venv/bin/activate
    echo "📦 Installing dependencies with pip..."
    pip install -r requirements.txt
    
    echo "✅ Dependencies installed with pip"
fi

# Check .env configuration
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        echo "⚠️  .env file not found. Please copy .env.example to .env and configure your API keys:"
        echo "   cp .env.example .env"
        echo "   # Then edit .env with your API keys"
    else
        echo "❌ No .env or .env.example found"
    fi
else
    if grep -q "YOUR_KEY\|your-api-key" .env; then
        echo "⚠️  Please configure your API key in .env file"
    else
        echo "✅ .env file configured"
    fi
fi

echo ""
echo "=========================================="
echo "✅ Installation complete!"
echo ""
echo "🚀 Quick start:"
if command -v uv &> /dev/null; then
    echo "   uv run python app.py"
else
    echo "   source venv/bin/activate  # if using pip"
    echo "   python app.py"
fi
echo ""
echo "📊 Sample commands:"
echo "   /csv sample_performance.csv"
echo "   /json sample_benchmark.json"
echo "   Analyze the performance bottlenecks in my RISC-V design"
