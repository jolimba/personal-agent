import os
import ollama

client = ollama.Client(
    host=os.getenv("OLLAMA_HOST", "http://localhost:11434")
)

response = client.chat(
    model="qwen2.5:7b-instruct",
    messages=[
        {
            "role": "user",
            "content": "Answer only with: Python connected to Ollama!"
        }
    ]
)

print(response["message"]["content"])