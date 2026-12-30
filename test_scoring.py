from scoring import normalize_skills, check_skill, assess_skills

assert normalize_skills(["Python", "SQL"]) == {
    "python", "sql"
}

assert normalize_skills([" Python ", "SQL "]) == {
    "python", "sql"
}

assert normalize_skills(["Python", "PYTHON", "python"]) == {
    "python"
}

assert normalize_skills([]) == set()

assert normalize_skills(["EXCEL", "excel", "SQL"]) == {
    "excel", "sql"
}

assert normalize_skills([" Power BI "]) == {
   "power bi"
}
print("All 6 normalization tests passed!")

student_skills = {"python", "excel"}
confirmed_missing_skills = {"power bi"}

assert check_skill(
    "python",
    student_skills,
    confirmed_missing_skills
) == "matched"

assert check_skill(
    "excel",
    student_skills,
    confirmed_missing_skills
) == "matched"

assert check_skill(
    "sql",
    student_skills,
    confirmed_missing_skills
) == "unconfirmed"

assert check_skill(
    "power bi",
    student_skills,
    confirmed_missing_skills
) == "confirmed_gap"

assert check_skill(
    "tableau",
    student_skills,
    confirmed_missing_skills
) =="unconfirmed"

assert check_skill(
    "python",
    set(),
    set()
) == "unconfirmed"

assert check_skill(
    "python",
    set(),
    {"python"}
) == "confirmed_gap"

print("All 7 skill classification tests passed!")

output = assess_skills(
    student_skills=["Python", "Excel"],
    mandatory_skills=["Python", "SQL"],
    preferred_skills=["Power BI"],
    confirmed_missing_skills=["Power BI"]
)

assert output["skill_coverage"] == 40.0
assert output["matched_points"] == 2
assert output["total_points"] == 5
assert output["clarification_required"] == True
assert len(output["skill_assessment"]) == 3

# IT-002: 

output = assess_skills(
    student_skills=['Python', 'SQL', 'Power BI'],
    mandatory_skills=["Python", "SQL"],
    preferred_skills=["Power BI"],
    confirmed_missing_skills=[]
)

assert output["skill_coverage"] == 100.0
assert output["matched_points"] == 5
assert output["total_points"] == 5
assert output["clarification_required"] == False
assert len(output["skill_assessment"]) == 3

output = assess_skills(
    student_skills=[],
    mandatory_skills=["Python", "SQL"],
    preferred_skills=["Power BI"],
    confirmed_missing_skills=[]
)

assert output["skill_coverage"] == 0.0
assert output["matched_points"] == 0
assert output["total_points"] == 5
assert output["clarification_required"] == True
assert len(output["skill_assessment"]) == 3

output = assess_skills(
    student_skills=['Python'],
    mandatory_skills=["Python", "SQL"],
    preferred_skills=["Power BI"],
    confirmed_missing_skills=['SQL', 'Power BI']
)

assert output["skill_coverage"] == 40.0
assert output["matched_points"] == 2
assert output["total_points"] == 5
assert output["clarification_required"] == False
assert len(output["skill_assessment"]) == 3

output = assess_skills(
    student_skills=['Power BI'],
    mandatory_skills=["Python", "SQL"],
    preferred_skills=["Power BI"],
    confirmed_missing_skills=[]
)

assert output["skill_coverage"] == 20.0
assert output["matched_points"] == 1
assert output["total_points"] == 5
assert output["clarification_required"] == True
assert len(output["skill_assessment"]) == 3

output = assess_skills(
    student_skills=["Python", "SQL"],
    mandatory_skills=["Python", "SQL"],
    preferred_skills=["Power BI"],
    confirmed_missing_skills=[]
)

assert output["skill_coverage"] == 80.0
assert output["matched_points"] == 4
assert output["total_points"] == 5
assert output["clarification_required"] == True
assert len(output["skill_assessment"]) == 3

print("All 6 scoring integration tests passed!")

output = assess_skills(
    student_skills=["Python", "SQL"],
    mandatory_skills=[],
    preferred_skills=[],
    confirmed_missing_skills=[]
)

assert output["skill_coverage"] is None
assert output["matched_points"] == 0
assert output["total_points"] == 0
assert output["clarification_required"] == False
assert len(output["skill_assessment"]) == 0

output = assess_skills(
 student_skills = ["Python", "python", "PYTHON"],
 mandatory_skills = ["Python", "Python", "SQL"],
 preferred_skills = ["Power BI"],
 confirmed_missing_skills = []
)
assert output["skill_coverage"] == 40.0
assert output["matched_points"] == 2
assert output["total_points"] == 5
assert output["clarification_required"] == True
assert len(output["skill_assessment"]) == 3


output = assess_skills(
  student_skills = ["Python", "SQL"],
  mandatory_skills = ["Python", "SQL"],
  preferred_skills = ["Python", "Power BI"],
  confirmed_missing_skills = []
)
assert output["skill_coverage"] == 80.0
assert output["matched_points"] == 4
assert output["total_points"] == 5
assert output["clarification_required"] == True
assert len(output["skill_assessment"]) == 3


output = assess_skills(
   student_skills = [" PYTHON ", "sql "],
   mandatory_skills = ["python", " SQL"],
   preferred_skills = [" Power BI "],
   confirmed_missing_skills = ["POWER BI"]
)
assert output["skill_coverage"] == 80.0
assert output["matched_points"] == 4
assert output["total_points"] == 5
assert output["clarification_required"] == False
assert len(output["skill_assessment"]) == 3

skill_statuses = {}

for item in output["skill_assessment"]:
    skill_statuses[item["skill"]] = item["status"]

assert skill_statuses["python"] == "matched"
assert skill_statuses["sql"] == "matched"
assert skill_statuses["power bi"] == "confirmed_gap"


output = assess_skills(
  student_skills = ["Excel"],
  mandatory_skills = [],
  preferred_skills = ["Excel", "Power BI"],
  confirmed_missing_skills = []
)
assert output["skill_coverage"] == 50.0
assert output["matched_points"] == 1
assert output["total_points"] == 2
assert output["clarification_required"] == True
assert len(output["skill_assessment"]) == 2

print("All 5 scoring edge case tests passed!")

