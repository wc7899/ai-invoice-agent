from app.database import search_invoices_by_vendor

vendor = input("Enter vendor name to search: ")

invoices = search_invoices_by_vendor(vendor)

if not invoices:
    print("No invoices found.")
else:
    for invoice in invoices:
        print(f"\nVendor: {invoice[1]}")
        print(f"Invoice Number: {invoice[2]}")
        print(f"Total Amount: ${invoice[5]:,.2f}")
