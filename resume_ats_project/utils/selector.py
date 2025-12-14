# utils/selector.py
def select_resume(match_score, resume_skills, jd_skills, mandatory_skills):
    mandatory_count = sum(skill in resume_skills for skill in mandatory_skills)
    if mandatory_count / len(mandatory_skills) < 0.8:  # 80% mandatory skills present
        return "Rejected"
    if match_score >= 30:
        return "Selected"
    return "Rejected"
