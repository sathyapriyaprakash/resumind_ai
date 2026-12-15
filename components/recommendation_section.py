
import streamlit as st


def render():
    st.markdown("## 🚀 Career Recommendations")

    analysis = st.session_state.get("analysis", {})

    if not isinstance(analysis, dict) or not analysis:
        st.warning("No recommendations available.")
        return

    # Skill gaps
    skill_gaps = analysis.get(
        "skill_gaps",
        analysis.get("missing_skills", [])
    )

    st.markdown("### 🎯 Skills to Improve")

    if isinstance(skill_gaps, list):
        if skill_gaps:
            for skill in skill_gaps:
                st.warning(f"• {skill}")
        else:
            st.success("No skill gaps identified.")
    else:
        st.write(skill_gaps)

    # Improvement suggestions
    suggestions = analysis.get(
        "improvement_suggestions",
        analysis.get("suggestions", [])
    )

    st.markdown("### 📈 Improvement Suggestions")

    if isinstance(suggestions, list):
        for suggestion in suggestions:
            st.write(f"✓ {suggestion}")
    elif suggestions:
        st.write(suggestions)

    # Career recommendations
    careers = analysis.get(
        "career_recommendations",
        analysis.get("recommended_roles", [])
    )

    st.markdown("### 💼 Recommended Career Roles")

    if isinstance(careers, list):
        for career in careers:
            st.info(f"🚀 {career}")
    elif careers:
        st.write(careers)

    # Learning roadmap
    roadmap = analysis.get(
        "roadmap",
        analysis.get("learning_roadmap", [])
    )

    st.markdown("### 🗺️ Learning Roadmap")

    if isinstance(roadmap, list):
        for index, step in enumerate(roadmap, 1):
            st.write(f"**Step {index}:** {step}")
    elif roadmap:
        st.write(roadmap)
