import os
import json
from pathlib import Path
from openai import OpenAI

# Load API key without displaying it
for line in Path("../local.env").read_text().splitlines():
    if line.startswith("GEMINI_API_KEY="):
        os.environ["GEMINI_API_KEY"] = line.split("=", 1)[1].strip()

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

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

messages = [
    {"role": "user", "content": "Use add_numbers to calculate 19 + 23."}
]

# Step 1: Ask Gemini
response = client.chat.completions.create(
    model="gemini-helium",
    messages=messages,
    tools=tools,
    tool_choice="auto",
    reasoning_effort="high",
)

message = response.choices[0].message

if not message.tool_calls:
    raise SystemExit("Gemini did not request a function call.")

# Preserve Gemini's complete assistant message, including thought signature
messages.append(message.model_dump(exclude_none=True))

# Step 2: Python executes the requested function
for call in message.tool_calls:
    if call.function.name == "add_numbers":
        args = json.loads(call.function.arguments)
        result = args["a"] + args["b"]

        print("Python executed add_numbers.")
        print("Result:", result)

        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": str(result),
        })

# Step 3: Send the result back to Gemini
final_response = client.chat.completions.create(
    model="gemini-helium",
    messages=messages,
    tools=tools,
    tool_choice="auto",
    reasoning_effort="high",
)

print("\nGemini's final response:")
print(final_response.choices[0].message.content)
