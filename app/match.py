MY_SKILLS = ["Python", "Java", "Flask", "SQLAlchemy", "pytest", "JavaFX",
             "SQLite", "Git", "GitHub", "Jira", "VS Code", "IntelliJ IDEA", "Claude"]

def match_score(technologies):
    if not technologies:
        return None,[]

    lowercase_skills =  [item.lower() for item in MY_SKILLS]

    matched = 0
    missing =[]

    for tech in technologies:
        if tech.lower() in lowercase_skills:
            matched += 1
        else:
            missing.append(tech)
    score = round(matched / len(technologies) * 100)
    return score, missing

