# 🚀 Quick Start Guide - Career Intelligence Suite

## 30-Second Setup

### Step 1: Install Dependencies
```bash
uv sync
```

### Step 2: Create `.env` File
Copy from `.env.example`:
```
RAPIDAPI_KEY=your_key_from_https://rapidapi.com
```

### Step 3: Start Ollama
```bash
ollama serve
```

### Step 4: Run the Application

**Option A: Use Startup Script (Recommended)**
```bash
python startup.py
```
Or on Windows:
```bash
startup.bat
```

**Option B: Manual Start**

Terminal 1:
```bash
uv run resume_mcp.py
```

Terminal 2:
```bash
streamlit run streamlit_app.py
```

## ✅ You're Done!

- 🌐 Streamlit will open at http://localhost:8501
- 🤖 MCP Server runs in the background
- 🎯 Start using the three features

---

## 🎯 Quick Feature Guide

### Feature 1: Job Market Analysis 📊
```
Input: Job Role + Location
↓
Output: Top Skills, Emerging Skills, Market Insight
```

### Feature 2: Resume Analyzer 📄
```
Input: Resume Text
↓
Output: Skills, Strengths, Gaps, Suggestions
```

### Feature 3: Match Score 🎯
```
Input: Resume + Target Job Role
↓
Output: Match %, Aligned Skills, Missing Skills, Recommendations
```

---

## ⚠️ Common Issues

| Issue | Solution |
|-------|----------|
| "Connection refused" | Start Ollama: `ollama serve` |
| "RAPIDAPI_KEY not found" | Create .env file with your key |
| Streamlit shows errors | Wait 5 seconds, refresh page |
| "Model not found" | Run: `ollama pull llama3.1:8b` |

---

## 📚 Next Steps

1. Read [README_CAREER_SUITE.md](README_CAREER_SUITE.md) for full documentation
2. Try each feature in the Streamlit app
3. Export results as JSON for your records
4. Use insights to improve your resume/skills

---

## 🎓 Portfolio Building

You just built:
- ✅ MCP Server with FastMCP
- ✅ LLM Integration with Instructor
- ✅ Streamlit Web UI
- ✅ API Integration (JSearch)
- ✅ Full-Stack Application

Perfect project for your resume! 🚀
