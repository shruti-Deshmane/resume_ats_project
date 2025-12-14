# utils/skill_extractor.py
def extract_skills(text, skill_list):
    """
    Extract skills from a given text using a predefined skill list.
    Returns a list of found skills.
   
    found_skills = []
    text_lower = text.lower()
    for skill in skill_list:
        if skill.lower() in text_lower:
            found_skills.append(skill)
    return found_skills """
def extract_skills(text, skill_list):
    text_lower = text.lower()
    return [skill for skill in skill_list if skill.lower() in text_lower]
