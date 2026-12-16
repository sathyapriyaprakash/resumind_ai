
import streamlit as st
import traceback
from services.resume_service import process_resume


def render():

    st.markdown(
        "<h2 class='text-gradient'>AI is analyzing your profile...</h2>",
        unsafe_allow_html=True
    )

    st.info("Please wait while Gemini AI analyzes your resume.")

    try:
        with st.spinner("Processing your resume..."):

            # Check uploaded resume
            resume_path = st.session_state.get("resume_path")

            if not resume_path:
                st.error("Resume file path is missing.")
                return

            # Process resume
            text, analysis = process_resume(
                resume_path,
                st.session_state.get("job_description", "")
            )

            # Validate response
            if not text:
                st.error("Could not extract text from the PDF.")
                return

            if not analysis:
                st.error("Gemini returned an empty analysis.")
                return

            # Save results
            st.session_state.resume_text = text
            st.session_state.analysis = analysis

            # Navigate to results
            st.session_state.page = "results"

        st.rerun()

    except Exception as e:
        st.error(f"Analysis failed: {str(e)}")

        with st.expander("Technical error details"):
            st.code(traceback.format_exc())

        if st.button("Go Back to Upload"):
            st.session_state.page = "upload"
            st.rerun()
