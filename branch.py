def check_branch(branch, allowed_branches):
    if branch is None: 
        return('unclear')
    
    normalized_branch = branch.strip().lower()

    normalized_branches = []

    for item in allowed_branches:
        normalized_branches.append(item.strip().lower())

    if normalized_branch in normalized_branches:
        return "met"
    else:
        return "not_met"
allowed_branches = [
    'Electrical Engineering',
    'Mechanical Engineering'
]
print(check_branch("electrical engineering", allowed_branches))
print(check_branch("  Mechanical Engineering  ", allowed_branches))
print(check_branch("ELECTRICAL ENGINEERING", allowed_branches))
print(check_branch("Civil Engineering", allowed_branches))
print(check_branch(None, allowed_branches))