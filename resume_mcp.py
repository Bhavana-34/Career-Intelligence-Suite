from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel
import instructor
from openai import OpenAI
import requests
import os
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# MCP Server
mcp = FastMCP("Career Intelligence Suite")

# LLM Client (Ollama)
client = instructor.from_openai(
    OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"),
    mode=instructor.Mode.JSON,
)

# RapidAPI Key
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")


# -----------------------------
# Data Models
# -----------------------------
class TrendingSkills(BaseModel):
    top_skills: list[str]
    emerging_skills: list[str]
    summary: str


class ResumeAnalysis(BaseModel):
    detected_skills: list[str]
    strengths: list[str]
    missing_gaps: list[str]
    suggestions: list[str]


class MatchScore(BaseModel):
    match_percentage: int
    missing_skills: list[str]
    aligned_skills: list[str]
    recommendation: str


# -----------------------------
# API CALL (JSearch)
# -----------------------------
def fetch_jobs_jsearch(job_role: str, location: str):
    url = "https://jsearch.p.rapidapi.com/search"

    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }

    params = {
        "query": f"{job_role} in {location}",
        "page": "1"
    }

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        return response.json().get("data", [])
    except Exception as e:
        print("❌ API Error:", e)
        return None


# -----------------------------
# FALLBACK DATA
# -----------------------------
def fallback_jobs():
    print("⚠️ Using fallback data")

    return [
        {
            "job_description": "Python, Machine Learning, SQL, Deep Learning, NLP"
        },
        {
            "job_description": "Data Analysis, Pandas, TensorFlow, APIs, Statistics"
        }
    ]


# ===========================
# MCP TOOL 1: JOB MARKET ANALYSIS
# ===========================
@mcp.tool()
def job_market_analysis(job_role: str, location: str = "india") -> dict:
    """Analyze job market for a specific role and location.
    
    Returns trending skills, emerging skills, and market insights.
    """
    jobs = fetch_jobs_jsearch(job_role, location)
    if not jobs:
        jobs = fallback_jobs()

    descriptions = "\n---\n".join([
        job.get("job_description", "") for job in jobs[:5]
    ])

    result = client.chat.completions.create(
        model="llama3.1:8b",
        response_model=TrendingSkills,
        max_retries=3,
        messages=[
            {
                "role": "system",
                "content": """Return valid JSON with exactly these fields:
                {
                  "top_skills": ["skill1","skill2","skill3","skill4","skill5"],
                  "emerging_skills": ["skill1","skill2","skill3"],
                  "summary": "one line market insight"
                }"""
            },
            {
                "role": "user",
                "content": f"""Analyze job postings for {job_role} roles in {location}.

Extract:
- Top 5 most common skills
- 3 emerging skills  
- One-line market insight

Job Postings:
{descriptions}"""
            }
        ]
    )

    return {
        "job_role": job_role,
        "location": location,
        "top_skills": result.top_skills,
        "emerging_skills": result.emerging_skills,
        "summary": result.summary
    }


# ===========================
# MCP TOOL 2: RESUME ANALYZER
# ===========================
@mcp.tool()
def resume_analyzer(resume_text: str) -> dict:
    """Analyze a resume to extract skills, strengths, and identify gaps.
    
    Provide the full resume text as input.
    """
    result = client.chat.completions.create(
        model="llama3.1:8b",
        response_model=ResumeAnalysis,
        max_retries=3,
        messages=[
            {
                "role": "system",
                "content": """Analyze the resume and return JSON with exactly these fields:
                {
                  "detected_skills": ["skill1", "skill2", ...],
                  "strengths": ["strength1", "strength2", ...],
                  "missing_gaps": ["gap1", "gap2", ...],
                  "suggestions": ["suggestion1", "suggestion2", ...]
                }"""
            },
            {
                "role": "user",
                "content": f"""Analyze this resume:

{resume_text}

Identify:
1. All technical and soft skills mentioned
2. Top 3 strengths
3. Industry gaps or missing skills
4. 3 actionable improvement suggestions"""
            }
        ]
    )

    return {
        "detected_skills": result.detected_skills,
        "strengths": result.strengths,
        "missing_gaps": result.missing_gaps,
        "suggestions": result.suggestions
    }


# ===========================
# MCP TOOL 3: RESUME vs JOB MATCH SCORE
# ===========================
@mcp.tool()
def resume_job_match(resume_text: str, job_role: str, location: str = "india") -> dict:
    """Calculate match score between resume and job requirements.
    
    Analyzes resume against job market requirements for a specific role.
    """
    # Get job market requirements
    market_data = job_market_analysis(job_role, location)
    market_skills = market_data["top_skills"] + market_data["emerging_skills"]
    
    # Analyze resume
    resume_data = resume_analyzer(resume_text)
    resume_skills = resume_data["detected_skills"]

    # Calculate match
    result = client.chat.completions.create(
        model="llama3.1:8b",
        response_model=MatchScore,
        max_retries=3,
        messages=[
            {
                "role": "system",
                "content": """Analyze job fit and return JSON with exactly these fields:
                {
                  "match_percentage": 75,
                  "missing_skills": ["skill1", "skill2"],
                  "aligned_skills": ["skill1", "skill2"],
                  "recommendation": "actionable next steps"
                }"""
            },
            {
                "role": "user",
                "content": f"""Calculate match score between resume and {job_role} role in {location}.

Resume Skills: {resume_skills}
Job Market Skills: {market_skills}

Return:
1. Match percentage (0-100)
2. Missing critical skills
3. Aligned skills
4. Actionable recommendations"""
            }
        ]
    )

    return {
        "job_role": job_role,
        "location": location,
        "match_percentage": result.match_percentage,
        "missing_skills": result.missing_skills,
        "aligned_skills": result.aligned_skills,
        "recommendation": result.recommendation,
        "market_summary": market_data["summary"]
    }


# ===========================
# BACKWARD COMPATIBILITY
# ===========================
@mcp.tool()
def get_trending_skills(job_role: str, location: str = "india") -> dict:
    """Legacy: Get trending skills for a job role. Use job_market_analysis instead."""
    return job_market_analysis(job_role, location)


# ===========================
# MAIN
# ===========================
if __name__ == "__main__":
    print("🚀 Starting Career Intelligence MCP Server...")
    print("\nAvailable tools:")
    print("1. job_market_analysis(job_role, location)")
    print("2. resume_analyzer(resume_text)")
    print("3. resume_job_match(resume_text, job_role, location)")
    print("\n✅ Server running. Waiting for client connections...\n")
    mcp.run()