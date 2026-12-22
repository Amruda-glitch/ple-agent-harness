import os
import requests
from pathlib import Path

# Load API key
env_file = Path("../local.env")

for line in env_file.read_text().splitlines():
    if line.startswith("GEMINI_API_KEY="):
        os.environ["GEMINI_API_KEY"] = line.split("=", 1)[1].strip()

api_key = os.getenv("GEMINI_API_KEY")

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-helium:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key
}

tools = [{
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
}]

# Step 1: Ask Gemini
payload = {
    "contents": [{
        "role": "user",
        "parts": [{
            "text": "What is 19 + 23? Use the add_numbers function."
        }]
    }],
    "tools": tools,
    "toolConfig": {
        "functionCallingConfig": {"mode": "ANY"}
    }
}

response = requests.post(url, headers=headers, json=payload, timeout=60)
response.raise_for_status()

data = response.json()
model_parts = data["candidates"][0]["content"]["parts"]

# Step 2: Read Gemini's function request
function_call = next(
    part["functionCall"]
    for part in model_parts
    if "functionCall" in part
)

arguments = function_call["args"]

# Step 3: Python executes the function
result = arguments["a"] + arguments["b"]

print("Python executed add_numbers.")
print("Result:", result)

# Step 4: Send the result back to Gemini
contents = [
    payload["contents"][0],
    data["candidates"][0]["content"],
    {
        "role": "user",
        "parts": [{
            "functionResponse": {
                "name": function_call["name"],
                "response": {"result": result}
            }
        }]
    }
]

final_payload = {
    "contents": contents,
    "tools": tools
}

final_response = requests.post(
    url,
    headers=headers,
    json=final_payload,
    timeout=60
)

final_response.raise_for_status()

answer = final_response.json()["candidates"][0]["content"]["parts"]

print("\nGemini's final response:")
for part in answer:
    if "text" in part:
        print(part["text"])
