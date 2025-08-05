import requests
from langchain_ollama import OllamaEmbeddings

embed = OllamaEmbeddings(model="llama3.2")

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2"

def summarize_conversation(log_text):
    system_prompt = """
You are a memory builder. Extract key user-specific facts from the following conversation.
Focus on preferences, personality traits, future plans, beliefs, and evolving information.
Respond in JSON format like this:

[
  {"topic": "travel", "summary": "User plans to visit Japan in September."},
  {"topic": "diet", "summary": "User follows a vegetarian diet."}
]
"""

    full_prompt = system_prompt.strip() + "\n\n" + log_text.strip()
    response = requests.post(OLLAMA_URL, json={
        "model": OLLAMA_MODEL,
        "prompt": full_prompt,
        "stream": False
    })
    return response.json().get("response", "[]")
