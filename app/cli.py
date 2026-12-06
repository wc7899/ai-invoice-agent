import sys
from pathlib import Path

from app.pdf_reader import extract_text_from_pdf
from app.processor import process_invoice
from app.database import (
    create_database,
    save_invoice,
    get_all_invoices,
    get_total_invoice_amount,
    search_invoices_by_vendor,
    search_invoice_by_number
)


def display_menu():
    print("\nAI Invoice Processing Agent")
    print("=" * 35)
    print("1. Process a PDF invoice")
    print("2. View all saved invoices")
    print("3. Search invoices by vendor")
    print("4. Search by invoice number")
    print("5. View total invoice amount")
    print("6. Exit")


def process_pdf_invoice():
    pdf_path = input("\nEnter the PDF file path: ")

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}")
        return

    if pdf_path.suffix.lower() != ".pdf":
        print("Error: Please provide a PDF file.")
        return

    try:
        invoice_text = extract_text_from_pdf(str(pdf_path))

        invoice_data = process_invoice(invoice_text)

        create_database()
        saved = save_invoice(invoice_data)

        if not saved:
            return

        print("\nInvoice Processing Results")
        print("--------------------------")
        print("Vendor:", invoice_data["vendor_name"])
        print("Invoice Number:", invoice_data["invoice_number"])
        print("Invoice Date:", invoice_data["invoice_date"])
        print("Due Date:", invoice_data["due_date"])
        print("Total Amount:", f"${invoice_data['total_amount']:,.2f}")

    except (ValueError, OSError, RuntimeError) as error:
        print("Invoice processing failed:", error)


def display_all_invoices():
    invoices = get_all_invoices()

    if not invoices:
        print("\nNo invoices found.")
        return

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

def search_vendor():
    vendor_name = input("\nEnter vendor name to search: ")

    invoices = search_invoices_by_vendor(vendor_name)

    if not invoices:
        print("No invoices found for this vendor.")
        return

    print("\nSearch Results")
    print("=" * 50)

    for invoice in invoices:
        print(f"Vendor: {invoice[1]}")
        print(f"Invoice Number: {invoice[2]}")
        print(f"Invoice Date: {invoice[3]}")
        print(f"Due Date: {invoice[4]}")
        print(f"Total Amount: ${invoice[5]:,.2f}")
        print("-" * 50)

def search_by_invoice_number():
    invoice_number = input("\nEnter invoice number: ")

    invoice = search_invoice_by_number(invoice_number)

    if invoice is None:
        print("Invoice not found.")
        return

    print("\nInvoice Found")
    print("-" * 40)
    print(f"Vendor: {invoice[1]}")
    print(f"Invoice Number: {invoice[2]}")
    print(f"Invoice Date: {invoice[3]}")
    print(f"Due Date: {invoice[4]}")
    print(f"Total Amount: ${invoice[5]:,.2f}")

def display_total_invoice_amount():
    total = get_total_invoice_amount()

    print("\nInvoice Summary")
    print("=" * 40)
    print(f"Total Invoice Amount: ${total:,.2f}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 -m app.cli <invoice.pdf>")
        return

    pdf_path = Path(sys.argv[1])

    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}")
        return

    if pdf_path.suffix.lower() != ".pdf":
        print("Error: Please provide a PDF file.")
        return

    try:
        invoice_text = extract_text_from_pdf(str(pdf_path))

        invoice_data = process_invoice(invoice_text)

        create_database()
        saved = save_invoice(invoice_data)

        if not saved:
            return

        print("\nInvoice Processing Results")
        print("--------------------------")
        print("Vendor:", invoice_data["vendor_name"])
        print("Invoice Number:", invoice_data["invoice_number"])
        print("Invoice Date:", invoice_data["invoice_date"])
        print("Due Date:", invoice_data["due_date"])
        print("Total Amount:", invoice_data["total_amount"])

    except (ValueError, OSError) as error:
        print("Invoice processing failed:", error)


if __name__ == "__main__":
    while True:
        display_menu()

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            process_pdf_invoice()

        elif choice == "2":
            display_all_invoices()

        elif choice == "3":
            search_vendor()

        elif choice == "4":
            search_by_invoice_number()

        elif choice == "5":
            display_total_invoice_amount()

        elif choice == "6":
            print("Thank you for using AI Invoice Processing Agent!")
            break

        else:
            print("This option is not implemented yet.")
