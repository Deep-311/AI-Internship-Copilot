student_skills = {"python", "excel"}

confirmed_missing_skills = {"power bi"}

def check_skill(skill, student_skills, confirmed_missing_skills):

    if skill in student_skills:
        return "matched"

    elif skill in confirmed_missing_skills:
        return "confirmed_gap"

    else:
        return "unconfirmed"

print(check_skill("python", student_skills, confirmed_missing_skills))

print(check_skill("sql", student_skills, confirmed_missing_skills))

print(check_skill("power bi", student_skills, confirmed_missing_skills))

print(check_skill("excel", student_skills, confirmed_missing_skills))

print(check_skill("tableau", student_skills, confirmed_missing_skills))