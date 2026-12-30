from recommendation import generate_recommendation


def run_test(test_number, academic_status, skills,
             expected_recommendation, expected_gaps,
             expected_unconfirmed):

    eligibility_result = {"status": academic_status}
    skill_result = {"skill_assessment": skills}

    output = generate_recommendation(
        eligibility_result, skill_result
    )

    assert output["recommendation"] == expected_recommendation
    assert output["mandatory_gaps"] == expected_gaps
    assert output["unconfirmed_mandatory"] == expected_unconfirmed

    print(f"Recommendation test {test_number} passed!")


# Test 1: Academically ineligible

run_test(
    1,
    "not_eligible",
    [
        {"skill": "python", "category": "mandatory", "status": "matched"},
        {"skill": "sql", "category": "mandatory", "status": "unconfirmed"}
    ],
    "Review the academic eligibility requirements.",
    [],
    ["sql"]
)


# Test 2: Academic eligibility unclear

run_test(
    2,
    "unclear",
    [
        {"skill": "python", "category": "mandatory", "status": "matched"},
        {"skill": "sql", "category": "mandatory", "status": "confirmed_gap"}
    ],
    "Clarify your academic eligibility information.",
    ["sql"],
    []
)


# Test 3: Confirmed mandatory skill gap

run_test(
    3,
    "eligible",
    [
        {"skill": "python", "category": "mandatory", "status": "matched"},
        {"skill": "sql", "category": "mandatory", "status": "confirmed_gap"}
    ],
    "Prioritize improving mandatory skills.",
    ["sql"],
    []
)


# Test 4: Unconfirmed mandatory skill

run_test(
    4,
    "eligible",
    [
        {"skill": "python", "category": "mandatory", "status": "matched"},
        {"skill": "sql", "category": "mandatory", "status": "unconfirmed"}
    ],
    "Confirm your unverified mandatory skills.",
    [],
    ["sql"]
)


# Test 5: All mandatory skills matched

run_test(
    5,
    "eligible",
    [
        {"skill": "python", "category": "mandatory", "status": "matched"},
        {"skill": "sql", "category": "mandatory", "status": "matched"}
    ],
    "Review the job description and consider applying.",
    [],
    []
)


# Test 6: Confirmed gap and unconfirmed skill

run_test(
    6,
    "eligible",
    [
        {"skill": "python", "category": "mandatory", "status": "confirmed_gap"},
        {"skill": "sql", "category": "mandatory", "status": "unconfirmed"}
    ],
    "Prioritize improving mandatory skills.",
    ["python"],
    ["sql"]
)


# Test 7: Only preferred skill gap

run_test(
    7,
    "eligible",
    [
        {"skill": "power bi", "category": "preferred", "status": "confirmed_gap"}
    ],
    "Review the job description and consider applying.",
    [],
    []
)


print("\nAll 7 recommendation tests passed!")