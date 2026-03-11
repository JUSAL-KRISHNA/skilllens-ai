# 🔬 SkillLens AI — Intelligent Resume Analyzer & Career Insight Platform

An NLP-powered resume analysis tool that compares your resume against a job description and provides:
- **ATS Score** with detailed breakdown
- **Skill gap analysis** (matched vs missing skills)
- **AI-powered improvement suggestions**
- **Job role recommendations** based on your skills
- **Career learning path** for your best-matching role

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the App
```bash
streamlit run app.py
```

Open your browser to `http://localhost:8501`

---

## 📁 Project Structure

```
SkillLens-AI/
├── app.py                    # Main Streamlit application
├── resume_parser.py          # PDF/TXT text extraction
├── skill_extractor.py        # NLP skill detection
├── job_matcher.py            # Skill matching & ATS scoring
├── recommendation_engine.py  # Job role recommendations
├── skills_dataset/
│   └── skills.csv            # Skill dictionary (90+ skills)
├── requirements.txt
└── README.md
```

---

## 🛠️ How It Works

1. **Upload Resume** → PDF or TXT file parsed and text extracted
2. **Paste Job Description** → Skills and keywords extracted
3. **Skill Matching** → Resume skills compared against JD skills with fuzzy/semantic matching
4. **ATS Score** → Weighted score across 4 dimensions:
   - Skill Match (40%)
   - Keyword Density (25%)
   - Resume Completeness (20%)
   - Content Relevance (15%)
5. **Suggestions** → Personalized, actionable improvements
6. **Job Recommendations** → Best-fit roles scored from 12+ job profiles

---

## 🧩 Technologies Used

| Component | Technology |
|---|---|
| Language | Python 3.8+ |
| Web Framework | Streamlit |
| PDF Parsing | PyPDF2 |
| Skill Matching | Dictionary + Regex + Fuzzy Matching |
| Data | Pandas |
| UI Styling | Custom CSS |

---

## ✨ Features

- ✅ Works with PDF and TXT resumes
- ✅ Demo mode (no file needed to try)
- ✅ 90+ skills across 8 categories in skills database
- ✅ Fuzzy/semantic skill matching (e.g., "Neural Networks" ≈ "Deep Learning")
- ✅ 12 job role profiles with match scoring
- ✅ Contact info extraction
- ✅ Skills grouped by category
- ✅ Career learning path for top matched role

---

## 📈 Extending the Project

- Add `sentence-transformers` for deeper semantic similarity
- Integrate with job boards (LinkedIn, Indeed APIs)
- Add spaCy NER for better entity extraction
- Train a custom skill classifier
- Add export to PDF report feature

---

## 🤝 Contributing

Pull requests welcome! Add more skills to `skills_dataset/skills.csv` or new job roles in `recommendation_engine.py`.
