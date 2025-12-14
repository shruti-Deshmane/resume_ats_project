# utils/matcher.py

def calculate_match(resume_skills, job_skills):
    """
    Calculate match percentage between resume_skills and job_skills
    """
    if not resume_skills or not job_skills:
        return 0
    matched = set(resume_skills).intersection(set(job_skills))
    match_percent = (len(matched) / len(job_skills)) * 100
    return match_percent
