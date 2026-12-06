from app.database import get_all_invoices, get_total_invoice_amount

invoices = get_all_invoices()

if not invoices:
    print("No invoices found.")
else:
    print("\nSaved Invoices")
    print("=" * 60)

    for invoice in invoices:
        print(f"ID: {invoice[0]}")
        print(f"Vendor: {invoice[1]}")
        print(f"Invoice Number: {invoice[2]}")
        print(f"Invoice Date: {invoice[3]}")
        print(f"Due Date: {invoice[4]}")
        print(f"Total Amount: ${invoice[5]:,.2f}")
        print("-" * 60)

    total = get_total_invoice_amount()

    print(f"\nTotal Invoice Amount: ${total:,.2f}")
