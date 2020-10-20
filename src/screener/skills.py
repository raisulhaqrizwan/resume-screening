"""Simple skill lexicon matching."""
SKILLS = {
    "python", "java", "javascript", "typescript", "react", "fastapi", "django",
    "aws", "gcp", "docker", "kubernetes", "sql", "postgresql", "mongodb",
    "machine learning", "nlp", "pytorch", "tensorflow",
}

def extract_skills(text: str):
    t = text.lower()
    return sorted({s for s in SKILLS if s in t})

def skill_overlap(job_skills, resume_skills) -> float:
    if not job_skills:
        return 0.0
    return len(set(job_skills) & set(resume_skills)) / len(set(job_skills))
