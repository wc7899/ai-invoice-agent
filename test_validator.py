from app.validator import validate_invoice

invoice = {
    "vendor_name": "ABC Supplies",
    "invoice_number": "INV-1025",
    "invoice_date": "2026-12-01",
    "due_date": "2027-01-15",
    "total_amount": 1250.00
}

try:
    result = validate_invoice(invoice)
    print("Invoice validation successful:", result)

except ValueError as error:
    print("Invoice validation failed:", error)
