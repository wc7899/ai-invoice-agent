from dotenv import load_dotenv
from google import genai
import json

load_dotenv()

client = genai.Client()

prompt = """
Extract the following invoice information:

Vendor: ABC Supplies
Invoice number: INV-1025
Invoice date: December 1, 2026
Due date: January 15, 2027
Total amount: $1,250.00

Return ONLY valid JSON with these fields:
- vendor_name
- invoice_number
- invoice_date (YYYY-MM-DD)
- due_date (YYYY-MM-DD)
- total_amount (number, without currency symbols)
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={
        "response_mime_type": "application/json"
    }
)

invoice_data = json.loads(response.text)

print(json.dumps(invoice_data, indent=4))

client.close()
