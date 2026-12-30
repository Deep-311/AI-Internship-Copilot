
import streamlit as st
import hashlib

from safe_assessment import safe_assess_internship
from pdf_parser import extract_pdf_text
from skill_clarification import apply_skill_clarification


# PAGE CONFIGURATION

st.set_page_config(
    page_title="AI Internship Copilot",
    page_icon="🎯",
    layout="wide"
)


# SESSION STATE

if "assessment" not in st.session_state:
    st.session_state.assessment = None

if "analysis_id" not in st.session_state:
    st.session_state.analysis_id = 0

if "input_signature" not in st.session_state:
    st.session_state.input_signature = None


# HEADER

st.title("🎯 AI Internship Copilot")

st.subheader(
    "Know your eligibility. Understand your skill gaps."
)

st.write(
    "Compare your student profile with an internship "
    "and discover your next steps."
)

st.divider()


# INPUT SECTION

col1, col2 = st.columns(2)

with col1:

    st.header("Student Profile")

    profile_method = st.radio(
        "Choose input method",
        ["Enter manually", "Upload resume PDF"],
        key="profile_method"
    )

    student_text = ""

    if profile_method == "Enter manually":

        student_text = st.text_area(
            "Enter your student profile",
            height=220,
            placeholder="Name, branch, year, CGPA, skills..."
        )

    else:

        resume_file = st.file_uploader(
            "Upload resume PDF",
            type=["pdf"],
            key="resume"
        )

        if resume_file is not None:

            try:
                student_text = extract_pdf_text(
                    resume_file.getvalue()
                )

                st.success("Resume extracted successfully.")

            except ValueError as error:
                st.error(str(error))


with col2:

    st.header("Internship Details")

    jd_method = st.radio(
        "Choose input method",
        ["Paste job description", "Upload JD PDF"],
        key="jd_method"
    )

    jd_text = ""

    if jd_method == "Paste job description":

        jd_text = st.text_area(
            "Enter internship job description",
            height=220,
            placeholder="Eligibility criteria, required skills..."
        )

    else:

        jd_file = st.file_uploader(
            "Upload internship PDF",
            type=["pdf"],
            key="jd"
        )

        if jd_file is not None:

            try:
                jd_text = extract_pdf_text(
                    jd_file.getvalue()
                )

                st.success("Job description extracted successfully.")

            except ValueError as error:
                st.error(str(error))


# INPUT CHANGE DETECTION

signature = hashlib.sha256(
    repr((student_text, jd_text)).encode("utf-8")
).hexdigest()

if (
    st.session_state.assessment is not None
    and st.session_state.input_signature != signature
):
    st.session_state.assessment = None


# CONSENT AND ANALYSIS

st.divider()

st.caption(
    "Submitted text is sent to Gemini for analysis. "
    "Avoid including unnecessary personal information."
)

consent = st.checkbox(
    "I agree to send the submitted text to Gemini."
)

ready = bool(
    student_text.strip()
    and jd_text.strip()
    and consent
)

if st.button(
    "Analyze Internship",
    type="primary",
    disabled=not ready,
    use_container_width=True
):

    st.session_state.assessment = None

    with st.spinner("Analyzing your internship..."):

        response = safe_assess_internship(
            student_text,
            jd_text
        )

    if response["success"]:

        st.session_state.assessment = response["data"]

        st.session_state.input_signature = signature

        st.session_state.analysis_id += 1

        st.success("Analysis completed successfully!")

    else:

        st.error(response["error"])


# RESULTS DASHBOARD

