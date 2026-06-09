"""
Career Intelligence Suite - MCP Tools Test Script

This script tests all three MCP tools to verify they're working correctly.
Run this to validate your setup before using the Streamlit app.
"""

import sys
import os
from pathlib import Path

# Add the workspace to Python path
sys.path.insert(0, str(Path(__file__).parent))

from resume_mcp import (
    job_market_analysis,
    resume_analyzer,
    resume_job_match
)

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def test_job_market_analysis():
    """Test 1: Job Market Analysis"""
    print_header("TEST 1: Job Market Analysis")
    
    try:
        print("\n🔄 Analyzing 'Data Scientist' role in 'India'...")
        result = job_market_analysis("Data Scientist", "India")
        
        print("\n✅ SUCCESS!")
        print(f"\n📊 Results:")
        print(f"  Job Role: {result['job_role']}")
        print(f"  Location: {result['location']}")
        print(f"\n  🔥 Top Skills ({len(result['top_skills'])}):")
        for i, skill in enumerate(result['top_skills'], 1):
            print(f"    {i}. {skill}")
        
        print(f"\n  🚀 Emerging Skills ({len(result['emerging_skills'])}):")
        for i, skill in enumerate(result['emerging_skills'], 1):
            print(f"    {i}. {skill}")
        
        print(f"\n  📈 Summary: {result['summary']}")
        
        return True
    
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        return False

def test_resume_analyzer():
    """Test 2: Resume Analyzer"""
    print_header("TEST 2: Resume Analyzer")
    
    sample_resume = """
    JOHN DOE
    john.doe@example.com | LinkedIn: linkedin.com/in/johndoe
    
    PROFESSIONAL SUMMARY
    Data Scientist with 5 years of experience in machine learning and data analysis.
    Expert in Python, SQL, and statistical modeling.
    
    TECHNICAL SKILLS
    - Programming: Python, R, SQL, Java
    - Machine Learning: Scikit-learn, TensorFlow, PyTorch
    - Data Analysis: Pandas, NumPy, Matplotlib
    - Databases: PostgreSQL, MongoDB
    - Cloud: AWS, Google Cloud
    - Tools: Git, Docker, Jupyter, Tableau
    
    PROFESSIONAL EXPERIENCE
    
    Data Scientist | Tech Company | 2020-Present
    - Built ML models for customer churn prediction (95% accuracy)
    - Led data analysis team of 3 engineers
    - Optimized data pipelines reducing processing time by 40%
    - Developed Python-based analytics dashboard
    
    Junior Data Scientist | StartUp Inc | 2019-2020
    - Conducted exploratory data analysis on 10M+ records
    - Created statistical models for business forecasting
    - Automated reporting processes using Python scripts
    
    EDUCATION
    Bachelor of Science in Computer Science
    University of Technology, 2019
    
    CERTIFICATIONS
    - AWS Certified Cloud Practitioner
    - Machine Learning Specialization (Coursera)
    """
    
    try:
        print("\n🔄 Analyzing sample resume...")
        result = resume_analyzer(sample_resume)
        
        print("\n✅ SUCCESS!")
        print(f"\n📄 Results:")
        
        print(f"\n  💡 Detected Skills ({len(result['detected_skills'])}):")
        for i, skill in enumerate(result['detected_skills'][:10], 1):
            print(f"    {i}. {skill}")
        if len(result['detected_skills']) > 10:
            print(f"    ... and {len(result['detected_skills']) - 10} more")
        
        print(f"\n  ⭐ Strengths ({len(result['strengths'])}):")
        for i, strength in enumerate(result['strengths'], 1):
            print(f"    {i}. {strength}")
        
        print(f"\n  ⚠️ Missing Gaps ({len(result['missing_gaps'])}):")
        for i, gap in enumerate(result['missing_gaps'], 1):
            print(f"    {i}. {gap}")
        
        print(f"\n  💬 Suggestions ({len(result['suggestions'])}):")
        for i, suggestion in enumerate(result['suggestions'], 1):
            print(f"    {i}. {suggestion}")
        
        return True
    
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        return False

