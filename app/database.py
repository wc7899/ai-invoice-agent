import sqlite3


def create_database():
    connection = sqlite3.connect("invoices.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vendor_name TEXT NOT NULL,
        invoice_number TEXT NOT NULL,
        invoice_date TEXT NOT NULL,
        due_date TEXT NOT NULL,
        total_amount REAL NOT NULL,
        UNIQUE(vendor_name, invoice_number)
        )
    """)

    connection.commit()
    connection.close()


def save_invoice(invoice):
    connection = sqlite3.connect("invoices.db")
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO invoices (
                vendor_name,
                invoice_number,
                invoice_date,
                due_date,
                total_amount
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            invoice["vendor_name"],
            invoice["invoice_number"],
            invoice["invoice_date"],
            invoice["due_date"],
            invoice["total_amount"]
        ))

        connection.commit()
        print("Invoice saved successfully!")
        return True

    except sqlite3.IntegrityError:
        print("Duplicate invoice detected! Invoice was not saved.")
        return False

    finally:
        connection.close()

    
def get_all_invoices():
    connection = sqlite3.connect("invoices.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM invoices
        ORDER BY id
    """)

    invoices = cursor.fetchall()

    connection.close()

    return invoices

def get_total_invoice_amount():
    connection = sqlite3.connect("invoices.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT SUM(total_amount)
        FROM invoices
    """)

    total = cursor.fetchone()[0]

    connection.close()

    return total if total is not None else 0

def search_invoices_by_vendor(vendor_name):
    connection = sqlite3.connect("invoices.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM invoices
        WHERE vendor_name LIKE ?
        ORDER BY id
    """, (f"%{vendor_name}%",))

    invoices = cursor.fetchall()
    connection.close()

    return invoices

def search_invoice_by_number(invoice_number):
    connection = sqlite3.connect("invoices.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM invoices
        WHERE UPPER(invoice_number) = UPPER(?)
    """, (invoice_number,))

    invoice = cursor.fetchone()
    connection.close()

    return invoice


def migrate_database():
    connection = sqlite3.connect("invoices.db")
    cursor = connection.cursor()

    # Remove duplicates regardless of capitalization or extra spaces
    cursor.execute("""
        DELETE FROM invoices
        WHERE id NOT IN (
            SELECT MIN(id)
            FROM invoices
            GROUP BY
                LOWER(TRIM(vendor_name)),
                UPPER(TRIM(invoice_number))
        )
    """)

    # Replace the previous unique index
    cursor.execute("DROP INDEX IF EXISTS unique_vendor_invoice")

    cursor.execute("""
        CREATE UNIQUE INDEX unique_vendor_invoice
        ON invoices (
            LOWER(TRIM(vendor_name)),
            UPPER(TRIM(invoice_number))
        )
    """)

    connection.commit()
    connection.close()

    print("Database migration completed!")


if __name__ == "__main__":
    create_database()
    print("Invoice database created successfully!")
