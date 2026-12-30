from eligibility import check_cgpa, check_branch, check_year, assess_eligibility

allowed_branches = ['Electrical Engineering', 'Mechanical Engineering']

assert check_cgpa(8.2, 7.5) == "met"
assert check_cgpa(6.8, 7.5) == "not_met"
assert check_cgpa(7.5, 7.5) == "met"
assert check_cgpa(None, 7.5) == "unclear"
assert check_cgpa(7.5, None) == "not_specified"
assert check_cgpa(None, None) == "not_specified"
assert check_year(3, [3,4]) == "met"
assert check_year(2, [3,4]) == "not_met"
assert check_year(None, [3,4]) == "unclear"
assert check_branch('Electrical Engineering', allowed_branches) == "met"
assert check_branch('Civil Engineering', allowed_branches) == "not_met"
assert check_branch(None, allowed_branches) == "unclear"
assert check_branch('electrical engineering', allowed_branches) == "met"

internship_requirements = {
    "min_required_cgpa": 7.5,
    "allowed_branches": [
        "Electrical Engineering",
        "Mechanical Engineering"
    ],
    "allowed_years": [3, 4]
}

student_profile = {
    "student_name": "Amit",
    "cgpa": 8.2,
    "branch": "Electrical Engineering",
    "year": 3
}

output = assess_eligibility(
    student_profile,
    internship_requirements
)

assert output["status"] == "eligible"
assert output["requirements"]["cgpa"] == "met"
assert output["requirements"]["branch"] == "met"
assert output["requirements"]["year"] == "met"

print("Integration test 1 passed!")

print("All 11 CGPA tests passed!")

student_profile['cgpa'] = 6.8
output = assess_eligibility(
    student_profile,
    internship_requirements
)

assert output["status"] == "not_eligible"
print("Integration test 2 passed!")

student_profile["branch"] = 'Civil engineering'
student_profile["cgpa"] = 8.2
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "not_eligible"
print("Integration test 3 passed!")

student_profile["branch"] = 'Electrical Engineering'
student_profile["year"] =2
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "not_eligible"
print("Integration test 4 passed!")

student_profile["cgpa"] =None
student_profile["year"] = 3
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "unclear"
print("Integration test 5 passed!")

student_profile["cgpa"] = None
student_profile["year"] = 2
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "not_eligible"
print("Integration test 6 passed!")

internship_requirements['min_required_cgpa'] = None
internship_requirements["allowed_branches"] = None
internship_requirements["allowed_years"] = None
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "unclear"
print("Integration test 7 passed!")

internship_requirements["min_required_cgpa"] = 7.5
student_profile['cgpa'] = 8.2
internship_requirements["allowed_branches"] = None
internship_requirements["allowed_years"] = None
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "eligible"
print("Integration test 8 passed!")

student_profile['cgpa'] = 7.2
internship_requirements["allowed_branches"] = None
internship_requirements["allowed_years"] = None
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "not_eligible"
print("Integration test 9 passed!")

student_profile['cgpa'] = None
internship_requirements["allowed_branches"] = None
internship_requirements["allowed_years"] = None
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "unclear"
print("Integration test 10 passed!")

internship_requirements["allowed_branches"] = ["Electrical Engineering", "Mechanical Engineering"]
student_profile['cgpa'] = 8.2
student_profile["branch"] = None
internship_requirements["allowed_years"] = None
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "unclear"
print("Integration test 11 passed!")

student_profile['cgpa'] = 6.2
student_profile["branch"] = None
internship_requirements["allowed_years"] = None
output = assess_eligibility(
    student_profile,
    internship_requirements
)
assert output["status"] == "not_eligible"
print("Integration test 12 passed!")