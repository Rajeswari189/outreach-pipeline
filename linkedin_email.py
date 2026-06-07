import requests
import os
from dotenv import load_dotenv

load_dotenv()

AUTH_TOKEN = os.getenv("EAZYREACH_AUTH_TOKEN")

url = "https://api.superflow.run/b2b/linkedin-emails"

headers = {
    "Authorization": f"Bearer {AUTH_TOKEN}",
    "Content-Type": "application/json"
}

payload = {
    "linkedinUrl": "https://www.linkedin.com/in/luca-borrelli-bb210356"
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print("Status:", response.status_code)
print(response.text)