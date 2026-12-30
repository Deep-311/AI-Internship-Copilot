def normalize_skills(skills):
    normalized_skills = set()

    for skill in skills:
        normalized_skills.add(skill.strip().lower())

    return normalized_skills


def check_skill(skill, student_skills, confirmed_missing_skills):

    if skill in student_skills:
        return "matched"
    elif skill in confirmed_missing_skills:
        return "confirmed_gap"
    else:
        return "unconfirmed"


def assess_skills(
    student_skills, mandatory_skills, preferred_skills, confirmed_missing_skills
):

    student_skills = normalize_skills(student_skills)
    mandatory_skills = normalize_skills(mandatory_skills)
    preferred_skills = normalize_skills(preferred_skills)
    confirmed_missing_skills = normalize_skills(confirmed_missing_skills)
    preferred_skills = preferred_skills - mandatory_skills
    mandatory_weight = 2
    preferred_weight = 1
    matched_points = 0
    skill_assessment = []
    for skill in mandatory_skills:
        status = check_skill(skill, student_skills, confirmed_missing_skills)
        if status == "matched":
            matched_points += mandatory_weight

        skill_assessment.append(
            {"skill": skill, "category": "mandatory", "status": status}
        )

    for skill in preferred_skills:
        status = check_skill(skill, student_skills, confirmed_missing_skills)
        if status == "matched":
            matched_points += preferred_weight

        skill_assessment.append(
            {"skill": skill, "category": "preferred", "status": status}
        )

    total_points = (
        len(mandatory_skills) * mandatory_weight
        + len(preferred_skills) * preferred_weight
    )

    if total_points == 0:
        skill_coverage = None
    else:
        skill_coverage = round(matched_points / total_points * 100, 2)

    return {
        "skill_coverage": skill_coverage,
        "matched_points": matched_points,
        "total_points": total_points,
        "skill_assessment": skill_assessment,
        "clarification_required": any(
            item["status"] == "unconfirmed" for item in skill_assessment
        ),
    }



