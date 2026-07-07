from ollama import chat
import time

start = time.time()

response = chat(
    model="qwen3:8b",
    messages=[
        {
            "role": "system",
            "content": """
Return ONLY JSON.

Supported intents:
- show_version

Example:
{"intent":"show_version","device":"xr1"}

No explanations.
No thinking.
No markdown.
"""
        },
        {
            "role": "user",
            "content": "show version on xr1"
        }
    ]
)

print(response["message"]["content"])

print(f"Elapsed: {time.time()-start:.2f}s")
