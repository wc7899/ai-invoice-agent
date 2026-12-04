import json
from dotenv import load_dotenv
from google import genai

from app.validator import validate_invoice

load_dotenv()


def process_invoice(invoice_text):
    client = genai.Client()

    prompt = f"""
    Extract invoice information from the following text.

    Invoice:
    {invoice_text}

    Return ONLY valid JSON with these fields:
    - vendor_name
    - invoice_number
    - invoice_date (YYYY-MM-DD)
    - due_date (YYYY-MM-DD)
    - total_amount (number)
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        invoice_data = json.loads(response.text)

        validate_invoice(invoice_data)

        return invoice_data

    finally:
        client.close()