if st.session_state.assessment is not None:

    result = st.session_state.assessment

    profile = result["student_profile"]
    requirements = result["internship_requirements"]
    eligibility = result["academic_eligibility"]
    skills = result["skill_result"]
    recommendation = result["recommendation_result"]

    st.divider()

    st.header("Assessment Results")

    st.subheader(
        requirements["internship_title"]
        or "Internship Assessment"
    )

    st.caption(
        f"Assessment for {profile['student_name'] or 'Student'}"
    )

    # SUMMARY METRICS

    metric1, metric2, metric3 = st.columns(3)

    academic_labels = {
        "eligible": "Eligible",
        "not_eligible": "Not Eligible",
        "unclear": "Unclear"
    }

    coverage = skills["skill_coverage"]

    metric1.metric(
        "Academic Eligibility",
        academic_labels.get(
            eligibility["status"], "Unknown"
        )
    )

    metric2.metric(
        "Weighted Skill Coverage",
        f"{coverage:g}%" if coverage is not None else "N/A"
    )

    metric3.metric(
        "Matched Points",
        f"{skills['matched_points']}/{skills['total_points']}"
    )

    if coverage is not None:

        st.progress(coverage / 100)

    st.caption(
        "Skill coverage measures matched requirements, "
        "not your probability of getting selected."
    )

    # ACADEMIC ELIGIBILITY

    st.divider()

    st.subheader("Academic Eligibility Breakdown")

    status_labels = {
        "met": "Met",
        "not_met": "Not Met",
        "unclear": "Unclear",
        "not_specified": "Not Specified"
    }

    academic_rows = [
        {
            "Criterion": "CGPA",
            "Your Profile": str(profile["cgpa"])
            if profile["cgpa"] is not None else "Unknown",
            "Requirement": str(requirements["min_required_cgpa"])
            if requirements["min_required_cgpa"] is not None
            else "Not specified",
            "Status": status_labels[
                eligibility["requirements"]["cgpa"]
            ]
        },
        {
            "Criterion": "Branch",
            "Your Profile": profile["branch"] or "Unknown",
            "Requirement": ", ".join(
                requirements["allowed_branches"] or []
            ) or "Not specified",
            "Status": status_labels[
                eligibility["requirements"]["branch"]
            ]
        },
        {
            "Criterion": "Academic Year",
            "Your Profile": str(profile["year"])
            if profile["year"] is not None else "Unknown",
            "Requirement": ", ".join(
                map(str, requirements["allowed_years"] or [])
            ) or "Not specified",
            "Status": status_labels[
                eligibility["requirements"]["year"]
            ]
        }
    ]

    st.table(academic_rows)

    # SKILL ASSESSMENT

    st.divider()

    st.subheader("Skill Assessment")

    skill_labels = {
        "matched": "Matched",
        "unconfirmed": "Unconfirmed",
        "confirmed_gap": "Confirmed Gap"
    }

    ordered_skills = sorted(
        skills["skill_assessment"],
        key=lambda item: (
            item["category"] != "mandatory",
            item["skill"]
        )
    )

    skill_rows = []

    for item in ordered_skills:

        skill_rows.append({
            "Skill": item["skill"],
            "Category": item["category"].capitalize(),
            "Status": skill_labels[item["status"]]
        })

    if skill_rows:

        st.table(skill_rows)

    else:

        st.info("No specific skill requirements were extracted.")

    # RECOMMENDATION

    st.divider()

    st.subheader("Recommended Next Steps")

    st.info(recommendation["recommendation"])

    if recommendation["mandatory_gaps"]:

        st.write("**Mandatory skills to improve:**")

        for skill in recommendation["mandatory_gaps"]:
            st.write(f"- {skill}")

    if recommendation["unconfirmed_mandatory"]:

        st.write("**Mandatory skills to clarify:**")

        for skill in recommendation["unconfirmed_mandatory"]:
            st.write(f"- {skill}")

    # SKILL CLARIFICATION

    unconfirmed_skills = [
        item
        for item in ordered_skills
        if item["status"] == "unconfirmed"
    ]

    if unconfirmed_skills:

        st.divider()

        st.subheader("Clarify Your Skills")

        st.write(
            "These skills were not confirmed in your profile. "
            "Tell us whether you possess them."
        )

        answers = {}

        with st.form("clarification_form"):

            for item in unconfirmed_skills:

                skill = item["skill"]

                answer = st.radio(
                    f"Do you know {skill}? "
                    f"({item['category']})",
                    ["Skip", "Yes", "No"],
                    horizontal=True,
                    key=(
                        f"clarify_"
                        f"{st.session_state.analysis_id}_"
                        f"{skill}"
                    )
                )

                answers[skill] = answer.lower()

            submitted = st.form_submit_button(
                "Update Assessment",
                type="primary"
            )

        if submitted:

            try:

                st.session_state.assessment = (
                    apply_skill_clarification(
                        result,
                        answers
                    )
                )

                st.rerun()

            except ValueError as error:

                st.error(str(error))

    else:

        st.success("No pending skill clarification.")

    # TRANSPARENCY

    st.divider()

    with st.expander("View Extracted Information"):

        st.write("Student Profile")
        st.json(profile)

        st.write("Internship Requirements")
        st.json(requirements)

    with st.expander("View Complete Assessment JSON"):

        st.json(result)

    st.caption(
        "This assessment is based on extracted and "
        "self-reported information. Final eligibility "
        "and selection decisions belong to the employer."
    )

    # CLEAR RESULTS

    if st.button("Clear Assessment"):

        st.session_state.assessment = None
        st.session_state.input_signature = None

        st.rerun()
