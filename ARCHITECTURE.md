# 🏗️ Career Intelligence Suite - Architecture & Design Documentation

## System Overview

Career Intelligence Suite is a full-stack AI application that combines Model Context Protocol (MCP), Large Language Models, and web interfaces to provide intelligent career guidance.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     CLIENT LAYER (Streamlit)                    │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  Job Intel   │  │   Resume     │  │   Match      │          │
│  │  Analysis    │  │   Analyzer   │  │   Score      │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
│         │                  │                  │                 │
│         └──────────────────┼──────────────────┘                 │
│                            │                                     │
└────────────────────────────┼─────────────────────────────────────┘
                             │ HTTP/RPC Calls
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   MCP SERVER LAYER (FastMCP)                    │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  Tool: job_market_analysis(role, location)             │  │
│  │  ├─ Fetches JSearch API                                │  │
│  │  ├─ Processes job descriptions                         │  │
│  │  └─ Returns structured JSON                            │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  Tool: resume_analyzer(text)                           │  │
│  │  ├─ Parses resume content                              │  │
│  │  ├─ Extracts skills and information                    │  │
│  │  └─ Returns analysis JSON                              │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  Tool: resume_job_match(resume, role, location)        │  │
│  │  ├─ Calls job_market_analysis internally               │  │
│  │  ├─ Calls resume_analyzer internally                   │  │
│  │  ├─ Compares and calculates match score                │  │
│  │  └─ Returns match report                               │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
└────────────────┬──────────────┬──────────────┬─────────────────┘
                 │              │              │
                 ▼              ▼              ▼
┌──────────────────────────────────────────────────────────────┐
│                    AI & DATA LAYER                           │
│                                                              │
│  ┌─────────────┐  ┌──────────────┐  ┌─────────────────┐    │
│  │   Ollama    │  │   Llama 3.1  │  │  Instructor     │    │
│  │   (Local)   │  │   (8B Model) │  │  JSON Output    │    │
│  └─────────────┘  └──────────────┘  └─────────────────┘    │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         Pydantic Models for Data Validation         │  │
│  │  • TrendingSkills                                   │  │
│  │  • ResumeAnalysis                                   │  │
│  │  • MatchScore                                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
└────────────────┬──────────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────────────────────────────┐
│                  EXTERNAL API LAYER                          │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         JSearch API (RapidAPI)                       │  │
│  │  Endpoint: /search                                   │  │
│  │  Data: 8M+ job postings                              │  │
│  │  Features: Real-time job market data                 │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend Layer (Streamlit)

**File**: `streamlit_app.py`

**Responsibilities**:
- User interface for all three features
- Form inputs and file uploads
- Result visualization and export
- Responsive design

**Key Components**:

```
streamlit_app.py
├─ Tab 1: Job Intelligence
│  ├─ Input: Job Role, Location
│  ├─ Output: Top Skills, Emerging Skills, Summary
│  └─ Export: JSON download
│
├─ Tab 2: Resume Analyzer
│  ├─ Input: Resume (Text/File)
│  ├─ Output: Skills, Strengths, Gaps, Suggestions
│  └─ Export: JSON download
│
└─ Tab 3: Match Score
   ├─ Input: Resume + Job Role + Location
   ├─ Output: Match %, Aligned Skills, Missing Skills, Recs
   └─ Export: JSON report
```

### 2. MCP Server Layer (FastMCP)

**File**: `resume_mcp.py`

**Server**: Running on localhost (via MCP protocol)

**Three Main Tools**:

#### Tool 1: `job_market_analysis(job_role, location)`

**Flow**:
```
Input: "Data Scientist", "India"
  ↓
JSearch API Call
  ├─ Query: "Data Scientist in India"
  ├─ Returns: 10-50 job postings
  └─ Fallback: Synthetic data if API fails
  ↓
Extract Job Descriptions
  ├─ Collect first 5 descriptions
  └─ Clean and combine text
  ↓
Llama 3.1 Analysis (via Instructor)
  ├─ System Prompt: "Extract skills and insights"
  ├─ User Query: Pass job descriptions
  └─ Response: Structured JSON (TrendingSkills)
  ↓
Output: {
  "top_skills": ["Python", "SQL", ...],
  "emerging_skills": ["NLP", "CV", ...],
  "summary": "Market insight text"
}
```

