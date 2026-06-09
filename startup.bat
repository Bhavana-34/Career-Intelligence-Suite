@echo off
REM Career Intelligence Suite - Windows Startup Script
REM Starts both the MCP server and Streamlit app in separate terminals

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║     🎯 CAREER INTELLIGENCE SUITE - STARTUP                ║
echo ║     AI-Powered Job Market ^& Resume Analysis              ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check if .env file exists
if not exist .env (
    echo ❌ ERROR: .env file not found
    echo.
    echo 📋 Please create .env file with:
    echo    RAPIDAPI_KEY=your_rapidapi_key_here
    echo.
    pause
    exit /b
)

REM Start MCP Server
echo 🚀 Starting MCP Server...
start "MCP Server - Career Intelligence Suite" cmd /k "cd /d %cd% && uv run resume_mcp.py"
timeout /t 2 /nobreak

REM Start Streamlit App
echo 💻 Starting Streamlit App...
start "Streamlit UI - Career Intelligence Suite" cmd /k "cd /d %cd% && streamlit run streamlit_app.py"
timeout /t 1 /nobreak

echo.
echo ✅ STARTUP COMPLETE!
echo.
echo 📋 WHAT'S RUNNING:
echo    ├─ MCP Server: http://localhost:11434 (background)
echo    └─ Streamlit App: http://localhost:8501 (opens in browser)
echo.
echo ⏳ WAIT A FEW SECONDS for both to fully start...
echo.
echo 🎯 FEATURES:
echo    ├─ 📊 Job Market Intelligence
echo    ├─ 📄 Resume Analyzer
echo    └─ 🎯 Resume-Job Match Scoring
echo.
echo ⚙️  TROUBLESHOOTING:
echo    • MCP shows "Waiting for client connections..." ^(normal^)
echo    • If Streamlit doesn't open, visit: http://localhost:8501
echo    • See README_CAREER_SUITE.md for detailed guide
echo.
echo ❌ TO STOP: Close both terminal windows
echo.
pause
