from utils.extractor import extract_text_from_pdf
from services.gemini_service import get_gemini_analysis

def process_resume(pdf_path: str, jd: str = ""):
    print("STEP 1: Starting PDF extraction...")

    text = extract_text_from_pdf(pdf_path)
    print("STEP 2: PDF extracted successfully.")
    print("Extracted text length:", len(text))

    print("STEP 3: Sending resume to Gemini...")
    analysis = get_gemini_analysis(text, jd)

    print("STEP 4: Gemini analysis completed.")
    print("Analysis:", analysis)

    return text, analysis