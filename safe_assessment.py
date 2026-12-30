from error_handler import handle_error


def safe_assess_internship(student_text, jd_text):

    if not isinstance(student_text, str) or not student_text.strip():
        return {
            "success": False,
            "data": None,
            "error": "Please provide your student profile or resume."
        }

    if not isinstance(jd_text, str) or not jd_text.strip():
        return {
            "success": False,
            "data": None,
            "error": "Please provide the internship job description."
        }

    try:
        from assessment import assess_internship

        result = assess_internship(
            student_text,
            jd_text
        )

        return {
            "success": True,
            "data": result,
            "error": None
        }

    except Exception as error:

        return {
            "success": False,
            "data": None,
            "error": handle_error(error)
        }