"""
app.py — SkillLens AI: Intelligent Resume Analyzer & Career Insight Platform
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import json
import time
import os

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SkillLens AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

:root {
    --bg: #0a0a0f;
    --surface: #111118;
    --surface2: #1a1a26;
    --border: #2a2a3d;
    --accent: #6c63ff;
    --accent2: #00d4aa;
    --accent3: #ff6b6b;
    --text: #e8e8f0;
    --muted: #7a7a9a;
    --success: #00d4aa;
    --warning: #ffd166;
    --danger: #ff6b6b;
}

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Space Grotesk', sans-serif;
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { background: var(--surface) !important; border-right: 1px solid var(--border); }

/* Hide default streamlit elements */
#MainMenu, footer, header { visibility: hidden; }

.main .block-container {
    padding: 2rem 3rem;
    max-width: 1400px;
}

/* Hero Header */
.hero-header {
    text-align: center;
    padding: 3rem 0 2rem;
    position: relative;
}
.hero-header::before {
    content: '';
    position: absolute;
    top: 0; left: 50%;
    transform: translateX(-50%);
    width: 600px; height: 300px;
    background: radial-gradient(ellipse at center, rgba(108,99,255,0.15) 0%, transparent 70%);
    pointer-events: none;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, rgba(108,99,255,0.2), rgba(0,212,170,0.2));
    border: 1px solid rgba(108,99,255,0.4);
    border-radius: 100px;
    padding: 0.3rem 1rem;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 1.2rem;
}
.hero-title {
    font-size: 3.5rem;
    font-weight: 700;
    line-height: 1.1;
    margin: 0 0 1rem;
    background: linear-gradient(135deg, #ffffff 0%, #a8a4ff 50%, #00d4aa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-subtitle {
    color: var(--muted);
    font-size: 1.1rem;
    font-weight: 400;
    max-width: 550px;
    margin: 0 auto 2.5rem;
    line-height: 1.7;
}

/* Cards */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.card:hover { border-color: rgba(108,99,255,0.4); }
.card-title {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 1rem;
}

/* Score Ring */
.score-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 2rem 0;
}
.score-ring {
    width: 160px;
    height: 160px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    position: relative;
    margin-bottom: 1rem;
}
.score-number {
    font-size: 2.8rem;
    font-weight: 700;
    font-family: 'DM Mono', monospace;
    line-height: 1;
}
.score-label {
    font-size: 0.65rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
    margin-top: 0.3rem;
}

/* Skill Tags */
.skill-tag {
    display: inline-block;
    padding: 0.3rem 0.8rem;
    border-radius: 100px;
    font-size: 0.8rem;
    font-weight: 500;
    margin: 0.2rem;
    font-family: 'DM Mono', monospace;
}
.skill-match {
    background: rgba(0,212,170,0.12);
    border: 1px solid rgba(0,212,170,0.35);
    color: var(--success);
}
.skill-missing {
    background: rgba(255,107,107,0.12);
    border: 1px solid rgba(255,107,107,0.35);
    color: var(--danger);
}
.skill-extra {
    background: rgba(108,99,255,0.12);
    border: 1px solid rgba(108,99,255,0.35);
    color: var(--accent);
}

/* Progress Bars */
.progress-wrap {
    margin-bottom: 1rem;
}
.progress-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.4rem;
    font-size: 0.85rem;
    color: var(--text);
}
.progress-bar-bg {
    height: 6px;
    background: var(--surface2);
    border-radius: 100px;
    overflow: hidden;
}
.progress-bar-fill {
    height: 100%;
    border-radius: 100px;
    transition: width 0.8s ease;
}

/* Job Role Cards */
.job-card {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 0.75rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.job-card:hover {
    border-color: rgba(108,99,255,0.5);
    background: rgba(108,99,255,0.05);
}
.job-role-name {
    font-weight: 600;
    font-size: 1rem;
    color: var(--text);
}
.job-role-desc {
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 0.2rem;
}
.job-score-badge {
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    color: white;
    font-weight: 700;
    font-family: 'DM Mono', monospace;
    font-size: 1rem;
    padding: 0.4rem 1rem;
    border-radius: 100px;
    white-space: nowrap;
}

/* Suggestion Items */
.suggestion-item {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 0 10px 10px 0;
    padding: 0.9rem 1.2rem;
    margin-bottom: 0.6rem;
    font-size: 0.9rem;
    line-height: 1.5;
    color: var(--text);
}

/* Step Indicators */
.step-row {
    display: flex;
    gap: 0.5rem;
    margin-bottom: 2rem;
    justify-content: center;
}
.step-item {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    color: var(--muted);
    font-size: 0.8rem;
    font-weight: 500;
}
.step-item.active { color: var(--accent); }
.step-item.done { color: var(--success); }
.step-dot {
    width: 28px; height: 28px;
    border-radius: 50%;
    background: var(--surface2);
    border: 1.5px solid var(--border);
    display: flex; align-items: center; justify-content: center;
    font-size: 0.7rem; font-weight: 700;
}
.step-item.active .step-dot {
    background: rgba(108,99,255,0.2);
    border-color: var(--accent);
    color: var(--accent);
}
.step-item.done .step-dot {
    background: rgba(0,212,170,0.2);
    border-color: var(--success);
    color: var(--success);
}
.step-divider {
    flex: 1;
    max-width: 80px;
    height: 1px;
    background: var(--border);
    margin: auto;
}

/* Stat Boxes */
.stat-box {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem;
    text-align: center;
}
.stat-value {
    font-size: 2rem;
    font-weight: 700;
    font-family: 'DM Mono', monospace;
}
.stat-label {
    font-size: 0.75rem;
    color: var(--muted);
    margin-top: 0.2rem;
    letter-spacing: 0.05em;
}

/* File uploader override */
[data-testid="stFileUploader"] {
    background: var(--surface2) !important;
    border: 2px dashed var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: var(--accent) !important;
}

/* Text area override */
[data-baseweb="textarea"] textarea {
    background: var(--surface2) !important;
    color: var(--text) !important;
    border-color: var(--border) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
    border-radius: 10px !important;
}

/* Button override */
[data-testid="stButton"] button {
    background: linear-gradient(135deg, var(--accent), #8b85ff) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.7rem 2rem !important;
    cursor: pointer !important;
    letter-spacing: 0.02em !important;
    transition: opacity 0.2s !important;
}
[data-testid="stButton"] button:hover { opacity: 0.88 !important; }

/* Divider */
hr { border-color: var(--border) !important; margin: 2rem 0 !important; }

/* Expander */
[data-testid="stExpander"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}

/* Tab bar */
[data-baseweb="tab-list"] {
    background: var(--surface2) !important;
    border-radius: 10px !important;
    padding: 4px !important;
    gap: 4px !important;
    border: 1px solid var(--border) !important;
}
[data-baseweb="tab"] {
    border-radius: 8px !important;
    color: var(--muted) !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 500 !important;
}
[aria-selected="true"][data-baseweb="tab"] {
    background: var(--accent) !important;
    color: white !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }

/* Alerts */
[data-testid="stAlert"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
}

/* Input labels */
label, .stTextArea label, .stFileUploader label {
    color: var(--text) !important;
    font-weight: 500 !important;
    font-size: 0.9rem !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Import project modules ────────────────────────────────────────────────────
from resume_parser import extract_text_from_pdf, extract_text_from_txt, parse_resume_sections, extract_contact_info
from skill_extractor import load_skills_dataset, extract_skills, extract_skills_from_sections, group_by_category
from job_matcher import compute_skill_match, calculate_ats_score, generate_suggestions
from recommendation_engine import recommend_jobs, get_career_path

# ─── Load skills DB once ──────────────────────────────────────────────────────
@st.cache_resource
def get_skills_db():
    return load_skills_dataset()

skills_db = get_skills_db()

# ─── Hero Header ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-header">
    <div class="hero-badge">🔬 AI-Powered Resume Analysis</div>
    <h1 class="hero-title">SkillLens AI</h1>
    <p class="hero-subtitle">Upload your resume, paste a job description, and get an instant ATS score, skill gap analysis, and career recommendations.</p>
</div>
""", unsafe_allow_html=True)

