from ai_engine import (
    extract_student_profile,
    extract_internship_requirements
)
from eligibility import assess_eligibility
from scoring import assess_skills
from recommendation import generate_recommendation
import json


def assess_internship(student_text, jd_text):

    student_profile = extract_student_profile(student_text)

    internship_requirements = extract_internship_requirements(jd_text)

    eligibility_result = assess_eligibility(
        student_profile,
        internship_requirements
    )

    skill_result = assess_skills(
        student_profile["skills"],
        internship_requirements["mandatory_skills"],
        internship_requirements["preferred_skills"],
        []
    )

    recommendation_result = generate_recommendation(
        eligibility_result,
        skill_result
    )

    return {
        "student_profile": student_profile,
        "internship_requirements": internship_requirements,
        "academic_eligibility": eligibility_result,
        "skill_result": skill_result,
        "recommendation_result": recommendation_result
    }


if __name__ == "__main__":

    student_text = """
    Rahul is a third-year Mechanical Engineering student.
    His CGPA is 7.4.
    His skills include Python and Excel.
    """

    jd_text = """
    Data Analyst Intern

    Minimum CGPA: 7.0

    Eligible branches:
    Mechanical Engineering and Electrical Engineering.

    Eligible academic years: 3 and 4.

    Mandatory skills: Python and SQL.

    Preferred skills: Power BI.
    """

    output = assess_internship(student_text, jd_text)

    print(json.dumps(output, indent=4))