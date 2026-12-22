import os
from pathlib import Path
from openai import OpenAI

# Read the API key from the file outside our GitHub repository
for line in Path("../local.env").read_text().splitlines():
    if line.startswith("GEMINI_API_KEY="):
        os.environ["GEMINI_API_KEY"] = line.split("=", 1)[1].strip()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise SystemExit("API key not found. Check local.env.")

# Connect using Google's OpenAI-compatible API
client = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# Give Gemini a simple function it can call
tools = [{
    "type": "function",
    "function": {
        "name": "add_numbers",
        "description": "Adds two numbers.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "b": {"type": "number"}
            },
            "required": ["a", "b"]
        }
    }
}]

response = client.chat.completions.create(
    model="gemini-helium",
    messages=[
        {"role": "user", "content": "Use add_numbers to calculate 19 + 23."}
    ],
    tools=tools,
    tool_choice="auto",
    reasoning_effort="high",
)

message = response.choices[0].message

print("HTTP request succeeded!")
print("Tool calls:", message.tool_calls)
print("Text:", message.content)
