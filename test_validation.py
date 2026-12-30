from validation import (
    validate_cgpa,
    validate_year,
    validate_optional_string,
    validate_skill_list,
    validate_student_profile,
    validate_allowed_years,
    validate_allowed_branches,
    validate_internship_requirements
)

assert validate_cgpa(7.4) == True
assert validate_cgpa(10) == True
assert validate_cgpa(0) == True
assert validate_cgpa(None) == True
assert validate_cgpa(15.7) == False
assert validate_cgpa(-2) == False
assert validate_cgpa('7.4') == False
assert validate_cgpa(True) == False
assert validate_cgpa(False) == False
assert validate_cgpa([]) == False
print("All 10 CGPA validation tests passed!")

assert validate_year(3) == True
assert validate_year(1) == True
assert validate_year(5) == True
assert validate_year(None) == True
assert validate_year(0) == False
assert validate_year(6) == False
assert validate_year(-1) == False
assert validate_year(3.0) == False
assert validate_year('3') == False
assert validate_year(True) == False
assert validate_year(False) == False
print("All 11 academic year validation tests passed!")

assert validate_optional_string("Rahul") == True
assert validate_optional_string("Mechanical Engineering") == True
assert validate_optional_string(None) == True
assert validate_optional_string("") == False
assert validate_optional_string("  ") == False
assert validate_optional_string(123) == False
assert validate_optional_string([]) == False
print("All 7 optional string validation tests passed!")

assert validate_skill_list(["Python", "SQL"]) == True
assert validate_skill_list([]) == True
assert validate_skill_list(["Power BI"]) == True
assert validate_skill_list(["Python", 123]) == False
assert validate_skill_list(["Python", ""]) == False
assert validate_skill_list(["  "]) == False
assert validate_skill_list(["Python"]) == True
assert validate_skill_list(None) == False
assert validate_skill_list(["Python", None]) == False
assert validate_skill_list(["Python", ["SQL"]]) == False
print("All 10 skill list validation tests passed!")

profile = {
    "student_name": "Rahul",
    "cgpa": 7.4,
    "branch": "Mechanical Engineering",
    "year": 3,
    "skills": ["Python", "Excel"]
}

output = validate_student_profile(profile)

assert output["valid"] == True
assert output["errors"] == []

# SPV-002: Missing information

profile = {
    "student_name": "Priya",
    "cgpa": None,
    "branch": None,
    "year": None,
    "skills": []
}

output = validate_student_profile(profile)

assert output["valid"] == True
assert output["errors"] == []

profile = {
    "student_name": "Rahul",
    "cgpa": 15.7,
    "branch": "Mechanical Engineering",
    "year": 3,
    "skills": ["Python", "Excel"]
}
output = validate_student_profile(profile)

assert output["valid"] == False
assert output["errors"] == ["Invalid CGPA"]

profile = {
    "student_name": "",
    "cgpa": 15.7,
    "branch": "   ",
    "year": 6,
    "skills": ["Python", 123]
}

output = validate_student_profile(profile)

assert output["valid"] == False

assert set(output["errors"]) == {
    "Invalid CGPA",
    "Invalid skill list",
    "Invalid academic year",
    "Invalid branch",
    "Invalid student name"
}

profile = {
    "student_name": "Amit",
    "cgpa": 8.2
}
output = validate_student_profile(profile)
assert output["valid"] == False
assert set(output["errors"]) == {
    "Missing field: year",
    "Missing field: branch",
    "Missing field: skills"
}
profile = ["Rahul", 7.4, "Python"]
output = validate_student_profile(profile)
assert output["valid"] == False
assert output["errors"] == ["Profile must be a dictionary"]

print("All 6 student profile integration tests passed!")

assert validate_allowed_branches(["Mechanical Engineering"]) == True
assert validate_allowed_branches(["Mechanical", "Electrical"]) == True
assert validate_allowed_branches(None) == True
assert validate_allowed_branches([]) == False
assert validate_allowed_branches([""]) == False
assert validate_allowed_branches([123]) == False
assert validate_allowed_branches("Mechanical Engineering") == False
assert validate_allowed_branches([None]) == False
print("All 8 allowed branches validation tests passed!")

assert validate_allowed_years([3,4]) == True
assert validate_allowed_years([1,5]) == True
assert validate_allowed_years(None) == True
assert validate_allowed_years([]) == False
assert validate_allowed_years([3,6]) == False
assert validate_allowed_years([3,None]) == False
assert validate_allowed_years([3,True]) == False
assert validate_allowed_years([3.0,4]) == False
assert validate_allowed_years("3,4") == False   
assert validate_allowed_years(['3','4']) == False
print("All 10 allowed years validation tests passed!")

requirements = {
    "internship_title": "Data Analyst Intern",
    "min_required_cgpa": 7.5,
    "allowed_branches": [
        "Mechanical Engineering",
        "Electrical Engineering"
    ],
    "allowed_years": [3, 4],
    "mandatory_skills": ["Python", "SQL"],
    "preferred_skills": ["Power BI"]
}

output = validate_internship_requirements(requirements)

assert output["valid"] == True
assert output["errors"] == []

requirements = {
    "internship_title": "Business Analyst Intern",
    "min_required_cgpa": None,
    "allowed_branches": None,
    "allowed_years": None,
    "mandatory_skills": ["Excel", "SQL"],
    "preferred_skills": ["Tableau"]
}
output = validate_internship_requirements(requirements)

assert output["valid"] == True
assert output["errors"] == []

requirements = {
    "internship_title": "Data Analyst Intern",
    "min_required_cgpa": 12.5,
    "allowed_branches": ["Mechanical Engineering"],
    "allowed_years": [3, 4],
    "mandatory_skills": ["Python"],
    "preferred_skills": []
}
output = validate_internship_requirements(requirements)

assert output["valid"] == False
assert output["errors"] == ["Invalid minimum CGPA"]

requirements = {
    "internship_title": "",
    "min_required_cgpa": 15,
    "allowed_branches": [],
    "allowed_years": [3, 6],
    "mandatory_skills": ["Python", 123],
    "preferred_skills": None
}
output = validate_internship_requirements(requirements)

assert output["valid"] == False
assert set(output["errors"]) == {
    "Invalid minimum CGPA",
    "Invalid allowed years",
    "Invalid mandatory skills",
    "Invalid internship title",
    "Invalid preferred skills",
    "Invalid allowed branches"
}

requirements = {
    "internship_title": "Data Analyst Intern",
    "min_required_cgpa": 7.5
}
output = validate_internship_requirements(requirements)

assert output["valid"] == False
assert set(output["errors"]) == {
   "Missing field: allowed_branches",
   "Missing field: allowed_years",
   "Missing field: mandatory_skills",
   "Missing field: preferred_skills"
}
requirements = ["Python", "SQL"]
output = validate_internship_requirements(requirements)

assert output["valid"] == False
assert output["errors"] == ["Requirements must be a dictionary"]

requirements = {
    "internship_title": "Research Intern",
    "min_required_cgpa": None,
    "allowed_branches": None,
    "allowed_years": None,
    "mandatory_skills": [],
    "preferred_skills": []
}
output = validate_internship_requirements(requirements)

assert output["valid"] == True
assert output["errors"] == []

print("All 7 internship requirements integration tests passed!")