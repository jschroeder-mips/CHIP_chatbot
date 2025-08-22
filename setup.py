#!/usr/bin/env python3
"""
Setup script for Chip Performance Analyzer Chatbot
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    return True

def check_uv_available():
    """Check if uv is available"""
    try:
        subprocess.check_call(["uv", "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def install_dependencies():
    """Install required dependencies using uv or fallback to pip"""
    print("📦 Installing dependencies...")
    
    # Try uv first
    if check_uv_available():
        print("🚀 Using uv for faster installation...")
        try:
            subprocess.check_call(["uv", "pip", "install", "-r", "requirements.txt"])
            print("✅ Dependencies installed successfully with uv")
            return True
        except subprocess.CalledProcessError as e:
            print(f"⚠️  uv failed, falling back to pip: {e}")
    else:
        print("📦 uv not found, using pip...")
    
    # Fallback to pip
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully with pip")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_env_file():
    """Check if .env file exists and has required variables"""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists():
        if env_example.exists():
            print("⚠️  .env file not found. Please copy .env.example to .env and configure your API keys.")
            return False
        else:
            print("❌ Neither .env nor .env.example found")
            return False
    
    # Check if API key is configured
    with open(env_file, 'r') as f:
        content = f.read()
        if "YOUR_KEY" in content or "your-api-key" in content:
            print("⚠️  Please configure your API key in .env file")
            return False
    
    print("✅ .env file configured")
    return True

def main():
    """Main setup function"""
    print("🔬 Chip Performance Analyzer Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Check if we should use modern project setup
    if Path("pyproject.toml").exists():
        print("📋 Modern Python project detected (pyproject.toml)")
        if check_uv_available():
            print("🚀 Using uv for project setup...")
            try:
                subprocess.check_call(["uv", "sync"])
                print("✅ Project synchronized with uv")
            except subprocess.CalledProcessError:
                print("⚠️  uv sync failed, falling back to pip install")
                if not install_dependencies():
                    return False
        else:
            print("📦 uv not available, using pip with requirements.txt")
            if not install_dependencies():
                return False
    else:
        # Fallback to requirements.txt
        if not install_dependencies():
            return False
    
    # Check environment configuration
    env_ok = check_env_file()
    
    print("\n" + "=" * 40)
    if env_ok:
        print("✅ Setup complete! You can now run: python app.py")
    else:
        print("⚠️  Setup complete, but please configure your .env file before running the app")
    
    print("\nRecommended: Install uv for faster dependency management:")
    print("  curl -LsSf https://astral.sh/uv/install.sh | sh")
    print("  # or: pip install uv")
    
    print("\nSample usage:")
    print("  python app.py")
    print("  /csv sample_performance.csv")
    print("  /json sample_benchmark.json")
    print("  Analyze the performance data and suggest optimizations")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
