import streamlit as st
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

# Page configuration
st.set_page_config(
    page_title="Career Intelligence Suite",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .success-text {
        color: #28a745;
        font-weight: bold;
    }
    .warning-text {
        color: #fd7e14;
        font-weight: bold;
    }
    .danger-text {
        color: #dc3545;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🎯 Career Intelligence Suite")
st.sidebar.markdown("---")
st.sidebar.info(
    """
    **AI-Powered Tools:**
    - 📊 Job Market Analysis
    - 📄 Resume Analysis
    - 🎯 Resume-Job Match Scoring
    
    Powered by:
    - Llama 3.1 (Ollama)
    - JSearch API
    - FastMCP
    """
)

# Create tabs
tab1, tab2, tab3 = st.tabs([
    "📊 Job Intelligence", 
    "📄 Resume Analyzer", 
    "🎯 Match Score"
])


# ===========================
# TAB 1: JOB INTELLIGENCE
# ===========================
with tab1:
    st.header("📊 Job Market Intelligence")
    st.markdown("Discover trending skills and market demands for any job role.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        job_role = st.text_input(
            "Job Role",
            value="Data Scientist",
            placeholder="e.g., Data Scientist, Software Engineer"
        )
    
    with col2:
        location = st.text_input(
            "Location",
            value="India",
            placeholder="e.g., India, USA, Remote"
        )
    
    if st.button("🔍 Analyze Job Market", key="job_analysis", use_container_width=True):
        try:
            with st.spinner(f"Analyzing {job_role} roles in {location}..."):
                result = job_market_analysis(job_role, location)
            
            # Display results
            st.success("✅ Analysis Complete!")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🔥 Top Skills")
                for i, skill in enumerate(result["top_skills"], 1):
                    st.markdown(f"**{i}. {skill}**")
            
            with col2:
                st.subheader("🚀 Emerging Skills")
                for i, skill in enumerate(result["emerging_skills"], 1):
                    st.markdown(f"**{i}. {skill}**")
            
            st.markdown("---")
            st.subheader("📈 Market Summary")
            st.info(result["summary"])
            
            # Export option
            st.markdown("---")
            st.subheader("💾 Export Results")
            import json
            json_data = json.dumps(result, indent=2)
            st.download_button(
                label="📥 Download as JSON",
                data=json_data,
                file_name=f"job_market_{job_role.replace(' ', '_')}.json",
                mime="application/json"
            )
        
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")


# ===========================
# TAB 2: RESUME ANALYZER
# ===========================
with tab2:
    st.header("📄 Resume Analysis")
    st.markdown("Upload or paste your resume to get detailed insights.")
    
    input_method = st.radio(
        "Select input method:",
        ["📝 Paste Resume Text", "📋 Upload Resume (Paste Content)"],
        horizontal=True
    )
    
    resume_text = ""
    
    if input_method == "📝 Paste Resume Text":
        resume_text = st.text_area(
            "Paste your resume here:",
            height=200,
            placeholder="Paste your resume content here..."
        )
    else:
        uploaded_file = st.file_uploader("Upload resume (TXT or PDF)", type=["txt", "pdf"])
        if uploaded_file:
            if uploaded_file.type == "text/plain":
                resume_text = uploaded_file.read().decode("utf-8")
            elif uploaded_file.type == "application/pdf":
                st.info("📌 For PDF files, please copy and paste the text content above.")
                st.markdown("**Note:** PDF parsing requires additional libraries. Paste the text instead.")
    
    if st.button("🔍 Analyze Resume", key="resume_analysis", use_container_width=True):
        if not resume_text or len(resume_text.strip()) < 10:
            st.error("❌ Please provide a resume with meaningful content.")
        else:
            try:
                with st.spinner("Analyzing your resume..."):
                    result = resume_analyzer(resume_text)
                
                st.success("✅ Analysis Complete!")
                
                # Display results in columns
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("💡 Detected Skills")
                    for skill in result["detected_skills"]:
                        st.markdown(f"• {skill}")
                
                with col2:
                    st.subheader("⭐ Strengths")
                    for strength in result["strengths"]:
                        st.markdown(f"• {strength}")
                
                st.markdown("---")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("⚠️ Missing Gaps")
                    for gap in result["missing_gaps"]:
                        st.markdown(f"• {gap}")
                
                with col2:
                    st.subheader("💬 Improvement Suggestions")
                    for i, suggestion in enumerate(result["suggestions"], 1):
                        st.markdown(f"**{i}.** {suggestion}")
                
                # Export option
                st.markdown("---")
                st.subheader("💾 Export Results")
                import json
                json_data = json.dumps(result, indent=2)
                st.download_button(
                    label="📥 Download Analysis as JSON",
                    data=json_data,
                    file_name="resume_analysis.json",
                    mime="application/json"
                )
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")


# ===========================
# TAB 3: MATCH SCORE
# ===========================
with tab3:
    st.header("🎯 Resume vs Job Match Score")
    st.markdown("See how well your resume matches a specific job role.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        match_job_role = st.text_input(
            "Target Job Role",
            value="Machine Learning Engineer",
            placeholder="e.g., Machine Learning Engineer"
        )
    
    with col2:
        match_location = st.text_input(
            "Job Location",
            value="India",
            placeholder="e.g., India, USA"
        )
    
    st.markdown("---")
    st.subheader("📄 Your Resume")
    
    match_input_method = st.radio(
        "Resume input method:",
        ["📝 Paste Text", "📋 Upload (Paste Content)"],
        horizontal=True,
        key="match_input"
    )
    
    match_resume_text = ""
    
    if match_input_method == "📝 Paste Text":
        match_resume_text = st.text_area(
            "Paste your resume:",
            height=150,
            placeholder="Paste your resume here...",
            key="match_textarea"
        )
    else:
        match_uploaded_file = st.file_uploader(
            "Upload resume (TXT or PDF)",
            type=["txt", "pdf"],
            key="match_uploader"
        )
        if match_uploaded_file:
            if match_uploaded_file.type == "text/plain":
                match_resume_text = match_uploaded_file.read().decode("utf-8")
            else:
                st.info("📌 For PDF files, please copy and paste the text content above.")
    
    if st.button("📊 Calculate Match Score", key="match_calc", use_container_width=True):
        if not match_resume_text or len(match_resume_text.strip()) < 10:
            st.error("❌ Please provide your resume.")
        else:
            try:
                with st.spinner(f"Calculating match score for {match_job_role}..."):
                    result = resume_job_match(
                        match_resume_text,
                        match_job_role,
                        match_location
                    )
                
                st.success("✅ Match Analysis Complete!")
                
                # Match Score Visualization
                match_pct = result["match_percentage"]
                
                col1, col2, col3 = st.columns([1, 2, 1])
                
                with col2:
                    # Color based on match percentage
                    if match_pct >= 80:
                        color = "🟢"
                        status = "Excellent Fit"
                    elif match_pct >= 60:
                        color = "🟡"
                        status = "Good Fit"
                    elif match_pct >= 40:
                        color = "🟠"
                        status = "Fair Fit"
                    else:
                        color = "🔴"
                        status = "Needs Work"
                    
                    st.markdown(f"""
                    <div style="text-align: center; padding: 20px; background-color: #f0f2f6; border-radius: 10px;">
                        <h2>{color} {match_pct}%</h2>
                        <h3>{status}</h3>
                        <p><strong>Job:</strong> {result['job_role']}</p>
                        <p><strong>Location:</strong> {result['location']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("---")
                
                # Aligned Skills
                st.subheader("✅ Aligned Skills")
                col1, col2 = st.columns([1, 1])
                with col1:
                    if result["aligned_skills"]:
                        for skill in result["aligned_skills"]:
                            st.markdown(f"✓ {skill}")
                    else:
                        st.info("No aligned skills found yet.")
                
                # Missing Skills
                st.subheader("❌ Missing Skills (Priority Areas)")
                with col2:
                    if result["missing_skills"]:
                        for skill in result["missing_skills"]:
                            st.markdown(f"✗ {skill}")
                    else:
                        st.success("You have all the required skills!")
                
                st.markdown("---")
                
                # Recommendations
                st.subheader("💡 Personalized Recommendation")
                st.info(result["recommendation"])
                
                st.markdown("---")
                
                st.subheader("📊 Market Insights")
                st.success(result["market_summary"])
                
                # Export option
                st.markdown("---")
                st.subheader("💾 Export Results")
                import json
                json_data = json.dumps(result, indent=2)
                st.download_button(
                    label="📥 Download Match Score Report",
                    data=json_data,
                    file_name="match_score_report.json",
                    mime="application/json"
                )
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.markdown("**Troubleshooting:**")
                st.markdown("- Ensure the MCP server is running: `uv run resume_mcp.py`")
                st.markdown("- Check your Ollama instance is running on localhost:11434")
                st.markdown("- Verify RAPIDAPI_KEY is set in your .env file")


# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p><strong>Career Intelligence Suite</strong> | Powered by Llama 3.1 + JSearch API</p>
    <p style="font-size: 12px;">Built with ❤️ using FastMCP, Streamlit, and Instructor</p>
</div>
""", unsafe_allow_html=True)
