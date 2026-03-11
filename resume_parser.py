"""
resume_parser.py
Handles PDF text extraction and basic resume parsing.
"""

import re
import io


def extract_text_from_pdf(pdf_file) -> str:
    """
    Extract raw text from a PDF file object.
    Works with both file paths and file-like objects (Streamlit uploads).
    """
    try:
        import PyPDF2
        text = ""
        if hasattr(pdf_file, 'read'):
            reader = PyPDF2.PdfReader(pdf_file)
        else:
            reader = PyPDF2.PdfReader(open(pdf_file, 'rb'))
        
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"


def extract_text_from_txt(txt_file) -> str:
    """Extract text from a .txt file."""
    try:
        if hasattr(txt_file, 'read'):
            content = txt_file.read()
            if isinstance(content, bytes):
                content = content.decode('utf-8', errors='ignore')
            return content.strip()
        else:
            with open(txt_file, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read().strip()
    except Exception as e:
        return f"Error reading file: {str(e)}"


def parse_resume_sections(text: str) -> dict:
    """
    Try to identify key resume sections like Skills, Experience, Education.
    Returns a dict of {section_name: section_text}.
    """
    sections = {
        'full_text': text,
        'skills': '',
        'experience': '',
        'education': '',
        'summary': '',
        'projects': '',
    }

    # Common section header patterns
    section_patterns = {
        'skills': r'(?i)(skills?|technical skills?|core competencies|technologies)',
        'experience': r'(?i)(experience|work experience|employment|work history|professional experience)',
        'education': r'(?i)(education|academic|qualifications|degrees?)',
        'summary': r'(?i)(summary|objective|profile|about me|overview)',
        'projects': r'(?i)(projects?|personal projects?|portfolio)',
    }

    lines = text.split('\n')
    current_section = 'full_text'

    for i, line in enumerate(lines):
        line_stripped = line.strip()
        if not line_stripped:
            continue

        # Check if this line is a section header
        matched = False
        for section, pattern in section_patterns.items():
            if re.match(pattern, line_stripped) and len(line_stripped) < 60:
                current_section = section
                matched = True
                break

        if not matched and current_section in sections:
            sections[current_section] += line + '\n'

    return sections


def extract_contact_info(text: str) -> dict:
    """Extract basic contact information from resume text."""
    contact = {
        'email': '',
        'phone': '',
        'linkedin': '',
        'github': '',
    }

    # Email
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(email_pattern, text)
    if emails:
        contact['email'] = emails[0]

    # Phone
    phone_pattern = r'(\+?\d[\d\s\-().]{7,}\d)'
    phones = re.findall(phone_pattern, text)
    if phones:
        contact['phone'] = phones[0].strip()

    # LinkedIn
    linkedin_pattern = r'linkedin\.com/in/[\w-]+'
    linkedin = re.findall(linkedin_pattern, text, re.IGNORECASE)
    if linkedin:
        contact['linkedin'] = linkedin[0]

    # GitHub
    github_pattern = r'github\.com/[\w-]+'
    github = re.findall(github_pattern, text, re.IGNORECASE)
    if github:
        contact['github'] = github[0]

    return contact