def test_resume_job_match():
    """Test 3: Resume vs Job Match Score"""
    print_header("TEST 3: Resume vs Job Match Score")
    
    sample_resume = """
    JANE SMITH
    jane@example.com
    
    SKILLS: Python, Machine Learning, SQL, TensorFlow, PyTorch, Docker, Kubernetes
    EXPERIENCE: 3 years as ML Engineer
    
    PROFESSIONAL EXPERIENCE
    ML Engineer at AI Company (2021-Present)
    - Developed ML models for production
    - Worked with cloud platforms (AWS, GCP)
    - Mentored junior engineers
    
    EDUCATION
    BS Computer Science
    """
    
    try:
        print("\n🔄 Calculating match for 'Machine Learning Engineer' in 'India'...")
        result = resume_job_match(
            sample_resume,
            "Machine Learning Engineer",
            "India"
        )
        
        print("\n✅ SUCCESS!")
        print(f"\n🎯 Results:")
        print(f"  Job Role: {result['job_role']}")
        print(f"  Location: {result['location']}")
        
        # Match percentage with color coding
        match_pct = result['match_percentage']
        if match_pct >= 80:
            status = "🟢 EXCELLENT FIT"
        elif match_pct >= 60:
            status = "🟡 GOOD FIT"
        elif match_pct >= 40:
            status = "🟠 FAIR FIT"
        else:
            status = "🔴 NEEDS WORK"
        
        print(f"\n  Match Percentage: {match_pct}% {status}")
        
        print(f"\n  ✅ Aligned Skills ({len(result['aligned_skills'])}):")
        for i, skill in enumerate(result['aligned_skills'], 1):
            print(f"    {i}. {skill}")
        
        print(f"\n  ❌ Missing Skills ({len(result['missing_skills'])}):")
        for i, skill in enumerate(result['missing_skills'], 1):
            print(f"    {i}. {skill}")
        
        print(f"\n  💡 Recommendation: {result['recommendation']}")
        print(f"\n  📊 Market Insight: {result['market_summary']}")
        
        return True
    
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        return False

def print_summary(results):
    """Print test summary"""
    print_header("TEST SUMMARY")
    
    tests = [
        ("Job Market Analysis", results[0]),
        ("Resume Analyzer", results[1]),
        ("Resume-Job Match", results[2])
    ]
    
    print("\n")
    passed = 0
    for name, result in tests:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"  {status}: {name}")
        if result:
            passed += 1
    
    print(f"\n{'='*70}")
    print(f"  Total: {passed}/3 tests passed")
    print(f"{'='*70}\n")
    
    if passed == 3:
        print("🎉 ALL TESTS PASSED! Your setup is ready to go!")
        print("\nNext steps:")
        print("  1. Run: streamlit run streamlit_app.py")
        print("  2. Visit: http://localhost:8501")
        print("  3. Start exploring the features!\n")
        return True
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        print("\nTroubleshooting:")
        print("  1. Ensure Ollama is running: ollama serve")
        print("  2. Verify .env file has RAPIDAPI_KEY")
        print("  3. Check internet connection for API calls\n")
        return False

def main():
    """Run all tests"""
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║  🧪 CAREER INTELLIGENCE SUITE - MCP TOOLS TEST            ║
    ║                                                            ║
    ║  Testing all three MCP tools...                           ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    print("\n⚠️  Make sure you have:")
    print("  • Ollama running: ollama serve")
    print("  • .env file configured with RAPIDAPI_KEY")
    print("  • Internet connection for API calls\n")
    
    input("Press Enter to start tests...")
    
    results = []
    results.append(test_job_market_analysis())
    results.append(test_resume_analyzer())
    results.append(test_resume_job_match())
    
    success = print_summary(results)
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
