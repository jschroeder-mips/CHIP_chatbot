#!/usr/bin/env python3
"""
Chip Performance Analyzer Chatbot
A specialized AI assistant for chip design and performance analysis
"""

import os
import json
import csv
import asyncio
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

import google.genai as genai
from google.genai import types
from dotenv import load_dotenv


@dataclass
class FileUpload:
    """Represents an uploaded file with its content and metadata"""
    filename: str
    content: str
    file_type: str
    rows: Optional[int] = None
    columns: Optional[List[str]] = None


class ChipAnalyzerChatbot:
    """
    Chip Design Performance Analyzer Chatbot
    Specialized AI assistant for RISC-V and MIPS architecture analysis
    """
    
    def __init__(self):
        # Load environment variables from .env file
        load_dotenv()
        
        self.client = None
        self.system_prompt = self._load_system_prompt()
        self.uploaded_files: List[FileUpload] = []
        self._initialize_client()
    
    def _load_system_prompt(self) -> str:
        """Load the system prompt from system_prompt.md"""
        try:
            with open('system_prompt.md', 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print("Warning: system_prompt.md not found. Using default prompt.")
            return "You are a helpful chip design performance analyst."
    
    def _initialize_client(self):
        """Initialize the Google GenAI client"""
        try:
            # Check if .env file exists
            env_file = Path('.env')
            if not env_file.exists():
                print("⚠️  .env file not found. Please copy .env.example to .env and configure your API key.")
                print("   You can also set environment variables directly:")
                print("   export GEMINI_API_KEY='your-api-key'")
                
            # Check for API key in environment
            api_key = os.getenv('GEMINI_API_KEY') or os.getenv('GOOGLE_API_KEY')
            if not api_key:
                raise ValueError(
                    "No API key found. Please set GEMINI_API_KEY or GOOGLE_API_KEY environment variable.\n"
                    "You can:\n"
                    "1. Set it in .env file: GEMINI_API_KEY=your-api-key\n"
                    "2. Export it: export GEMINI_API_KEY='your-api-key'\n"
                    "3. Get an API key from: https://aistudio.google.com/apikey"
                )
            
            # Check if API key looks valid (not placeholder)
            if api_key in ['YOUR_KEY', 'your-api-key', 'test_key']:
                raise ValueError(
                    "Please replace the placeholder API key with your actual Google API key.\n"
                    "Get your API key from: https://aistudio.google.com/apikey"
                )
            
            # Initialize client
            self.client = genai.Client(api_key=api_key)
            
            # Get model name from environment or use default
            self.model_name = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')
            
            print(f"✅ Initialized Chip Analyzer with model: {self.model_name}")
            
        except Exception as e:
            print(f"❌ Failed to initialize client: {e}")
            raise
    
    def open_csv_file(self, filepath: str) -> FileUpload:
        """
        Tool to open and parse CSV files for AI analysis
        
        Args:
            filepath: Path to the CSV file
            
        Returns:
            FileUpload object with parsed CSV data
        """
        try:
            filepath = Path(filepath)
            if not filepath.exists():
                raise FileNotFoundError(f"File not found: {filepath}")
            
            if not filepath.suffix.lower() == '.csv':
                raise ValueError("File must have .csv extension")
            
            # Read CSV data
            with open(filepath, 'r', encoding='utf-8') as f:
                csv_reader = csv.reader(f)
                rows = list(csv_reader)
            
            if not rows:
                raise ValueError("CSV file is empty")
            
            # Extract headers and convert to string representation
            headers = rows[0] if rows else []
            content_lines = []
            
            # Add headers
            content_lines.append("CSV Headers: " + ", ".join(headers))
            content_lines.append(f"Total Rows: {len(rows) - 1}")
            content_lines.append("")
            
            # Add sample of data (first 10 rows for preview)
            content_lines.append("Sample Data:")
            for i, row in enumerate(rows[:11]):  # Header + 10 data rows
                content_lines.append("\t".join(row))
            
            if len(rows) > 11:
                content_lines.append(f"... and {len(rows) - 11} more rows")
            
            content = "\n".join(content_lines)
            
            file_upload = FileUpload(
                filename=filepath.name,
                content=content,
                file_type="csv",
                rows=len(rows) - 1,  # Exclude header
                columns=headers
            )
            
            self.uploaded_files.append(file_upload)
            print(f"✅ Successfully loaded CSV: {filepath.name} ({file_upload.rows} rows, {len(headers)} columns)")
            return file_upload
            
        except Exception as e:
            print(f"❌ Error loading CSV file: {e}")
            raise
    
    def open_json_file(self, filepath: str) -> FileUpload:
        """
        Tool to open and parse JSON files for AI analysis
        
        Args:
            filepath: Path to the JSON file
            
        Returns:
            FileUpload object with parsed JSON data
        """
        try:
            filepath = Path(filepath)
            if not filepath.exists():
                raise FileNotFoundError(f"File not found: {filepath}")
            
            if not filepath.suffix.lower() == '.json':
                raise ValueError("File must have .json extension")
            
            # Read and parse JSON
            with open(filepath, 'r', encoding='utf-8') as f:
                json_data = json.load(f)
            
            # Create a formatted string representation
            content_lines = []
            content_lines.append(f"JSON File: {filepath.name}")
            content_lines.append(f"Type: {type(json_data).__name__}")
            
            if isinstance(json_data, dict):
                content_lines.append(f"Keys: {list(json_data.keys())}")
            elif isinstance(json_data, list):
                content_lines.append(f"Array Length: {len(json_data)}")
                if json_data and isinstance(json_data[0], dict):
                    content_lines.append(f"Sample Keys: {list(json_data[0].keys())}")
            
            content_lines.append("")
            content_lines.append("Content Preview:")
            
            # Add formatted JSON (limited for large files)
            json_str = json.dumps(json_data, indent=2)
            if len(json_str) > 2000:  # Limit preview size
                json_str = json_str[:2000] + "\n... [Content truncated for preview]"
            
            content_lines.append(json_str)
            content = "\n".join(content_lines)
            
            file_upload = FileUpload(
                filename=filepath.name,
                content=content,
                file_type="json"
            )
            
            self.uploaded_files.append(file_upload)
            print(f"✅ Successfully loaded JSON: {filepath.name}")
            return file_upload
            
        except Exception as e:
            print(f"❌ Error loading JSON file: {e}")
            raise
    
    def open_text_file(self, filepath: str) -> FileUpload:
        """
        Tool to open and parse text files for AI analysis
        
        Args:
            filepath: Path to the text file
            
        Returns:
            FileUpload object with text file data
        """
        try:
            filepath = Path(filepath)
            if not filepath.exists():
                raise FileNotFoundError(f"File not found: {filepath}")
            
            if not filepath.suffix.lower() == '.txt':
                raise ValueError("File must have .txt extension")
            
            # Read text file
            with open(filepath, 'r', encoding='utf-8') as f:
                text_content = f.read()
            
            # Count lines and words for metadata
            lines = text_content.split('\n')
            line_count = len(lines)
            word_count = len(text_content.split())
            char_count = len(text_content)
            
            # Create formatted content with metadata
            content_lines = []
            content_lines.append(f"Text File: {filepath.name}")
            content_lines.append(f"Lines: {line_count}")
            content_lines.append(f"Words: {word_count}")
            content_lines.append(f"Characters: {char_count}")
            content_lines.append(f"File Size: {filepath.stat().st_size} bytes")
            content_lines.append("")
            
            # For trace files or other structured text, add sample lines
            if filepath.name.lower().endswith('trace.txt') or 'inst' in filepath.name.lower():
                content_lines.append("File Type: Instruction Trace (detected)")
                content_lines.append("")
            
            content_lines.append("Content Preview (first 50 lines):")
            content_lines.append("-" * 50)
            
            # Add first 50 lines for preview
            preview_lines = lines[:50]
            content_lines.extend(preview_lines)
            
            if line_count > 50:
                content_lines.append(f"\n... and {line_count - 50} more lines")
                content_lines.append("\nLast 10 lines:")
                content_lines.append("-" * 20)
                content_lines.extend(lines[-10:])
            
            # If file is very large, limit the content size
            content = "\n".join(content_lines)
            if len(content) > 8000:  # Limit for very large files
                content = content[:8000] + "\n\n[Content truncated for preview - use specific line ranges for detailed analysis]"
            
            file_upload = FileUpload(
                filename=filepath.name,
                content=content,
                file_type="txt",
                rows=line_count
            )
            
            self.uploaded_files.append(file_upload)
            print(f"✅ Successfully loaded text file: {filepath.name} ({line_count} lines, {word_count} words)")
            return file_upload
            
        except Exception as e:
            print(f"❌ Error loading text file: {e}")
            raise
    
    def list_uploaded_files(self) -> List[str]:
        """List all currently uploaded files"""
        if not self.uploaded_files:
            return ["No files currently uploaded."]
        
        file_list = []
        for i, file_upload in enumerate(self.uploaded_files, 1):
            info = f"{i}. {file_upload.filename} ({file_upload.file_type.upper()})"
            if file_upload.file_type == "csv":
                info += f" - {file_upload.rows} rows, {len(file_upload.columns)} columns"
            elif file_upload.file_type == "txt":
                info += f" - {file_upload.rows} lines"
            file_list.append(info)
        
        return file_list
    
    def clear_uploaded_files(self):
        """Clear all uploaded files"""
        self.uploaded_files.clear()
        print("✅ All uploaded files cleared.")
    
    def _get_file_context(self) -> str:
        """Get context string from all uploaded files"""
        if not self.uploaded_files:
            return ""
        
        context_parts = ["\n=== UPLOADED FILES CONTEXT ==="]
        for file_upload in self.uploaded_files:
            context_parts.append(f"\n--- {file_upload.filename} ({file_upload.file_type.upper()}) ---")
            context_parts.append(file_upload.content)
        
        context_parts.append("\n=== END UPLOADED FILES ===\n")
        return "\n".join(context_parts)
    
    async def chat(self, user_message: str) -> str:
        """
        Process user message and return AI response
        
        Args:
            user_message: User's input message
            
        Returns:
            AI assistant's response
        """
        try:
            # Prepare the full context
            file_context = self._get_file_context()
            
            # Combine system prompt with file context and user message
            full_prompt = f"{self.system_prompt}\n{file_context}\nUser: {user_message}"
            
            # Generate response
            response = await self.client.aio.models.generate_content(
                model=self.model_name,
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    temperature=0.1,  # Lower temperature for more consistent technical analysis
                    max_output_tokens=2048,
                    response_mime_type="text/plain"
                )
            )
            
            return response.text
            
        except Exception as e:
            return f"❌ Error generating response: {e}"
    
    def chat_sync(self, user_message: str) -> str:
        """Synchronous wrapper for chat method"""
        return asyncio.run(self.chat(user_message))