# ─── Step Indicator ────────────────────────────────────────────────────────────
if 'analysis_done' not in st.session_state:
    st.session_state.analysis_done = False

step1_class = "active" if not st.session_state.analysis_done else "done"
step2_class = "active" if not st.session_state.analysis_done else "done"
step3_class = "active" if st.session_state.analysis_done else ""

st.markdown(f"""
<div class="step-row">
    <div class="step-item done"><div class="step-dot">✓</div>Upload Resume</div>
    <div class="step-divider"></div>
    <div class="step-item done"><div class="step-dot">✓</div>Job Description</div>
    <div class="step-divider"></div>
    <div class="step-item {'done' if st.session_state.analysis_done else 'active'}">
        <div class="step-dot">{'✓' if st.session_state.analysis_done else '3'}</div>
        Get Results
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Input Section ────────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown('<div class="card-title">📄 Upload Your Resume</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Supports PDF and TXT files",
        type=["pdf", "txt"],
        help="Upload your resume in PDF or plain text format"
    )

    # Demo resume option
    use_demo = st.checkbox("🎭 Use a demo resume instead", value=False)
    
    if use_demo:
        demo_resume = """John Doe
john.doe@email.com | linkedin.com/in/johndoe | github.com/johndoe

SUMMARY
Experienced Python developer with 3 years in machine learning and data analysis. 
Passionate about building AI solutions and working with large datasets.

SKILLS
Python, Machine Learning, Deep Learning, TensorFlow, Pandas, NumPy, 
Scikit-learn, Data Analysis, Data Visualization, Matplotlib, Seaborn, Git, Linux, SQL

EXPERIENCE
ML Engineer Intern — TechCorp (2022–2023)
- Developed machine learning models for customer churn prediction
- Improved model accuracy by 18% using feature engineering techniques
- Built data pipelines to process 1M+ records daily

Data Analyst — DataInsights (2021–2022)
- Analyzed sales trends using Python and SQL
- Created automated dashboards with Matplotlib and Seaborn

EDUCATION
B.Tech Computer Science — State University (2021)

PROJECTS
- Resume Classifier: NLP model to classify resumes using spaCy and Python
- Stock Price Predictor: LSTM model built with TensorFlow and Python
"""
        resume_text_preview = demo_resume
        st.success("✅ Demo resume loaded!")
    else:
        resume_text_preview = None

with col2:
    st.markdown('<div class="card-title">💼 Job Description</div>', unsafe_allow_html=True)
    
    use_demo_jd = st.checkbox("🎭 Use a demo job description", value=False)
    
    demo_jd = """Machine Learning Engineer

We are looking for a skilled Machine Learning Engineer to join our team.

Requirements:
- Strong proficiency in Python
- Experience with Machine Learning and Deep Learning
- Knowledge of TensorFlow or PyTorch
- Experience with Docker and containerization
- AWS or cloud platform experience
- SQL and database management
- MLOps and model deployment experience
- Kubernetes knowledge is a plus
- Strong problem-solving and communication skills
"""

    job_description = st.text_area(
        "Paste the job description here",
        value=demo_jd if use_demo_jd else "",
        height=280,
        placeholder="Paste the full job description here...",
        help="The more detailed the job description, the more accurate the analysis"
    )

# ─── Analyze Button ───────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
_, btn_col, _ = st.columns([2, 1, 2])
with btn_col:
    analyze_btn = st.button("🔬 Analyze Resume", use_container_width=True)

# ─── Analysis Logic ────────────────────────────────────────────────────────────
if analyze_btn:
    # Get resume text
    resume_text = ""
    
    if use_demo:
        resume_text = demo_resume
    elif uploaded_file is not None:
        if uploaded_file.type == "application/pdf":
            resume_text = extract_text_from_pdf(uploaded_file)
        else:
            resume_text = extract_text_from_txt(uploaded_file)
    
    if not resume_text.strip():
        st.error("⚠️ Please upload a resume or enable the demo resume.")
        st.stop()
    
    if not job_description.strip():
        st.error("⚠️ Please paste a job description or enable the demo job description.")
        st.stop()

    # ── Run Analysis ──────────────────────────────────────────────────────────
    with st.spinner("🔬 Analyzing your resume..."):
        time.sleep(0.5)  # Small delay for UX

        # Parse resume
        sections = parse_resume_sections(resume_text)
        contact_info = extract_contact_info(resume_text)

        # Extract skills
        resume_skill_result = extract_skills_from_sections(sections, skills_db)
        resume_skills = resume_skill_result['all_skills']

        # Extract job skills
        job_skills = extract_skills(job_description, skills_db)

        # Match skills
        match_result = compute_skill_match(resume_skills, job_skills)

        # ATS Score
        ats_result = calculate_ats_score(
            resume_text,
            job_description,
            match_result['match_percentage'],
            resume_skills,
            job_skills
        )

        # Suggestions
        suggestions = generate_suggestions(
            match_result['missing'],
            resume_text,
            ats_result
        )

        # Job Recommendations
        job_recommendations = recommend_jobs(resume_skills)

    st.session_state.analysis_done = True

    st.markdown("<hr>", unsafe_allow_html=True)

    # ─── Results Dashboard ────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center; margin-bottom:2rem;">
        <div class="hero-badge">✅ Analysis Complete</div>
        <h2 style="font-size:1.8rem; font-weight:700; margin:0.5rem 0; color:#e8e8f0;">Your Resume Report</h2>
    </div>
    """, unsafe_allow_html=True)

    # ── Top Stats Row ─────────────────────────────────────────────────────────
    score = ats_result['total_score']
    score_color = "#00d4aa" if score >= 70 else "#ffd166" if score >= 50 else "#ff6b6b"
    score_grade = "Excellent" if score >= 80 else "Good" if score >= 65 else "Fair" if score >= 50 else "Needs Work"

    s1, s2, s3, s4 = st.columns(4)
    with s1:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-value" style="color:{score_color};">{score}%</div>
            <div class="stat-label">ATS Score — {score_grade}</div>
        </div>""", unsafe_allow_html=True)
    with s2:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-value" style="color:#00d4aa;">{len(match_result['matched'])}</div>
            <div class="stat-label">Skills Matched</div>
        </div>""", unsafe_allow_html=True)
    with s3:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-value" style="color:#ff6b6b;">{len(match_result['missing'])}</div>
            <div class="stat-label">Skills Missing</div>
        </div>""", unsafe_allow_html=True)
    with s4:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-value" style="color:#6c63ff;">{len(resume_skills)}</div>
            <div class="stat-label">Total Skills Found</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Main Results Tabs ─────────────────────────────────────────────────────
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Score Breakdown", "🎯 Skill Analysis", "💡 Suggestions", "🚀 Job Matches"])

    # ── Tab 1: Score Breakdown ────────────────────────────────────────────────
    with tab1:
        bc1, bc2 = st.columns([1, 1], gap="large")
        
        with bc1:
            st.markdown('<div class="card-title">ATS Score Breakdown</div>', unsafe_allow_html=True)
            breakdown = ats_result['breakdown']
            colors = {
                'skill_match': '#6c63ff',
                'keyword_density': '#00d4aa',
                'section_completeness': '#ffd166',
                'experience_relevance': '#ff6b6b',
            }
            for key, info in breakdown.items():
                color = colors.get(key, '#6c63ff')
                pct = info['score']
                st.markdown(f"""
                <div class="progress-wrap">
                    <div class="progress-header">
                        <span>{info['label']}</span>
                        <span style="font-family:'DM Mono',monospace;color:{color};">{pct}%</span>
                    </div>
                    <div class="progress-bar-bg">
                        <div class="progress-bar-fill" style="width:{pct}%;background:{color};"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        with bc2:
            st.markdown('<div class="card-title">Score Interpretation</div>', unsafe_allow_html=True)
            thresholds = [
                ("🟢 80–100%", "Excellent match! Very likely to pass ATS."),
                ("🟡 65–79%", "Good match. Minor improvements needed."),
                ("🟠 50–64%", "Fair match. Tailor more to the job."),
                ("🔴 Below 50%", "Low match. Significant gaps exist."),
            ]
            for threshold, desc in thresholds:
                active = ""
                if score >= 80 and "80" in threshold:
                    active = "border-left: 3px solid #00d4aa;"
                elif 65 <= score < 80 and "65" in threshold:
                    active = "border-left: 3px solid #ffd166;"
                elif 50 <= score < 65 and "50" in threshold:
                    active = "border-left: 3px solid #ff9966;"
                elif score < 50 and "Below" in threshold:
                    active = "border-left: 3px solid #ff6b6b;"
                
                st.markdown(f"""
                <div class="suggestion-item" style="{active}">
                    <strong>{threshold}</strong><br>
                    <span style="color:var(--muted);font-size:0.85rem;">{desc}</span>
                </div>
                """, unsafe_allow_html=True)

    # ── Tab 2: Skill Analysis ─────────────────────────────────────────────────
    with tab2:
        sa1, sa2 = st.columns([1, 1], gap="large")

        with sa1:
            st.markdown('<div class="card-title">✅ Matched Skills</div>', unsafe_allow_html=True)
            if match_result['matched']:
                tags = " ".join([f'<span class="skill-tag skill-match">✓ {s["name"]}</span>' for s in match_result['matched']])
                st.markdown(tags, unsafe_allow_html=True)
            else:
                st.markdown('<p style="color:var(--muted);">No direct skill matches found.</p>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="card-title">❌ Missing Skills (from Job Description)</div>', unsafe_allow_html=True)
            if match_result['missing']:
                tags = " ".join([f'<span class="skill-tag skill-missing">✗ {s["name"]}</span>' for s in match_result['missing']])
                st.markdown(tags, unsafe_allow_html=True)
            else:
                st.markdown('<p style="color:var(--success);">✨ No critical skills missing!</p>', unsafe_allow_html=True)

        with sa2:
            st.markdown('<div class="card-title">💎 Your Additional Skills</div>', unsafe_allow_html=True)
            if match_result['extra_skills']:
                tags = " ".join([f'<span class="skill-tag skill-extra">{s["name"]}</span>' for s in match_result['extra_skills'][:20]])
                st.markdown(tags, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="card-title">📂 Skills by Category</div>', unsafe_allow_html=True)
            grouped = resume_skill_result.get('by_category', {})
            for category, skills_list in grouped.items():
                if skills_list:
                    with st.expander(f"{category} ({len(skills_list)})"):
                        tags = " ".join([f'<span class="skill-tag skill-extra">{s}</span>' for s in skills_list])
                        st.markdown(tags, unsafe_allow_html=True)

    # ── Tab 3: Suggestions ────────────────────────────────────────────────────
    with tab3:
        st.markdown('<div class="card-title">💡 Personalized Improvement Suggestions</div>', unsafe_allow_html=True)
        for suggestion in suggestions:
            st.markdown(f'<div class="suggestion-item">{suggestion}</div>', unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)

        # Contact info found
        if any(contact_info.values()):
            st.markdown('<div class="card-title">📬 Contact Info Detected</div>', unsafe_allow_html=True)
            ci_col1, ci_col2 = st.columns(2)
            with ci_col1:
                if contact_info['email']:
                    st.info(f"📧 **Email:** {contact_info['email']}")
                if contact_info['phone']:
                    st.info(f"📞 **Phone:** {contact_info['phone']}")
            with ci_col2:
                if contact_info['linkedin']:
                    st.info(f"💼 **LinkedIn:** {contact_info['linkedin']}")
                if contact_info['github']:
                    st.info(f"🐙 **GitHub:** {contact_info['github']}")

    # ── Tab 4: Job Recommendations ────────────────────────────────────────────
    with tab4:
        st.markdown('<div class="card-title">🚀 Recommended Job Roles for You</div>', unsafe_allow_html=True)

        if job_recommendations:
            for i, job in enumerate(job_recommendations):
                score_color = "#00d4aa" if job['match_score'] >= 60 else "#ffd166" if job['match_score'] >= 40 else "#ff6b6b"
                medal = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"][i] if i < 5 else ""
                
                st.markdown(f"""
                <div class="job-card">
                    <div>
                        <div class="job-role-name">{medal} {job['role']}</div>
                        <div class="job-role-desc">{job['description']}</div>
                        <div style="margin-top:0.5rem;">
                            {''.join([f'<span class="skill-tag skill-match" style="font-size:0.7rem;padding:0.15rem 0.6rem;">{s}</span>' for s in job['matched_skills'][:5]])}
                        </div>
                    </div>
                    <div class="job-score-badge" style="background:linear-gradient(135deg,{score_color}33,{score_color}22);color:{score_color};border:1px solid {score_color}55;">
                        {job['match_score']}%
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # Career Path for top role
            st.markdown("<br>", unsafe_allow_html=True)
            top_role = job_recommendations[0]['role']
            career_path = get_career_path(top_role)
            st.markdown(f'<div class="card-title">🗺️ Learning Path for {top_role}</div>', unsafe_allow_html=True)
            for i, step in enumerate(career_path, 1):
                st.markdown(f"""
                <div class="suggestion-item" style="border-left-color:var(--accent2);">
                    <span style="color:var(--accent2);font-weight:700;font-family:'DM Mono',monospace;">Step {i}.</span> {step}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:var(--muted);">No strong job matches found. Try adding more skills to your resume.</p>', unsafe_allow_html=True)

    # ── Raw Resume Text ────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("📄 View Extracted Resume Text"):
        st.text_area("", value=resume_text, height=200, disabled=True)

# ─── Empty State ──────────────────────────────────────────────────────────────
elif not st.session_state.analysis_done:
    st.markdown("""
    <div style="text-align:center;padding:3rem;color:var(--muted);">
        <div style="font-size:3rem;margin-bottom:1rem;">🔬</div>
        <p style="font-size:1rem;">Upload your resume and paste a job description above, then click <strong style="color:var(--accent);">Analyze Resume</strong> to get started.</p>
    </div>
    """, unsafe_allow_html=True)

# ─── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<hr>
<div style="text-align:center;color:var(--muted);font-size:0.78rem;padding:1rem 0;">
    SkillLens AI — Built with Python, Streamlit & NLP &nbsp;•&nbsp; 
    Analyzes skills, not just keywords &nbsp;•&nbsp; 
    <span style="color:var(--accent);">v1.0</span>
</div>
""", unsafe_allow_html=True)
