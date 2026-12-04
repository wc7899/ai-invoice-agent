from app.pdf_reader import extract_text_from_pdf
from app.processor import process_invoice
from app.database import create_database, save_invoice

pdf_path = "sample_invoice.pdf"

try:
    # Step 1: Extract text from PDF
    invoice_text = extract_text_from_pdf(pdf_path)

    # Step 2: Send extracted text to Gemini
    invoice_data = process_invoice(invoice_text)

    # Step 3: Save invoice to database
    create_database()
    save_invoice(invoice_data)

    # Step 3: Display validated invoice information
    print("PDF Invoice Processed Successfully!")
    print("-----------------------------------")
    print("Vendor:", invoice_data["vendor_name"])
    print("Invoice Number:", invoice_data["invoice_number"])
    print("Invoice Date:", invoice_data["invoice_date"])
    print("Due Date:", invoice_data["due_date"])
    print("Total Amount:", invoice_data["total_amount"])

except (ValueError, OSError) as error:
    print("Invoice processing failed:", error)