import os
import requests
from pathlib import Path

# Load API key privately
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
    "contents": [{
        "role": "user",
        "parts": [{
            "text": "What is 19 + 23? You MUST use the add_numbers function."
        }]
    }],
    "tools": [{
        "functionDeclarations": [{
            "name": "add_numbers",
            "description": "Adds two numbers.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "a": {"type": "NUMBER"},
                    "b": {"type": "NUMBER"}
                },
                "required": ["a", "b"]
            }
        }]
    }],
    "toolConfig": {
        "functionCallingConfig": {
            "mode": "ANY"
        }
    }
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
        data = response.json()
        parts = data["candidates"][0]["content"]["parts"]

        for part in parts:
            if "functionCall" in part:
                call = part["functionCall"]
                print("SUCCESS! Gemini requested a tool.")
                print("Function:", call["name"])
                print("Arguments:", call["args"])
            elif "text" in part:
                print("Gemini text:", part["text"])
    else:
        print("API error:")
        print(response.text[:1000])

except requests.RequestException as error:
    print("Connection error:", error)
