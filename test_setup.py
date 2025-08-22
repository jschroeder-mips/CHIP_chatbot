#!/usr/bin/env python3
"""
Test script for Chip Performance Analyzer
"""

import sys
from pathlib import Path

def test_environment():
    """Test the environment setup"""
    print("🧪 Testing Chip Performance Analyzer Environment")
    print("=" * 50)
    
    # Test Python version
    if sys.version_info >= (3, 9):
        print("✅ Python version:", f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    else:
        print("❌ Python 3.9+ required")
        return False
    
    # Test imports
    try:
        import google.genai
        print("✅ google-genai imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import google-genai: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import python-dotenv: {e}")
        return False
    
    # Test .env file
    env_file = Path('.env')
    if env_file.exists():
        print("✅ .env file found")
        
        # Load and check contents
        load_dotenv()
        import os
        api_key = os.getenv('GEMINI_API_KEY') or os.getenv('GOOGLE_API_KEY')
        
        if api_key and api_key not in ['YOUR_KEY', 'your-api-key']:
            print("✅ API key configured")
        else:
            print("⚠️  API key not configured or using placeholder")
    else:
        print("⚠️  .env file not found")
    
    # Test sample files
    sample_files = ['sample_performance.csv', 'sample_benchmark.json']
    for file in sample_files:
        if Path(file).exists():
            print(f"✅ Sample file found: {file}")
        else:
            print(f"⚠️  Sample file missing: {file}")
    
    # Test app import and basic functionality
    try:
        from app import ChipAnalyzerChatbot
        bot = ChipAnalyzerChatbot()
        print("✅ ChipAnalyzerChatbot initialized")
        
        # Test file loading if sample files exist
        if Path('sample_performance.csv').exists():
            csv_upload = bot.open_csv_file('sample_performance.csv')
            print(f"✅ CSV loading test passed: {csv_upload.rows} rows")
        
        if Path('sample_benchmark.json').exists():
            json_upload = bot.open_json_file('sample_benchmark.json')
            print(f"✅ JSON loading test passed: {json_upload.filename}")
        
    except Exception as e:
        print(f"❌ App initialization failed: {e}")
        return False
    
    print("\n" + "=" * 50)
    print("✅ All tests passed! The chatbot is ready to use.")
    print("\nTo start the chatbot, run:")
    print("  uv run python app.py")
    print("  # or")
    print("  python app.py")
    
    return True

if __name__ == "__main__":
    success = test_environment()
    sys.exit(0 if success else 1)
