import ollama

response = ollama.chat(
    model='phi3',
    messages=[
        {"role": "user", "content": "What is 2+3?"}
    ]
)

print(response['message']['content'])