async def main():
    """Main interactive chatbot loop"""
    # Load environment variables
    load_dotenv()
    
    print("🔬 Chip Design Performance Analyzer")
    print("=" * 50)
    print("Specialized AI assistant for RISC-V and MIPS architecture analysis")
    print("\nCommands:")
    print("  /csv <filepath>   - Load CSV file for analysis")
    print("  /json <filepath>  - Load JSON file for analysis")
    print("  /txt <filepath>   - Load text file for analysis (e.g., traces, logs)")
    print("  /files            - List uploaded files")
    print("  /clear            - Clear all uploaded files")
    print("  /help             - Show this help")
    print("  /quit             - Exit the chatbot")
    print("\nType your performance analysis questions below:")
    print("=" * 50)
    
    # Initialize chatbot
    try:
        chatbot = ChipAnalyzerChatbot()
    except Exception as e:
        print(f"Failed to initialize chatbot: {e}")
        return
    
    while True:
        try:
            user_input = input("\n🔬 You: ").strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.startswith('/'):
                parts = user_input.split(' ', 1)
                command = parts[0].lower()
                
                if command == '/quit':
                    print("👋 Goodbye!")
                    break
                
                elif command == '/help':
                    print("\nCommands:")
                    print("  /csv <filepath>   - Load CSV file for analysis")
                    print("  /json <filepath>  - Load JSON file for analysis")
                    print("  /txt <filepath>   - Load text file for analysis (e.g., traces, logs)")
                    print("  /files            - List uploaded files")
                    print("  /clear            - Clear all uploaded files")
                    print("  /help             - Show this help")
                    print("  /quit             - Exit the chatbot")
                    continue
                
                elif command == '/files':
                    files = chatbot.list_uploaded_files()
                    print("\nUploaded Files:")
                    for file_info in files:
                        print(f"  {file_info}")
                    continue
                
                elif command == '/clear':
                    chatbot.clear_uploaded_files()
                    continue
                
                elif command == '/csv':
                    if len(parts) < 2:
                        print("❌ Usage: /csv <filepath>")
                        continue
                    
                    try:
                        chatbot.open_csv_file(parts[1])
                    except Exception as e:
                        print(f"❌ Error: {e}")
                    continue
                
                elif command == '/json':
                    if len(parts) < 2:
                        print("❌ Usage: /json <filepath>")
                        continue
                    
                    try:
                        chatbot.open_json_file(parts[1])
                    except Exception as e:
                        print(f"❌ Error: {e}")
                    continue
                
                elif command == '/txt':
                    if len(parts) < 2:
                        print("❌ Usage: /txt <filepath>")
                        continue
                    
                    try:
                        chatbot.open_text_file(parts[1])
                    except Exception as e:
                        print(f"❌ Error: {e}")
                    continue
                
                else:
                    print(f"❌ Unknown command: {command}")
                    continue
            
            # Regular chat message
            print("\n🤖 Analyzing...", end="", flush=True)
            response = await chatbot.chat(user_input)
            print("\r🤖 Assistant:", response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
