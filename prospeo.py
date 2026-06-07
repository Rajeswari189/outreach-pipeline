import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PROSPEO_API_KEY")

def test_prospeo():
    url = "https://api.prospeo.io/search-person"

    headers = {
        "X-KEY": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "page": 1,
        "filters": {
            "person_seniority": {
                "include": ["Founder/Owner"]
            }
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    print("Status Code:", response.status_code)

    data = response.json()

    for person in data["results"][:5]:
        print("\nName:", person["person"]["full_name"])
        print("Company:", person["company"]["name"])
        print("LinkedIn:", person["person"]["linkedin_url"])