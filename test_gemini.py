import os
import requests

from pathlib import Path

# Read the API key from local.env
env_file = Path("../local.env")

for line in env_file.read_text().splitlines():
    if line.startswith("GEMINI_API_KEY="):
        os.environ["GEMINI_API_KEY"] = line.split("=", 1)[1].strip()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found.")
    raise SystemExit(1)

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-helium:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key
}

payload = {
    "contents": [
        {
            "parts": [
                {"text": "Reply with exactly: Gemini connection successful!"}
            ]
        }
    ]
}

try:
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=60
    )

    print("HTTP Status:", response.status_code)

    if response.ok:
        print("Gemini response:")
        print(response.json()["candidates"][0]["content"]["parts"][0]["text"])
    else:
        print("API error:")
        print(response.text[:1000])

except requests.RequestException as error:
    print("Connection error:", error)
