import requests

SUMMARIZE_API = "http://localhost:8000/summarize"  # Adjust if you have a summarize endpoint

def summarize_text(text):
    # If you don’t have a dedicated summarization API, use your chat API with a summarization prompt
    prompt = f"Summarize the following conversation in short points:\n\n{text}"
    response = requests.post("http://localhost:8000/chat", json={"message": prompt, "history": []})
    if response.status_code == 200:
        return response.json().get("response", "")
    else:
        return "Error summarizing text"
