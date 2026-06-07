import requests
import os
from dotenv import load_dotenv

load_dotenv()

BREVO_API_KEY = os.getenv("BREVO_API_KEY")

url = "https://api.brevo.com/v3/smtp/email"

headers = {
    "accept": "application/json",
    "api-key": BREVO_API_KEY,
    "content-type": "application/json"
}

payload = {
    "sender": {
        "name": "Rajeswari",
        "email": "gunisettyraji123@gmail.com"
    },
    "to": [
        {
            "email": "gunisettyraji123@gmail.com"
        }
    ],
    "subject": "Brevo Test Email",
    "htmlContent": "<h1>Hello from Brevo!</h1>"
}

response = requests.post(url, json=payload, headers=headers)

print("Status:", response.status_code)
print(response.text)