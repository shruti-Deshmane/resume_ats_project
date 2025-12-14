# utils/pdf_reader.py

import pdfplumber

def read_pdf(file_path):
    """Read text from a PDF file and return as string."""
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text
