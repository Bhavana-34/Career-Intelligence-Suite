# 🎯 Career Intelligence Suite - AI-Powered Job Market & Resume Analysis

An intelligent MCP (Model Context Protocol) application that analyzes job markets, parses resumes, and provides personalized career recommendations using Llama 3.1 AI.

## 🌟 Features

### 1. **Job Market Intelligence** 📊
- Analyze trending skills for any job role
- Discover emerging skill requirements
- Get real-time market insights from job postings
- Supports multiple locations and job titles

### 2. **Resume Analysis** 📄
- Extract technical and soft skills from resumes
- Identify professional strengths
- Detect skill gaps and missing competencies
- Get actionable improvement suggestions

### 3. **Resume-Job Match Scoring** 🎯
- Calculate match percentage between resume and job requirements
- Identify aligned skills
- Highlight missing critical skills
- Receive personalized career recommendations

## 🏗️ Architecture

```
┌─────────────────────────┐
│   Streamlit UI          │
│  (Web Interface)        │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│   MCP Server            │
│  (Career Intel Suite)   │
├─────────────────────────┤
│ • job_market_analysis   │
│ • resume_analyzer       │
│ • resume_job_match      │
└────────────┬────────────┘
             │
      ┌──────┴──────────┬──────────────┐
      ▼                 ▼              ▼
  ┌────────┐       ┌──────────┐  ┌──────────┐
  │ Ollama │       │ JSearch  │  │ Instructor
  │ Llama  │       │   API    │  │ (JSON)
  │ 3.1    │       │          │  └──────────┘
  └────────┘       └──────────┘
```

## 📋 Prerequisites

- Python 3.10+
- Ollama running locally with Llama 3.1 model
- RapidAPI key for JSearch API
- uv (Python package manager)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd d:\ai-playground
uv sync
```

Or install manually:
```bash
pip install -r requirements.txt
```

### 2. Set up Environment Variables

Create a `.env` file:
```env
RAPIDAPI_KEY=your_rapidapi_key_here
```

Get your RapidAPI key:
1. Go to https://rapidapi.com/liteapi/api/jsearch
2. Sign up/Login
3. Copy your API key

### 3. Ensure Ollama is Running

```bash
# Start Ollama with Llama 3.1:8b model
ollama serve

# In another terminal, ensure the model is available
ollama pull llama3.1:8b
```

### 4. Start the MCP Server

In one terminal:
```bash
cd d:\ai-playground
uv run resume_mcp.py
```

You should see:
```
🚀 Starting Career Intelligence MCP Server...

Available tools:
1. job_market_analysis(job_role, location)
2. resume_analyzer(resume_text)
3. resume_job_match(resume_text, job_role, location)

✅ Server running. Waiting for client connections...
```

### 5. Start the Streamlit App

In another terminal:
```bash
cd d:\ai-playground
streamlit run streamlit_app.py
```

The app will open at: `http://localhost:8501`

## 📖 Usage Guide

### Tab 1: Job Intelligence 📊

1. Enter a **Job Role** (e.g., "Data Scientist", "Full Stack Engineer")
2. Enter a **Location** (e.g., "India", "USA", "Remote")
3. Click "Analyze Job Market"
4. View:
   - **Top Skills**: 5 most demanded skills
   - **Emerging Skills**: 3 up-and-coming skills
   - **Market Summary**: One-line insight about the market
5. Download results as JSON

### Tab 2: Resume Analyzer 📄

1. Choose input method:
   - **Paste Text**: Directly paste resume content
   - **Upload**: Upload TXT file (PDF support coming soon)
2. Click "Analyze Resume"
3. View:
   - **Detected Skills**: All skills extracted
   - **Strengths**: Top 3 professional strengths
   - **Missing Gaps**: Skill gaps in current resume
   - **Suggestions**: 3 actionable improvements
4. Download analysis as JSON

### Tab 3: Match Score 🎯

1. Enter target **Job Role** and **Location**
2. Paste or upload your **Resume**
3. Click "Calculate Match Score"
4. View:
   - **Match Percentage**: 0-100% score
   - **Aligned Skills**: Skills you already have
   - **Missing Skills**: Critical skills to develop
   - **Recommendations**: Personalized action items
   - **Market Insights**: Real market trends
5. Download full report

## 📊 Example Results

### Job Market Analysis
```json
{
  "job_role": "Data Scientist",
  "location": "India",
  "top_skills": [
    "Python",
    "Machine Learning",
    "SQL",
    "Deep Learning",
    "Data Analysis"
  ],
  "emerging_skills": [
    "Natural Language Processing",
    "Computer Vision",
    "Reinforcement Learning"
  ],
  "summary": "Drive business growth with expertise in ML and AI."
}
```

