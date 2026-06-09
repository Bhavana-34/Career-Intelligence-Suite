#!/usr/bin/env python
"""
Career Intelligence Suite - Startup Manager

Run this script to start both the MCP server and Streamlit app.
It will open them in separate terminal windows.
"""

import subprocess
import time
import sys
import os
from pathlib import Path

def print_banner():
    banner = """
    ╔════════════════════════════════════════════════════════════╗
    ║     🎯 CAREER INTELLIGENCE SUITE - STARTUP                ║
    ║                                                            ║
    ║  AI-Powered Job Market & Resume Analysis System          ║
    ╚════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_requirements():
    """Check if all required packages are installed"""
    print("\n📋 Checking requirements...")
    
    required = ['streamlit', 'instructor', 'pydantic', 'mcp', 'fastmcp', 'requests']
    missing = []
    
    for package in required:
        try:
            __import__(package.replace('-', '_'))
            print(f"  ✓ {package}")
        except ImportError:
            missing.append(package)
            print(f"  ✗ {package}")
    
    if missing:
        print(f"\n❌ Missing packages: {', '.join(missing)}")
        print("\nInstall with: uv sync")
        return False
    
    print("\n✅ All packages installed!")
    return True

def check_env_file():
    """Check if .env file exists with RAPIDAPI_KEY"""
    print("\n📝 Checking environment configuration...")
    
    env_file = Path('.env')
    if not env_file.exists():
        print("  ⚠️  .env file not found")
        print("  📋 Create .env file with:")
        print("      RAPIDAPI_KEY=your_rapidapi_key_here")
        return False
    
    with open(env_file) as f:
        content = f.read()
        if 'RAPIDAPI_KEY' not in content:
            print("  ⚠️  RAPIDAPI_KEY not found in .env")
            print("  📋 Add it to your .env file")
            return False
    
    print("  ✓ .env file configured")
    return True

def check_ollama():
    """Check if Ollama is running"""
    print("\n🤖 Checking Ollama setup...")
    
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            print("  ✓ Ollama is running")
            models = response.json().get('models', [])
            llama_found = any('llama3.1' in str(m) for m in models)
            if llama_found:
                print("  ✓ Llama 3.1 model found")
                return True
            else:
                print("  ⚠️  Llama 3.1 model not found")
                print("  📋 Install with: ollama pull llama3.1:8b")
                return False
    except Exception as e:
        print(f"  ✗ Ollama not responding")
        print(f"  📋 Start Ollama with: ollama serve")
        return False

def start_mcp_server():
    """Start MCP server in a new terminal"""
    print("\n🚀 Starting MCP Server...")
    
    if sys.platform == 'win32':
        # Windows
        cmd = f'start cmd /k "cd {os.getcwd()} && uv run resume_mcp.py"'
        subprocess.Popen(cmd, shell=True)
    else:
        # Linux/Mac
        cmd = ['gnome-terminal', '--', 'bash', '-c', f'cd {os.getcwd()} && uv run resume_mcp.py; exec bash']
        try:
            subprocess.Popen(cmd)
        except FileNotFoundError:
            # Fallback to xterm if gnome-terminal not available
            cmd = ['xterm', '-e', f'cd {os.getcwd()} && uv run resume_mcp.py']
            subprocess.Popen(cmd)
    
    print("  ✓ MCP Server starting...")
    time.sleep(2)

def start_streamlit_app():
    """Start Streamlit app"""
    print("\n💻 Starting Streamlit App...")
    
    if sys.platform == 'win32':
        cmd = f'start cmd /k "cd {os.getcwd()} && streamlit run streamlit_app.py"'
        subprocess.Popen(cmd, shell=True)
    else:
        cmd = ['gnome-terminal', '--', 'bash', '-c', f'cd {os.getcwd()} && streamlit run streamlit_app.py; exec bash']
        try:
            subprocess.Popen(cmd)
        except FileNotFoundError:
            cmd = ['xterm', '-e', f'cd {os.getcwd()} && streamlit run streamlit_app.py']
            subprocess.Popen(cmd)
    
    print("  ✓ Streamlit App starting...")
    time.sleep(1)

def print_instructions():
    """Print startup instructions"""
    print("\n" + "="*60)
    print("✅ STARTUP COMPLETE!")
    print("="*60)
    
    instructions = """
    📋 WHAT'S RUNNING:
    ├─ MCP Server: http://localhost:11434 (background)
    └─ Streamlit App: http://localhost:8501 (opens in browser)
    
    ⏳ WAIT A FEW SECONDS for both to fully start...
    
    🎯 FEATURES AVAILABLE:
    ├─ 📊 Job Market Intelligence
    ├─ 📄 Resume Analyzer
    └─ 🎯 Resume-Job Match Scoring
    
    ⚙️ TROUBLESHOOTING:
    • MCP Server shows "Waiting for client connections..." ✓ (normal)
    • Streamlit may show connection errors initially - give it a moment
    • If Streamlit doesn't open automatically, visit: http://localhost:8501
    
    📖 DOCUMENTATION:
    • See README_CAREER_SUITE.md for detailed usage guide
    • Check resume_mcp.py for MCP tool definitions
    • Review streamlit_app.py for UI implementation
    
    ❌ TO STOP:
    • Close both terminal windows
    • Or press Ctrl+C in either window
    
    🎓 RESUME FOR PORTFOLIO:
    AI-Powered Job Market Intelligence & Resume Analyzer (MCP)
    - Built MCP tools using FastMCP and Ollama (Llama 3.1)
    - Integrated JSearch API for real-time job market intelligence
    - Extracted trending and emerging skills from job postings
    - Implemented structured LLM outputs using Instructor and Pydantic
    - Developed resume-to-job matching with skill gap analysis
    - Built interactive Streamlit dashboard for career recommendations
    
    """
    print(instructions)

def main():
    """Main startup routine"""
    print_banner()
    
    # Check requirements
    if not check_requirements():
        print("\n⚠️  Please install dependencies first:")
        print("   uv sync")
        return
    
    # Check environment
    if not check_env_file():
        print("\n⚠️  Please configure .env file first")
        return
    
    # Check Ollama
    if not check_ollama():
        print("\n⚠️  Please start Ollama first:")
        print("   ollama serve")
        print("\nAfter starting Ollama, run this script again.")
        return
    
    # Start services
    start_mcp_server()
    start_streamlit_app()
    
    # Print instructions
    print_instructions()

if __name__ == "__main__":
    main()