**Pydantic Model** (Data Validation):
```python
class TrendingSkills(BaseModel):
    top_skills: list[str]           # 5 most common skills
    emerging_skills: list[str]      # 3 upcoming skills
    summary: str                    # One-line insight
```

#### Tool 2: `resume_analyzer(resume_text)`

**Flow**:
```
Input: Resume text content
  ↓
Llama 3.1 Analysis
  ├─ System Prompt: "Analyze resume and extract data"
  ├─ Process: Skill extraction, strength identification
  └─ Instructor: Enforces JSON schema
  ↓
Output: {
  "detected_skills": ["Python", "SQL", ...],
  "strengths": ["Strong leadership", ...],
  "missing_gaps": ["Docker", "K8s", ...],
  "suggestions": ["Learn DevOps", ...]
}
```

**Pydantic Model**:
```python
class ResumeAnalysis(BaseModel):
    detected_skills: list[str]      # All extracted skills
    strengths: list[str]            # Top 3 strengths
    missing_gaps: list[str]         # Industry gaps
    suggestions: list[str]          # Improvement ideas
```

#### Tool 3: `resume_job_match(resume_text, job_role, location)`

**Flow**:
```
Input: Resume + "ML Engineer" + "India"
  ↓
Step 1: Get Market Requirements
  └─ Call job_market_analysis internally
  └─ Extract: top_skills + emerging_skills
  ↓
Step 2: Analyze Resume
  └─ Call resume_analyzer internally
  └─ Extract: detected_skills
  ↓
Step 3: Calculate Match Score
  ├─ Compare resume skills vs market skills
  ├─ Llama 3.1: Calculate percentage and gaps
  └─ Generate recommendations
  ↓
Output: {
  "match_percentage": 82,
  "aligned_skills": ["Python", "ML", ...],
  "missing_skills": ["Docker", "K8s", ...],
  "recommendation": "Focus on DevOps skills",
  "market_summary": "..."
}
```

**Pydantic Model**:
```python
class MatchScore(BaseModel):
    match_percentage: int           # 0-100
    missing_skills: list[str]       # Gap areas
    aligned_skills: list[str]       # Matching skills
    recommendation: str             # Action items
```

### 3. AI & LLM Layer

**LLM**: Ollama + Llama 3.1:8b (running locally)

**Integration**: OpenAI Python client (compatible with Ollama)

**JSON Structuring**: Instructor library
- Enforces Pydantic schema compliance
- Automatic retry on invalid JSON
- Fallback handling

**Configuration**:
```python
client = instructor.from_openai(
    OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama"
    ),
    mode=instructor.Mode.JSON
)
```

### 4. External Data Layer

**JSearch API** (via RapidAPI):
- Endpoint: `jsearch.p.rapidapi.com/search`
- Data: Real-time job postings
- Query Format: `"{job_role} in {location}"`
- Response: Job data with descriptions
- Fallback: Synthetic data if API fails

## Data Flow Examples

### Example 1: Job Market Analysis

```
User Input:
├─ job_role: "Data Scientist"
└─ location: "India"

Step 1: Fetch Jobs
┌─ JSearch API: "Data Scientist in India"
└─ Returns: [job1, job2, ..., job50]

Step 2: Extract Descriptions
┌─ Combine first 5 job descriptions
└─ Text: "Python, SQL, Deep Learning, ..."

Step 3: LLM Processing
┌─ Input to Llama 3.1:
│  "Analyze these job postings. Extract:
│   - Top 5 most common skills
│   - 3 emerging skills
│   - One-line market insight"
│
└─ Output: {
   "top_skills": ["Python", "SQL", ...],
   "emerging_skills": ["NLP", ...],
   "summary": "..."
  }

User Output:
├─ Display in Streamlit UI
├─ Format as JSON for export
└─ Cache for performance
```

### Example 2: Resume vs Job Match

```
User Input:
├─ resume_text: [full resume content]
├─ job_role: "ML Engineer"
└─ location: "India"

Parallel Processes:
┌─ Process A: job_market_analysis(ML Engineer, India)
│  └─ Returns: Market skills required
│
├─ Process B: resume_analyzer(resume_text)
│  └─ Returns: Your detected skills
│
└─ Process C: Compare & Score
   ├─ Extract market_skills: ["Python", "TensorFlow", ...]
   ├─ Extract resume_skills: ["Python", "ML", ...]
   ├─ Calculate overlap: 4/8 = 50%
   ├─ Identify gaps: ["TensorFlow", "Docker", ...]
   ├─ Generate recommendations via Llama
   └─ Return: {
      "match_percentage": 50,
      "missing_skills": ["TensorFlow", ...],
      "recommendation": "..."
     }

User Output:
├─ Match Score Visualization
├─ Skill Comparison
├─ Recommendations
└─ Market Context
```

