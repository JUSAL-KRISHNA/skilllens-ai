"""
job_matcher.py
Compares resume skills against job description skills.
Computes ATS score and skill gap analysis.
"""

from typing import List, Dict, Set, Tuple
import re


def compute_skill_match(resume_skills: List[Dict], job_skills: List[Dict]) -> Dict:
    """
    Compare resume skills vs job skills.
    Returns matched, missing, and extra skills with match score.
    """
    resume_names = {s['name'].lower(): s for s in resume_skills}
    job_names = {s['name'].lower(): s for s in job_skills}

    matched = []
    missing = []
    extra = []

    for skill_lower, skill_info in job_names.items():
        if skill_lower in resume_names:
            matched.append(skill_info)
        else:
            # Check for semantic similarity using keyword overlap
            if _fuzzy_match(skill_lower, resume_names):
                matched.append(skill_info)
            else:
                missing.append(skill_info)

    for skill_lower, skill_info in resume_names.items():
        if skill_lower not in job_names:
            extra.append(skill_info)

    match_pct = (len(matched) / len(job_names) * 100) if job_names else 0

    return {
        'matched': matched,
        'missing': missing,
        'extra_skills': extra,
        'match_percentage': round(match_pct, 1)
    }


def _fuzzy_match(target: str, skill_dict: dict) -> bool:
    """
    Simple semantic matching: check if target word appears in any resume skill
    or vice versa (handles synonyms like 'neural networks' ≈ 'deep learning').
    """
    synonyms = {
        'neural networks': ['deep learning', 'tensorflow', 'pytorch', 'keras'],
        'deep learning': ['neural networks', 'tensorflow', 'pytorch'],
        'nlp': ['natural language processing', 'bert', 'gpt', 'transformers'],
        'natural language processing': ['nlp', 'bert', 'gpt', 'transformers', 'hugging face'],
        'ml': ['machine learning', 'scikit-learn', 'xgboost'],
        'machine learning': ['ml', 'deep learning', 'scikit-learn'],
        'ai': ['machine learning', 'deep learning', 'artificial intelligence'],
        'cloud': ['aws', 'azure', 'gcp', 'google cloud'],
        'aws': ['cloud', 'amazon web services'],
        'gcp': ['google cloud', 'cloud'],
        'js': ['javascript'],
        'javascript': ['js', 'node.js', 'react', 'vue.js', 'angular'],
        'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'nosql'],
        'sql': ['mysql', 'postgresql', 'database'],
        'version control': ['git', 'github'],
        'git': ['version control', 'github'],
    }

    related = synonyms.get(target, [])
    for r in related:
        if r in skill_dict:
            return True

    # Word overlap check
    target_words = set(target.split())
    for resume_skill in skill_dict.keys():
        resume_words = set(resume_skill.split())
        if target_words & resume_words:
            return True

    return False


