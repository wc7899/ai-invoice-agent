from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    if reader.is_encrypted:
        raise ValueError("This PDF is password-protected.")

    extracted_text = ""

    for page in reader.pages:
        extracted_text += page.extract_text() or ""

    if not extracted_text.strip():
        raise ValueError(
            "No readable text found in PDF. "
            "The document may be scanned or empty."
        )

    return extracted_text