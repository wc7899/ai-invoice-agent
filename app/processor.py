import json
from dotenv import load_dotenv
from google import genai

from app.validator import validate_invoice

load_dotenv()


def process_invoice(invoice_text):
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

    client = None

    try:
        client = genai.Client()

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={
                    "response_mime_type": "application/json"
                }
            )
        except Exception as error:
            raise RuntimeError(
                f"Gemini API request failed: {error}"
            ) from error

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        try:
            invoice_data = json.loads(response.text)
        except json.JSONDecodeError as error:
            raise ValueError(
                "Gemini returned invalid JSON."
            ) from error

        validate_invoice(invoice_data)

        return invoice_data

    finally:
        if client is not None:
            client.close()
