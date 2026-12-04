from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    extracted_text = ""

    for page in reader.pages:
        extracted_text += page.extract_text() or ""

    return extracted_text