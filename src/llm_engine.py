import ollama

def query_llm(prompt: str) -> str:
    response = ollama.chat(
        model='gemma3:4b',
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response['message']['content']
