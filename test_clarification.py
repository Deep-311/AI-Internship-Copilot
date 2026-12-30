from skill_clarification import apply_skill_clarification
from scoring import assess_skills
from recommendation import generate_recommendation


assessment_result = {
    "student_profile": {
        "student_name": "Rahul",
        "cgpa": 7.4,
        "branch": "Mechanical Engineering",
        "year": 3,
        "skills": ["Python", "Excel"]
    },

    "internship_requirements": {
        "internship_title": "Data Analyst Intern",
        "min_required_cgpa": 7.0,
        "allowed_branches": [
            "Mechanical Engineering",
            "Electrical Engineering"
        ],
        "allowed_years": [3, 4],
        "mandatory_skills": ["Python", "SQL"],
        "preferred_skills": ["Power BI"]
    },

    "academic_eligibility": {
        "status": "eligible",
        "requirements": {
            "cgpa": "met",
            "branch": "met",
            "year": "met"
        }
    }
}


assessment_result["skill_result"] = assess_skills(
    ["Python", "Excel"],
    ["Python", "SQL"],
    ["Power BI"],
    []
)

assessment_result["recommendation_result"] = (
    generate_recommendation(
        assessment_result["academic_eligibility"],
        assessment_result["skill_result"]
    )
)


# Test 1: Student knows SQL

output = apply_skill_clarification(
    assessment_result,
    {"sql": "yes"}
)

assert output["skill_result"]["skill_coverage"] == 80.0
assert output["recommendation_result"]["unconfirmed_mandatory"] == []

print("Clarification test 1 passed!")


# Test 2: Student does not know SQL

output = apply_skill_clarification(
    assessment_result,
    {"sql": "no"}
)

assert output["skill_result"]["skill_coverage"] == 40.0
assert output["recommendation_result"]["mandatory_gaps"] == ["sql"]

print("Clarification test 2 passed!")


# Test 3: Student skips clarification

output = apply_skill_clarification(
    assessment_result,
    {"sql": "skip"}
)

assert output["skill_result"]["skill_coverage"] == 40.0
assert output["recommendation_result"]["unconfirmed_mandatory"] == ["sql"]

print("Clarification test 3 passed!")


# Test 4: Student knows SQL and Power BI

output = apply_skill_clarification(
    assessment_result,
    {"sql": "yes", "power bi": "yes"}
)

assert output["skill_result"]["skill_coverage"] == 100.0
assert output["skill_result"]["clarification_required"] is False

print("Clarification test 4 passed!")


# Test 5: Student knows neither skill

output = apply_skill_clarification(
    assessment_result,
    {"sql": "no", "power bi": "no"}
)

assert output["skill_result"]["skill_coverage"] == 40.0
assert output["skill_result"]["clarification_required"] is False

print("Clarification test 5 passed!")


# Test 6: Original assessment remains unchanged

assert assessment_result["skill_result"]["skill_coverage"] == 40.0
assert assessment_result["student_profile"]["skills"] == ["Python", "Excel"]

print("Clarification test 6 passed!")


# Test 7: Multiple rounds of clarification

output = apply_skill_clarification(
    assessment_result,
    {"sql": "no"}
)

output = apply_skill_clarification(
    output,
    {"power bi": "yes"}
)

assert output["skill_result"]["skill_coverage"] == 60.0
assert output["recommendation_result"]["mandatory_gaps"] == ["sql"]
assert output["skill_result"]["clarification_required"] is False

print("Clarification test 7 passed!")


# Test 8: Invalid skill

try:
    apply_skill_clarification(
        assessment_result,
        {"java": "yes"}
    )
except ValueError:
    pass
else:
    raise AssertionError("Invalid skill was accepted")

print("Clarification test 8 passed!")


# Test 9: Invalid answer

try:
    apply_skill_clarification(
        assessment_result,
        {"sql": "maybe"}
    )
except ValueError:
    pass
else:
    raise AssertionError("Invalid answer was accepted")

print("Clarification test 9 passed!")


print("\nAll 9 clarification tests passed!")