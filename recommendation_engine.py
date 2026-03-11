"""
recommendation_engine.py
Recommends job roles based on detected resume skills.
"""

from typing import List, Dict, Set


# Job role definitions: role → required skills
JOB_ROLES = {
    "Machine Learning Engineer": {
        "core": ["Python", "Machine Learning", "TensorFlow", "PyTorch", "Scikit-learn"],
        "bonus": ["Docker", "AWS", "SQL", "Deep Learning", "MLOps"],
        "description": "Build and deploy ML models at scale."
    },
    "Data Scientist": {
        "core": ["Python", "Machine Learning", "Statistics", "Pandas", "NumPy"],
        "bonus": ["SQL", "Tableau", "Data Visualization", "Deep Learning", "R"],
        "description": "Extract insights from complex datasets."
    },
    "Data Analyst": {
        "core": ["SQL", "Excel", "Data Analysis", "Python"],
        "bonus": ["Power BI", "Tableau", "Statistical Analysis", "Pandas"],
        "description": "Analyze data and create business insights."
    },
    "AI Engineer": {
        "core": ["Python", "Deep Learning", "NLP", "Computer Vision"],
        "bonus": ["TensorFlow", "PyTorch", "Hugging Face", "BERT", "GPT"],
        "description": "Design and implement AI systems."
    },
    "NLP Engineer": {
        "core": ["Python", "Natural Language Processing", "BERT", "Transformers"],
        "bonus": ["Hugging Face", "GPT", "Deep Learning", "spaCy"],
        "description": "Build language understanding systems."
    },
    "Data Engineer": {
        "core": ["Python", "SQL", "Data Engineering", "Apache Spark"],
        "bonus": ["AWS", "Azure", "Docker", "Kafka", "Airflow"],
        "description": "Build data pipelines and infrastructure."
    },
    "DevOps Engineer": {
        "core": ["Docker", "Kubernetes", "CI/CD", "Linux", "AWS"],
        "bonus": ["Terraform", "Ansible", "Jenkins", "Azure", "GitHub Actions"],
        "description": "Manage infrastructure and deployment pipelines."
    },
    "Backend Developer": {
        "core": ["Python", "REST API", "SQL", "Git"],
        "bonus": ["Django", "Flask", "FastAPI", "Docker", "PostgreSQL"],
        "description": "Build server-side applications and APIs."
    },
    "Full Stack Developer": {
        "core": ["JavaScript", "React", "Node.js", "SQL"],
        "bonus": ["TypeScript", "Python", "Docker", "REST API", "MongoDB"],
        "description": "Build complete web applications."
    },
    "Cloud Architect": {
        "core": ["AWS", "Azure", "Google Cloud", "Docker", "Kubernetes"],
        "bonus": ["Terraform", "CI/CD", "Security", "Linux", "DevOps"],
        "description": "Design and manage cloud infrastructure."
    },
    "Computer Vision Engineer": {
        "core": ["Python", "Computer Vision", "OpenCV", "Deep Learning"],
        "bonus": ["PyTorch", "TensorFlow", "CUDA", "Image Processing"],
        "description": "Build systems that understand visual data."
    },
    "Research Scientist": {
        "core": ["Python", "Machine Learning", "Deep Learning", "Statistical Analysis"],
        "bonus": ["PyTorch", "TensorFlow", "R", "MATLAB", "Publishing Research"],
        "description": "Advance the state-of-the-art in AI/ML."
    },
}


def recommend_jobs(resume_skills: List[Dict], top_n: int = 5) -> List[Dict]:
    """
    Score each job role against detected resume skills and return top matches.
    """
    skill_names_lower = {s['name'].lower() for s in resume_skills}
    scored_roles = []

    for role, info in JOB_ROLES.items():
        core_skills = [s.lower() for s in info['core']]
        bonus_skills = [s.lower() for s in info['bonus']]

        core_matched = [s for s in core_skills if s in skill_names_lower]
        bonus_matched = [s for s in bonus_skills if s in skill_names_lower]

        core_score = (len(core_matched) / len(core_skills)) * 70 if core_skills else 0
        bonus_score = (len(bonus_matched) / len(bonus_skills)) * 30 if bonus_skills else 0
        total_score = core_score + bonus_score

        if total_score > 10:  # Only include if at least a small match
            scored_roles.append({
                'role': role,
                'match_score': round(total_score, 1),
                'description': info['description'],
                'matched_skills': [s.title() for s in core_matched + bonus_matched],
                'missing_core': [s.title() for s in core_skills if s not in skill_names_lower],
            })

    # Sort by score descending
    scored_roles.sort(key=lambda x: x['match_score'], reverse=True)
    return scored_roles[:top_n]


def get_career_path(top_role: str) -> List[str]:
    """Suggest a learning path for the top recommended role."""
    paths = {
        "Machine Learning Engineer": [
            "Master Python & NumPy/Pandas",
            "Learn ML fundamentals (Scikit-learn)",
            "Study Deep Learning (TensorFlow/PyTorch)",
            "Practice with Kaggle datasets",
            "Learn MLOps (Docker, CI/CD)",
            "Build end-to-end ML projects"
        ],
        "Data Scientist": [
            "Strengthen Python & SQL",
            "Learn statistics & probability",
            "Master EDA with Pandas & Matplotlib",
            "Study Machine Learning",
            "Learn Data Storytelling (Tableau/PowerBI)",
            "Build a portfolio with real datasets"
        ],
        "Data Engineer": [
            "Master SQL & Python",
            "Learn database design",
            "Study data pipeline tools (Airflow, Kafka)",
            "Learn cloud platforms (AWS/GCP)",
            "Master Docker & orchestration",
            "Build ETL pipeline projects"
        ],
        "DevOps Engineer": [
            "Learn Linux & Shell Scripting",
            "Master Docker & Kubernetes",
            "Study CI/CD (Jenkins, GitHub Actions)",
            "Learn cloud (AWS/Azure)",
            "Learn Infrastructure as Code (Terraform)",
            "Build automated deployment pipelines"
        ],
    }
    default_path = [
        "Strengthen your core programming skills",
        "Build projects showcasing your skills",
        "Contribute to open-source projects",
        "Get relevant certifications",
        "Network and apply for internships"
    ]
    return paths.get(top_role, default_path)
