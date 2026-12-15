
import streamlit as st


def get_value(data, possible_keys, default=0):
    for key in possible_keys:
        if key in data and data[key] is not None:
            return data[key]
    return default


def render():
    st.markdown("## 📊 Resume Metrics")

    analysis = st.session_state.get("analysis", {})

    if not isinstance(analysis, dict) or not analysis:
        st.info("Analysis metrics are not available.")
        return

    ats_score = get_value(
        analysis,
        ["ats_score", "ATS Score", "atsScore"]
    )

    match_score = get_value(
        analysis,
        ["match_score", "job_match_score", "matchScore"]
    )

    skills = get_value(
        analysis,
        ["skills", "technical_skills", "extracted_skills"],
        []
    )

    experience = get_value(
        analysis,
        ["experience", "years_of_experience"],
        "N/A"
    )

    if isinstance(skills, list):
        skills_count = len(skills)
    else:
        skills_count = 0

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "ATS Score",
            f"{ats_score}/100"
        )

        st.metric(
            "Skills Identified",
            skills_count
        )

    with col2:
        st.metric(
            "Job Match Score",
            f"{match_score}/100"
        )

        st.metric(
            "Experience",
            experience
        )
