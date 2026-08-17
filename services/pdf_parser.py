import os
import pdfplumber

# Folder containing all claim PDFs
PDF_FOLDER = os.path.join("claims", "raw_pdfs")


def get_all_pdfs():
    """
    Returns all PDF file paths from the raw_pdfs folder.
    """

    if not os.path.exists(PDF_FOLDER):
        raise FileNotFoundError(f"Folder not found: {PDF_FOLDER}")

    pdf_files = [
        os.path.join(PDF_FOLDER, f)
        for f in os.listdir(PDF_FOLDER)
        if f.lower().endswith(".pdf")
    ]

    pdf_files.sort()

    return pdf_files


def extract_text(pdf_path):
    """
    Extract all text from a PDF.
    """

    full_text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                full_text += text + "\n"

    return full_text


if __name__ == "__main__":

    pdfs = get_all_pdfs()

    print(f"Total PDFs : {len(pdfs)}")

    sample = pdfs[0]

    print(f"\nReading : {os.path.basename(sample)}\n")

    print(extract_text(sample)[:3000])