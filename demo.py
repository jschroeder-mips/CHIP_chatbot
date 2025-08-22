#!/usr/bin/env python3
"""
Demo script showing the Chip Performance Analyzer in action
"""

import asyncio
import sys
from app import ChipAnalyzerChatbot

async def demo():
    """Demonstrate the chatbot functionality"""
    print("🔬 Chip Performance Analyzer Demo")
    print("=" * 50)
    
    try:
        # Initialize chatbot
        print("1. Initializing chatbot...")
        bot = ChipAnalyzerChatbot()
        
        # Load sample files
        print("\n2. Loading sample performance data...")
        csv_upload = bot.open_csv_file('sample_performance.csv')
        print(f"   📊 Loaded: {csv_upload.filename}")
        
        json_upload = bot.open_json_file('sample_benchmark.json')
        print(f"   📊 Loaded: {json_upload.filename}")
        
        # Show uploaded files
        print("\n3. Uploaded files:")
        files = bot.list_uploaded_files()
        for file_info in files:
            print(f"   • {file_info}")
        
        # Example analysis query
        print("\n4. Example analysis query:")
        query = "Analyze the IPC performance across different processor architectures and identify optimization opportunities"
        print(f"   Query: {query}")
        
        print("\n   🤖 AI Response:")
        response = await bot.chat(query)
        print(f"   {response}")
        
        print("\n" + "=" * 50)
        print("✅ Demo completed successfully!")
        print("\nTo run the interactive chatbot:")
        print("  uv run python app.py")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = asyncio.run(demo())
    sys.exit(0 if success else 1)
