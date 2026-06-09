import instructor
from openai import OpenAI
from pydantic import BaseModel

client = instructor.from_openai(
    OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"),
    mode=instructor.Mode.JSON,
)

class ResumeScore(BaseModel):
    score: int
    strengths: list[str]
    gaps: list[str]

result = client.chat.completions.create(
    model="llama3.2",
    response_model=ResumeScore,
    max_retries=3,
    messages=[
        {
            "role": "system",
            "content": "You are a resume evaluator. Always respond with valid JSON only. No extra text."
        },
        {
            "role": "user",
            "content": """Score this resume for a data science role.
            
            Resume: Strong Python, ML projects with PyTorch, no SQL mentioned.
            
            Return JSON with exactly these fields:
            - score: integer 0-100
            - strengths: list of strings
            - gaps: list of strings"""
        }
    ],
)

print("Score:", result.score)
print("Strengths:", result.strengths)
print("Gaps:", result.gaps)