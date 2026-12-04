from datetime import date


def validate_invoice(invoice):
    required_fields = [
        "vendor_name",
        "invoice_number",
        "invoice_date",
        "due_date",
        "total_amount"
    ]

    for field in required_fields:
        if field not in invoice or invoice[field] is None:
            raise ValueError(f"Missing required field: {field}")

    if not invoice["vendor_name"].strip():
        raise ValueError("Vendor name cannot be empty.")

    if not invoice["invoice_number"].strip():
        raise ValueError("Invoice number cannot be empty.")

    invoice_date = date.fromisoformat(invoice["invoice_date"])
    due_date = date.fromisoformat(invoice["due_date"])

    if due_date < invoice_date:
        raise ValueError("Due date cannot be before invoice date.")

    if invoice["total_amount"] <= 0:
        raise ValueError("Total amount must be greater than zero.")

    return True
