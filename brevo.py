import requests
import os
from dotenv import load_dotenv

load_dotenv()

BREVO_API_KEY = os.getenv("BREVO_API_KEY")

print("Brevo key loaded:", BREVO_API_KEY is not None)