def calculate_ats_score(
    resume_text: str,
    job_description: str,
    skill_match_pct: float,
    resume_skills: List[Dict],
    job_skills: List[Dict]
) -> Dict:
    """
    Calculate a comprehensive ATS score with breakdown.
    Components:
    - Skill Match: 40%
    - Keyword Density: 25%
    - Section Completeness: 20%
    - Experience Relevance: 15%
    """
    scores = {}

    # 1. Skill Match Score (40%)
    scores['skill_match'] = {
        'score': skill_match_pct,
        'weight': 0.40,
        'label': 'Skill Match'
    }

    # 2. Keyword Density Score (25%)
    jd_keywords = extract_keywords(job_description)
    resume_lower = resume_text.lower()
    matched_kw = sum(1 for kw in jd_keywords if kw in resume_lower)
    kw_score = (matched_kw / len(jd_keywords) * 100) if jd_keywords else 0
    scores['keyword_density'] = {
        'score': round(kw_score, 1),
        'weight': 0.25,
        'label': 'Keyword Match'
    }

    # 3. Section Completeness Score (20%)
    section_keywords = {
        'experience': ['experience', 'worked', 'developed', 'managed', 'led', 'built'],
        'education': ['degree', 'bachelor', 'master', 'university', 'college', 'b.tech', 'b.sc', 'm.sc'],
        'skills': ['skills', 'technologies', 'proficient', 'expertise'],
        'projects': ['project', 'built', 'developed', 'implemented', 'created'],
        'achievements': ['achieved', 'improved', 'increased', '%', 'reduced', 'award'],
    }
    found_sections = sum(
        1 for kws in section_keywords.values()
        if any(kw in resume_lower for kw in kws)
    )
    section_score = (found_sections / len(section_keywords)) * 100
    scores['section_completeness'] = {
        'score': round(section_score, 1),
        'weight': 0.20,
        'label': 'Resume Completeness'
    }

    # 4. Experience Relevance (15%) — check if job title words appear in resume
    jd_words = set(job_description.lower().split())
    common_words = {'and', 'or', 'the', 'a', 'an', 'in', 'with', 'for', 'of', 'to', 'is', 'are'}
    jd_words -= common_words
    jd_words = {w for w in jd_words if len(w) > 3}
    resume_words = set(resume_lower.split())
    overlap = jd_words & resume_words
    exp_score = min((len(overlap) / max(len(jd_words), 1)) * 200, 100)  # cap at 100
    scores['experience_relevance'] = {
        'score': round(exp_score, 1),
        'weight': 0.15,
        'label': 'Content Relevance'
    }

    # Weighted total
    total = sum(v['score'] * v['weight'] for v in scores.values())

    return {
        'total_score': round(total, 1),
        'breakdown': scores
    }


def extract_keywords(text: str) -> List[str]:
    """Extract meaningful keywords from text (removes stop words)."""
    stop_words = {
        'and', 'or', 'the', 'a', 'an', 'in', 'with', 'for', 'of', 'to',
        'is', 'are', 'will', 'we', 'you', 'our', 'your', 'have', 'has',
        'be', 'as', 'at', 'on', 'by', 'from', 'that', 'this', 'they',
        'their', 'it', 'its', 'not', 'but', 'if', 'can', 'would', 'should',
        'must', 'may', 'also', 'well', 'good', 'strong', 'excellent', 'able'
    }
    words = re.findall(r'\b[a-zA-Z][a-zA-Z0-9+#.-]{2,}\b', text.lower())
    return [w for w in words if w not in stop_words]


def generate_suggestions(
    missing_skills: List[Dict],
    resume_text: str,
    ats_breakdown: Dict
) -> List[str]:
    """Generate actionable improvement suggestions."""
    suggestions = []

    # Missing skills suggestions
    if missing_skills:
        top_missing = [s['name'] for s in missing_skills[:5]]
        suggestions.append(f"📚 Add these missing skills to your resume: **{', '.join(top_missing)}**")

    # Check for quantified achievements
    if not re.search(r'\d+%|\d+ (years?|months?|projects?|teams?|million|thousand)', resume_text, re.IGNORECASE):
        suggestions.append("📊 Add **quantified achievements** (e.g., 'Improved performance by 30%', 'Led a team of 5')")

    # Section completeness
    breakdown = ats_breakdown.get('breakdown', {})
    if breakdown.get('section_completeness', {}).get('score', 100) < 80:
        suggestions.append("📋 Ensure your resume has clear sections: **Skills, Experience, Education, Projects**")

    # Keyword density
    if breakdown.get('keyword_density', {}).get('score', 100) < 60:
        suggestions.append("🔑 Use more **keywords from the job description** naturally throughout your resume")

    # General improvements
    suggestions.append("🎯 Tailor your **professional summary** to match the job title and key requirements")
    suggestions.append("🔗 Add links to your **GitHub, LinkedIn, or portfolio** to increase credibility")

    if not re.search(r'project', resume_text, re.IGNORECASE):
        suggestions.append("💡 Include a **Projects section** with relevant personal or academic projects")

    return suggestions
