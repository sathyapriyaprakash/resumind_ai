
import streamlit as st
import google.generativeai as genai
from config import GEMINI_API_KEY, MODEL_NAME


def render():
    st.markdown("## 💬 Chat with Your Resume")
    st.caption("Ask anything about your resume and career.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display previous messages
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask something about your resume...")

    if prompt:
        st.session_state.chat_history.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        try:
            genai.configure(api_key=GEMINI_API_KEY)

            model = genai.GenerativeModel(MODEL_NAME)

            resume_context = st.session_state.get(
                "resume_text", ""
            )

            analysis_context = st.session_state.get(
                "analysis", {}
            )

            response = model.generate_content(
                f"""
                You are a professional career assistant.

                Resume:
                {resume_context}

                Resume Analysis:
                {analysis_context}

                User Question:
                {prompt}

                Give a clear and helpful answer.
                """
            )

            answer = response.text

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer
            })

            with st.chat_message("assistant"):
                st.write(answer)

        except Exception as e:
            st.error(f"Chat error: {e}")
