from app.database import search_invoice_by_number

invoice_number = input("Enter invoice number: ")

invoice = search_invoice_by_number(invoice_number)

if invoice is None:
    print("Invoice not found.")
else:
    print("\nInvoice Found")
    print("-" * 40)
    print(f"Vendor: {invoice[1]}")
    print(f"Invoice Number: {invoice[2]}")
    print(f"Invoice Date: {invoice[3]}")
    print(f"Due Date: {invoice[4]}")
    print(f"Total Amount: ${invoice[5]:,.2f}")
