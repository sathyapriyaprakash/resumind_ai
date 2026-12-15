
import streamlit as st


def render():
    st.markdown("## 📋 Resume Overview")

    analysis = st.session_state.get("analysis", {})

    if not isinstance(analysis, dict) or not analysis:
        st.warning("No analysis data available.")
        return

    # Summary
    summary = analysis.get(
        "summary",
        analysis.get("resume_summary", "No summary available.")
    )

    st.markdown("### 👤 Candidate Summary")
    st.write(summary)

    # Skills
    skills = analysis.get(
        "skills",
        analysis.get("technical_skills", [])
    )

    st.markdown("### 💡 Identified Skills")

    if isinstance(skills, list):
        if skills:
            st.write(" | ".join(map(str, skills)))
        else:
            st.info("No skills identified.")
    else:
        st.write(skills)

    # Strengths
    strengths = analysis.get("strengths", [])

    st.markdown("### ⭐ Key Strengths")

    if isinstance(strengths, list):
        for strength in strengths:
            st.success(f"✓ {strength}")
    elif strengths:
        st.write(strengths)

    # Experience
    experience = analysis.get(
        "experience",
        analysis.get("work_experience", [])
    )

    st.markdown("### 💼 Work Experience")

    if isinstance(experience, list):
        for item in experience:
            st.write(f"• {item}")
    else:
        st.write(experience)
