def identify_mandatory_issues(skill_assessment):
    mandatory_gaps = []
    unconfirmed_mandatory = []

    for item in skill_assessment:

        if item["category"] == "mandatory" and item["status"] == "confirmed_gap":
            mandatory_gaps.append(item["skill"])

        elif item["category"] == "mandatory" and item["status"] == "unconfirmed":
            unconfirmed_mandatory.append(item["skill"])

    return {
        "mandatory_gaps": mandatory_gaps,
        "unconfirmed_mandatory": unconfirmed_mandatory
    }

def generate_recommendation(eligibility_result, skill_result):

    academic_status = eligibility_result["status"]

    issues = identify_mandatory_issues(
        skill_result["skill_assessment"]
    )

    mandatory_gaps = issues["mandatory_gaps"]
    unconfirmed_mandatory = issues["unconfirmed_mandatory"]

    if academic_status == "not_eligible":
        recommendation = "Review the academic eligibility requirements."

    elif academic_status == "unclear":
        recommendation = "Clarify your academic eligibility information."

    elif len(mandatory_gaps) > 0:
        recommendation = "Prioritize improving mandatory skills."

    elif len(unconfirmed_mandatory) > 0:
        recommendation = "Confirm your unverified mandatory skills."

    else:
        recommendation = "Review the job description and consider applying."

    return {
        "recommendation": recommendation,
        "mandatory_gaps": mandatory_gaps,
        "unconfirmed_mandatory": unconfirmed_mandatory
    }

if __name__ == "__main__":

    eligibility_result = {
        "status": "eligible"
    }

    skill_result = {
        "skill_assessment": [
            {
                "skill": "python",
                "category": "mandatory",
                "status": "matched"
            },
            {
                "skill": "sql",
                "category": "mandatory",
                "status": "unconfirmed"
            }
        ]
    }

    output = generate_recommendation(
        eligibility_result,
        skill_result
    )

    print(output)