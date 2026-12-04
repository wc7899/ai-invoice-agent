from app.database import create_database, save_invoice

# Create the database table
create_database()

# Sample invoice data
invoice = {
    "vendor_name": "ABC Supplies",
    "invoice_number": "INV-1025",
    "invoice_date": "2026-12-01",
    "due_date": "2027-01-15",
    "total_amount": 1250.00
}

# Save invoice
save_invoice(invoice)