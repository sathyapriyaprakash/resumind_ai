
import streamlit as st
from io import BytesIO
from html import escape

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


def format_analysis(data, level=0):
    elements = []

    if isinstance(data, dict):
        for key, value in data.items():
            title = str(key).replace("_", " ").title()

            elements.append(
                Paragraph(
                    f"<b>{escape(title)}</b>",
                    getSampleStyleSheet()["Heading3"]
                )
            )

            elements.extend(format_analysis(value, level + 1))

    elif isinstance(data, list):
        for item in data:
            elements.extend(format_analysis(item, level + 1))

    else:
        text = escape(str(data)).replace("\n", "<br/>")
        elements.append(
            Paragraph(
                text,
                getSampleStyleSheet()["BodyText"]
            )
        )

    elements.append(Spacer(1, 8))
    return elements


def generate_pdf(analysis):
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = [
        Paragraph("Resumind AI - Resume Analysis Report",
                  styles["Title"]),
        Spacer(1, 20)
    ]

    content.extend(format_analysis(analysis))

    document.build(content)

    buffer.seek(0)
    return buffer.getvalue()


def render():
    st.markdown("## 📥 Download Your Report")

    analysis = st.session_state.get("analysis", {})

    if not analysis:
        st.warning("No resume analysis available.")
        return

    pdf_data = generate_pdf(analysis)

    st.download_button(
        label="⬇️ Download Resume Report",
        data=pdf_data,
        file_name="Resumind_AI_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )
