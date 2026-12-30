def check_branch(branch, allowed_branches):
    if allowed_branches is None:
        return "not_specified"
    if branch is None:
        return 'unclear'
    
    normalized_branch = branch.strip().lower()

    normalized_branches = []

    for item in allowed_branches:
        normalized_branches.append(item.strip().lower())
    
    if normalized_branch in normalized_branches:
        return 'met'
    else:
        return 'not_met'


def check_cgpa(cgpa, min_required_cgpa):
    if min_required_cgpa is None:
        return 'not_specified'
    elif cgpa is None:
        return 'unclear'
    elif cgpa >= min_required_cgpa:
        return 'met'
    else:
        return 'not_met'

def check_year(year, allowed_years):
    if allowed_years is None:
        return "not_specified"
    if year is None:
        return 'unclear'  
    elif year in allowed_years :
        return 'met' 
    else :
        return 'not_met'

def assess_eligibility(student_profile, internship_requirements):

    cgpa_result = check_cgpa(
        student_profile["cgpa"],
        internship_requirements["min_required_cgpa"]
    )

    branch_result = check_branch(
        student_profile["branch"],
        internship_requirements["allowed_branches"]
    )

    year_result = check_year(
        student_profile["year"],
        internship_requirements["allowed_years"]
    )

    results = [cgpa_result, branch_result, year_result]
    
    if 'not_met' in results:
        status ="not_eligible"

    elif "unclear" in results or results.count("not_specified") == 3:
        status = "unclear"
    else:
        status = "eligible"

    return {
        'status': status,
        'requirements' : {
            'cgpa' : cgpa_result,
            'branch': branch_result,
            'year': year_result
        } 
    }
