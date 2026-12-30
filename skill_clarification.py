from scoring import assess_skills
from recommendation import generate_recommendation
from copy import deepcopy


def apply_skill_clarification(assessment_result, answers):

    updated_result = deepcopy(assessment_result)

    student_profile = updated_result["student_profile"]
    requirements = updated_result["internship_requirements"]

    student_skills = student_profile["skills"].copy()
    confirmed_missing_skills = updated_result.get(
        "confirmed_missing_skills", []
    ).copy()

    unconfirmed_skills = {
        item["skill"]
        for item in updated_result["skill_result"]["skill_assessment"]
        if item["status"] == "unconfirmed"
    }

    for skill, answer in answers.items():

        skill = skill.strip().lower()

        if skill not in unconfirmed_skills:
            raise ValueError(f"Invalid clarification skill: {skill}")

        if answer == "yes":
            student_skills.append(skill)

        elif answer == "no":
            confirmed_missing_skills.append(skill)

        elif answer == "skip":
            continue

        else:
            raise ValueError(f"Invalid answer: {answer}")

    student_profile["skills"] = student_skills

    updated_result["confirmed_missing_skills"] = (
        confirmed_missing_skills
    )

    updated_result["skill_result"] = assess_skills(
        student_skills,
        requirements["mandatory_skills"],
        requirements["preferred_skills"],
        confirmed_missing_skills
    )

    updated_result["recommendation_result"] = (
        generate_recommendation(
            updated_result["academic_eligibility"],
            updated_result["skill_result"]
        )
    )

    return updated_result