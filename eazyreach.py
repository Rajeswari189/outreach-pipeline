import requests

url = "https://api.superflow.run/b2b/createAuthToken/"

payload = {
    "clientId": "eac47406-1aa2-459f-8039-800f0f68cf23",
    "clientSecret": "rRFO93xEsgV5HvfLh4K9F3GAngjELtzE"
}

headers = {
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print("Status:", response.status_code)
print(response.text)