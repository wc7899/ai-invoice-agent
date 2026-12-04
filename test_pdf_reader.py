from app.pdf_reader import extract_text_from_pdf

pdf_path = "sample_invoice.pdf"

text = extract_text_from_pdf(pdf_path)

print("Extracted Invoice Text:")
print("-----------------------")
print(text)