## Key Design Patterns

### 1. Tool Composition
- Tools call each other internally
- `resume_job_match` uses both `job_market_analysis` and `resume_analyzer`
- Reduces code duplication
- Maintains separation of concerns

### 2. Error Handling
- Try-except in each tool
- API fallback to synthetic data
- Max retries with Instructor
- User-friendly error messages

### 3. Data Validation
- Pydantic models for all responses
- Type checking at runtime
- Instructor enforces schema compliance
- Prevents invalid JSON responses

### 4. Caching Strategy
- Streamlit caching with `@st.cache_data`
- Reduces API calls
- Faster user experience
- Respects user input changes

### 5. Modular Design
- Separation: Frontend, MCP, AI, Data
- Each component is independently testable
- Easy to add new features
- Supports scaling

## Performance Considerations

### Optimization Strategies

1. **API Calls**: Cache results per role+location combo
2. **LLM Calls**: Max retries = 3 (prevents infinite loops)
3. **Fallback Data**: Used when API is unavailable
4. **Streaming**: Streamlit handles partial results
5. **Async**: Future: Add async/concurrent calls

### Typical Response Times

| Operation | Time | Bottleneck |
|-----------|------|------------|
| Job Market Analysis | 5-10s | LLM inference + API |
| Resume Analysis | 3-5s | LLM inference |
| Match Score | 15-20s | Sequential tool calls |

## Security Considerations

1. **API Key Management**: Use .env file (gitignored)
2. **Input Validation**: Pydantic models validate all inputs
3. **No Data Storage**: No persistent data storage
4. **Local LLM**: Ollama runs locally (no data to external servers)
5. **HTTPS**: JSearch API uses HTTPS

## Extension Points

### Easy to Add

1. **New Job Markets**: Add location parameter support
2. **Interview Prep**: Add interview question generator
3. **Salary Predictions**: Integrate salary API
4. **Skill Recommendations**: Add learning path generator
5. **Export Formats**: Add PDF, Word, etc.

### Architecture Maintains

- Clean separation of concerns
- Pydantic model validation
- Tool composition flexibility
- Error handling consistency

## Testing Strategy

### Test Levels

1. **Unit Tests**: Individual functions in `resume_mcp.py`
2. **Integration Tests**: MCP tool combinations
3. **E2E Tests**: Full flow through Streamlit
4. **Manual Tests**: `test_mcp_tools.py` script

### Test Coverage

```
resume_mcp.py
├─ job_market_analysis()     → test_mcp_tools.py
├─ resume_analyzer()         → test_mcp_tools.py
├─ resume_job_match()        → test_mcp_tools.py
└─ Helper functions
   ├─ fetch_jobs_jsearch()
   ├─ fallback_jobs()
   └─ Data models
```

## Deployment Considerations

### Current Setup (Development)
- All components local
- No cloud dependencies
- Single-user Streamlit

### Future Deployment Options

1. **Docker Container**
   ```dockerfile
   FROM python:3.11
   RUN pip install -r requirements.txt
   EXPOSE 8501 11434
   ```

2. **Cloud Deployment** (Streamlit Cloud)
   - Frontend on Streamlit Cloud
   - MCP server on serverless (e.g., AWS Lambda)
   - Call via HTTP instead of direct import

3. **Microservices**
   - Separate MCP server service
   - Streamlit UI service
   - Load balancing for scale

## Cost Analysis

| Component | Cost |
|-----------|------|
| Ollama (Local) | Free |
| Llama 3.1 Model | Free |
| JSearch API | ~$0.50 per 100 calls |
| Streamlit (Local) | Free |
| Total Monthly | ~$5-20 |

---

## Summary

Career Intelligence Suite demonstrates:
- ✅ Modern AI integration with Ollama + Instructor
- ✅ MCP (Model Context Protocol) architecture
- ✅ Full-stack Python development
- ✅ API integration and data processing
- ✅ Responsive web UI with Streamlit
- ✅ Production-ready error handling
- ✅ Scalable and maintainable design

Perfect for portfolio showcasing advanced AI/software engineering skills!