### Resume Analysis
```json
{
  "detected_skills": ["Python", "SQL", "ML", "Statistics"],
  "strengths": ["Strong analytical skills", "Proven ML background"],
  "missing_gaps": ["Docker", "Kubernetes", "Cloud platforms"],
  "suggestions": ["Learn containerization", "Get AWS certified"]
}
```

### Match Score
```json
{
  "job_role": "ML Engineer",
  "match_percentage": 82,
  "aligned_skills": ["Python", "ML", "SQL"],
  "missing_skills": ["Docker", "Kubernetes"],
  "recommendation": "You're a great fit! Focus on DevOps skills.",
  "market_summary": "ML engineers in India have strong demand..."
}
```

## 🔧 MCP Tools Documentation

### `job_market_analysis(job_role, location)`
**Purpose**: Analyze current job market for a specific role

**Parameters**:
- `job_role` (str): Job title to analyze (e.g., "Data Scientist")
- `location` (str): Geographic location (default: "india")

**Returns**:
- `job_role`: Input job role
- `location`: Input location
- `top_skills`: List of 5 most required skills
- `emerging_skills`: List of 3 emerging skills
- `summary`: Market insight summary

### `resume_analyzer(resume_text)`
**Purpose**: Extract and analyze resume content

**Parameters**:
- `resume_text` (str): Full resume text content

**Returns**:
- `detected_skills`: Extracted skills
- `strengths`: Identified strengths
- `missing_gaps`: Skill gaps
- `suggestions`: Improvement suggestions

### `resume_job_match(resume_text, job_role, location)`
**Purpose**: Calculate match score between resume and job requirements

**Parameters**:
- `resume_text` (str): Your resume content
- `job_role` (str): Target job position
- `location` (str): Job location (default: "india")

**Returns**:
- `match_percentage`: 0-100 compatibility score
- `aligned_skills`: Skills you already have
- `missing_skills`: Required skills to develop
- `recommendation`: Actionable next steps
- `market_summary`: Market context
- `job_role`, `location`: Reference information

## 🛠️ Technical Stack

| Component | Technology |
|-----------|------------|
| **MCP Server** | FastMCP |
| **LLM** | Ollama + Llama 3.1:8b |
| **Job Data** | JSearch API (RapidAPI) |
| **JSON Output** | Instructor + Pydantic |
| **Web UI** | Streamlit |
| **Python** | 3.10+ |

## 🐛 Troubleshooting

### Error: "Invalid JSON: EOF while parsing"
This happens when the MCP server is running but not receiving client connections. It's **normal** - just ignore it. The error appears in the MCP server terminal, not in the Streamlit app.

### Error: "Connection refused to localhost:11434"
- Ensure Ollama is running: `ollama serve`
- Verify Llama 3.1 is available: `ollama list`
- Pull it if missing: `ollama pull llama3.1:8b`

### Error: "RAPIDAPI_KEY not found"
- Create a `.env` file in the project root
- Add: `RAPIDAPI_KEY=your_key_here`
- Get your key from https://rapidapi.com

### Streamlit app won't connect to MCP
- Ensure `uv run resume_mcp.py` is running in another terminal
- Check no port conflicts on 8501 (Streamlit) and 11434 (Ollama)

## 📈 Next Steps & Enhancements

- [ ] PDF parsing for resume uploads
- [ ] Integration with LinkedIn profiles
- [ ] Salary predictions by location
- [ ] Skill progression recommendations
- [ ] Mock interview preparation
- [ ] Multi-language support
- [ ] Custom skill weighting

## 📝 Resume For Your Portfolio

**AI-Powered Job Market Intelligence & Resume Analyzer (MCP)**

- Built MCP tools using FastMCP and Ollama (Llama 3.1) for AI reasoning
- Integrated JSearch API for real-time job market intelligence across 8M+ postings
- Extracted trending and emerging skills from live job market data
- Implemented structured LLM outputs using Instructor and Pydantic for reliable JSON
- Developed resume-to-job matching algorithm with skill gap analysis
- Built interactive Streamlit dashboard for personalized career recommendations
- Deployed full-stack application with MCP server architecture

**Skills Demonstrated**:
- Model Context Protocol (MCP) & FastMCP
- LLM Integration (Ollama, Instructor)
- Data Analysis & NLP
- RESTful API Integration
- Full-Stack Development (Backend + Frontend)
- Web UI Design (Streamlit)
- Python Architecture & Design Patterns

## 📄 License

MIT License - Feel free to modify and use for your projects!

## 🤝 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## ❓ Questions?

Check the troubleshooting section above or review the code comments in:
- `resume_mcp.py` - MCP server implementation
- `streamlit_app.py` - Web UI implementation

---

**Made with ❤️ using FastMCP, Streamlit, and Ollama**
