from app.processor import process_invoice

invoice_text = """
ABC Supplies

Invoice Number: INV-1025
Invoice Date: December 1, 2026
Due Date: January 15, 2027
Total Amount: $1,250.00
"""

try:
    result = process_invoice(invoice_text)

    print("Invoice processed successfully!")
    print("-------------------------------")
    print("Vendor:", result["vendor_name"])
    print("Invoice Number:", result["invoice_number"])
    print("Invoice Date:", result["invoice_date"])
    print("Due Date:", result["due_date"])
    print("Total Amount:", result["total_amount"])

except ValueError as error:
    print("Invoice validation failed:", error)