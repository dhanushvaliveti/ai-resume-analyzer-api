from core.utils.skills import SKILLS


def extract_skills(text):
    categorized_skills = {}

    text = text.lower()

    for category, skills in SKILLS.items():
        found = []

        for skill in skills.keys():
            if skill in text:
                found.append(skill)

        if found:
            categorized_skills[category] = found

    return categorized_skills


def calculate_score(categorized_skills):
    score = 0

    for category, skills in categorized_skills.items():
        for skill in skills:
            score += SKILLS[category][skill]

    return score


def generate_summary(score):
    if score >= 70:
        return "Strong profile"
    elif score >= 40:
        return "Moderate profile"
    else:
        return "Needs improvement"