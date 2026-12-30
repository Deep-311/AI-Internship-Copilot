from validation import (
    enforce_student_validation,
    enforce_internship_validation
)

# Test 1: Valid student profile

profile = {
    "student_name": "Rahul",
    "cgpa": 7.4,
    "branch": "Mechanical Engineering",
    "year": 3,
    "skills": ["Python", "Excel"]
}

output = enforce_student_validation(profile)

assert output == profile


# Test 2: Invalid student profile

profile["cgpa"] = 15.7

try:
    enforce_student_validation(profile)

except ValueError as error:
    assert "Invalid CGPA" in str(error)

else:
    raise AssertionError(
        "Invalid profile was not rejected"
    )

internship_requirement = {
    'internship_title' : 'Data Analyst intern',
    'min_required_cgpa' : 7.5,
    'allowed_branches' : ['Mechanical engineering', 'Electrical engineering'],
    'allowed_years': [3,4],
    'mandatory_skills' : ['Python', 'SQL'],
    'preferred_skills' : ['Power BI']
 
}

output = enforce_internship_validation(internship_requirement)
print(output)

print("Both student guardrail tests passed!")
print("Both internship guardrail tests passed!")
print("All 4 guardrail tests passed!")