"""
skill_extractor.py
Extracts skills from text using a skills dictionary and NLP techniques.
"""

import re
import csv
import os
from typing import List, Dict, Set


def load_skills_dataset(csv_path: str = None) -> Dict[str, str]:
    """
    Load the skills CSV and return a dict of {skill_lower: category}.
    """
    if csv_path is None:
        # Default path relative to this file
        base = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base, 'skills_dataset', 'skills.csv')

    skills = {}
    try:
        with open(csv_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                skill = row['skill'].strip()
                category = row['category'].strip()
                skills[skill.lower()] = {'name': skill, 'category': category}
    except Exception as e:
        print(f"Warning: Could not load skills dataset: {e}")

    return skills


def extract_skills(text: str, skills_db: Dict = None) -> List[Dict]:
    """
    Extract skills from text by matching against the skills database.
    Returns list of {name, category} dicts.
    """
    if skills_db is None:
        skills_db = load_skills_dataset()

    if not text:
        return []

    text_lower = text.lower()
    found_skills = []
    found_names = set()

    # Sort by length descending so longer phrases match first
    sorted_skills = sorted(skills_db.items(), key=lambda x: len(x[0]), reverse=True)

    for skill_lower, skill_info in sorted_skills:
        # Word-boundary match (avoid partial matches like "R" in "React")
        if len(skill_lower) <= 2:
            pattern = r'\b' + re.escape(skill_lower) + r'\b'
        else:
            pattern = r'(?<![a-zA-Z])' + re.escape(skill_lower) + r'(?![a-zA-Z])'

        if re.search(pattern, text_lower):
            canonical = skill_info['name']
            if canonical not in found_names:
                found_names.add(canonical)
                found_skills.append({
                    'name': canonical,
                    'category': skill_info['category']
                })

    return found_skills


def extract_skills_from_sections(sections: Dict, skills_db: Dict = None) -> Dict:
    """
    Extract skills weighted by section importance.
    Skills section > full text.
    """
    if skills_db is None:
        skills_db = load_skills_dataset()

    # Prioritize: skills section, then projects, then experience, then full text
    priority_order = ['skills', 'projects', 'experience', 'full_text']
    
    all_text = ' '.join([sections.get(s, '') for s in priority_order])
    skills = extract_skills(all_text, skills_db)

    return {
        'all_skills': skills,
        'by_category': group_by_category(skills)
    }


def group_by_category(skills: List[Dict]) -> Dict[str, List[str]]:
    """Group skills by their category."""
    grouped = {}
    for skill in skills:
        cat = skill['category']
        if cat not in grouped:
            grouped[cat] = []
        grouped[cat].append(skill['name'])
    return grouped


def get_skill_names(skills: List[Dict]) -> Set[str]:
    """Return a set of skill names (lowercase) for easy comparison."""
    return {s['name'].lower() for s in skills}
