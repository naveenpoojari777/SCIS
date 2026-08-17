import pdfplumber
import os
from docx import Document

def read_text(file_path):

    ext = os.path.splitext(file_path)[1].lower()

    try:

        if ext == ".pdf":

            text = ""

            with pdfplumber.open(file_path) as pdf:

                for page in pdf.pages[:2]:
                    page_text = page.extract_text()

                    if page_text:
                        text += page_text

            return text.lower()

        elif ext == ".docx":

            doc = Document(file_path)

            text = "\n".join([p.text for p in doc.paragraphs])

            return text.lower()

        return ""

    except Exception:
        return ""


def classify_document(text):

    text = text.lower()

    if "approval" in text or "approved amount" in text:
        return "Approval Letter"

    elif "invoice" in text or "hospital bill" in text or "tax invoice" in text:
        return "Hospital Bill"

    elif "policy" in text or "sum insured" in text:
        return "Policy Document"

    elif "investigation" in text or "medical opinion" in text:
        return "Investigation Report"

    elif "discharge summary" in text:
        return "Discharge Summary"

    else:
        return "Unknown"