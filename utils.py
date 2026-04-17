import PyPDF2
import re
from collections import Counter

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9 ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

def get_matched_and_missing_keywords(resume, job_desc):
    resume_words = resume.split()
    jd_words = job_desc.split()

    resume_set = set(resume_words)
    jd_set = set(jd_words)

    matched = resume_set.intersection(jd_set)
    missing = jd_set - resume_set

    return matched, missing

def get_skill_gap_analysis(resume, job_desc):
    resume_words = resume.split()
    jd_words = job_desc.split()

    missing = [word for word in jd_words if word not in resume_words]

    return Counter(missing).most_common(10)