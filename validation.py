def validate_cgpa(cgpa):
    if cgpa is None:
        return True

    if isinstance(cgpa, bool):
        return False

    if not isinstance(cgpa, (int, float)):
        return False

    if 0 <= cgpa <= 10:
        return True

    return False


def validate_year(year):
    if year is None:
        return True
    if isinstance(year, bool):
        return False
    if not isinstance(year, int):
        return False
    if 1 <= year <= 5:
        return True

    return False


def validate_optional_string(value):
    if value is None:
        return True

    if not isinstance(value, str):
        return False

    if value.strip() == "":
        return False

    return True


def validate_skill_list(skills):
    if not isinstance(skills, list):
        return False

    for skill in skills:
        if not isinstance(skill, str):
            return False

        if skill.strip() == "":
            return False

    return True


def validate_student_profile(profile):
    errors = []

    if not isinstance(profile, dict):
        return {"valid": False, "errors": ["Profile must be a dictionary"]}

    required_fields = ["student_name", "cgpa", "branch", "year", "skills"]

    for field in required_fields:
        if field not in profile:
            errors.append(f"Missing field: {field}")

    if errors:
        return {"valid": False, "errors": errors}

    if not validate_cgpa(profile["cgpa"]):
        errors.append("Invalid CGPA")
    if not validate_skill_list(profile["skills"]):
        errors.append("Invalid skill list")
    if not validate_year(profile["year"]):
        errors.append("Invalid academic year")
    if not validate_optional_string(profile["branch"]):
        errors.append("Invalid branch")
    if not validate_optional_string(profile["student_name"]):
        errors.append("Invalid student name")

    return {"valid": len(errors) == 0, "errors": errors}


def validate_allowed_branches(branches):
    if branches is None:
        return True

    if not validate_skill_list(branches):
        return False

    if len(branches) == 0:
        return False

    return True


def validate_allowed_years(years):
    if years is None:
        return True
    if not isinstance(years, list):
        return False
    if len(years) == 0:
        return False
    for year in years:
        if not isinstance(year, int):
            return False
        if year is None:
            return False
        if not validate_year(year):
            return False

    return True


def validate_internship_requirements(requirements):
    errors = []

    if not isinstance(requirements, dict):
        return {"valid": False, "errors": ["Requirements must be a dictionary"]}

    required_fields = ["internship_title", "min_required_cgpa", "allowed_branches", "allowed_years", "mandatory_skills", "preferred_skills"]

    for field in required_fields:
        if field not in requirements:
            errors.append(f"Missing field: {field}")

    if errors:
        return {"valid": False, "errors": errors}

    if not validate_cgpa(requirements["min_required_cgpa"]):
        errors.append("Invalid minimum CGPA")
    if not validate_skill_list(requirements["mandatory_skills"]):
        errors.append("Invalid mandatory skills")
    if not validate_skill_list(requirements["preferred_skills"]):
        errors.append("Invalid preferred skills")
    if not validate_allowed_years(requirements["allowed_years"]):
        errors.append("Invalid allowed years")
    if not validate_allowed_branches(requirements["allowed_branches"]):
        errors.append("Invalid allowed branches")
    if not validate_optional_string(requirements["internship_title"]):
        errors.append("Invalid internship title")

    return {"valid": len(errors) == 0, "errors": errors}

def enforce_student_validation(profile):
    result = validate_student_profile(profile)

    if not result["valid"]:
        raise ValueError(
            f"Student profile validation failed: "
            f"{result['errors']}"
        )

    return profile

def enforce_internship_validation(requirements):
    result = validate_internship_requirements(requirements)
    
    if not result["valid"]:
        raise ValueError(
            f"Internship requirement validation failed: "
            f"{result['errors']}"
        )
    
    return requirements
