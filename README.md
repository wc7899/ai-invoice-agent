# AI Invoice Processing Agent

An AI-powered invoice processing application built with Python, Google's Gemini API, PDF text extraction, and SQLite. It automates invoice data extraction, validation, and storage.

## Features

- **AI Invoice Extraction:** Uses Google's Gemini API to extract invoice information from PDF documents.
- **Structured JSON Output:** Returns extracted information in a structured JSON format.
- **Invoice Validation:** Checks required fields, invoice dates, due dates, and total amounts.
- **PDF Processing:** Extracts text from PDF invoices using pypdf.
- **Duplicate Detection:** Prevents duplicate invoices from being saved to the database.
- **SQLite Database:** Stores invoice records for future retrieval.
- **Invoice Search:** Search saved invoices by vendor name or invoice number.
- **Invoice Summary:** Calculates the total amount of saved invoices.
- **Error Handling:** Handles missing files, unreadable PDFs, and invalid invoice data.

## Technologies Used

- Python
- Google Gemini API (`gemini-3.5-flash-lite`)
- SQLite
- pypdf
- python-dotenv

## How It Works

1. The user provides a PDF invoice.
2. The application extracts text from the PDF.
3. The extracted text is sent to Google's Gemini API.
4. Gemini identifies invoice information and returns structured JSON.
5. The application validates the extracted data.
6. Valid invoice records are saved to the SQLite database.
7. Duplicate invoices are rejected.

## Extracted Invoice Information

The application extracts the following fields:

- Vendor Name
- Invoice Number
- Invoice Date
- Due Date
- Total Amount

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/wc7899/ai-invoice-agent.git
cd ai-invoice-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key.

### 5. Run the application

```bash
python3 -m app.cli
```

## Example Usage

The application provides a command-line menu with the following options:

1. Process a PDF invoice
2. View all saved invoices
3. Search invoices by vendor
4. Search by invoice number
5. View total invoice amount
6. Exit

## Testing

The application has been tested with sample PDF invoices to verify:

- Correct extraction of invoice information.
- JSON formatting and required-field validation.
- Duplicate invoice detection.
- Database storage and retrieval.
- Vendor and invoice number searches.
- Invoice total calculations.
- Error handling for missing and unreadable PDF files.

## Future Improvements

- Add a FastAPI endpoint for invoice uploads.
- Support scanned PDFs using OCR.
- Add automated tests for the complete application workflow.

## Author

GitHub: https://github.com/wc7899