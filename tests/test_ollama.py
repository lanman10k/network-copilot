from ollama import chat
import time

start = time.time()

response = chat(
    model="qwen3:14b",
    messages=[
        {
            "role": "system",
            "content": """
You are a JSON intent parser.

Return only JSON.
No explanations.
No reasoning.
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

print(f"\nElapsed: {time.time()-start:.2f}s")
