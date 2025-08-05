from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import os
import json
import requests
from datetime import datetime
from typing import List
from memory.logger import log_turn, get_today_filename
from memory.summarizer import summarize_conversation
from memory.store import add_memory_entries, load_memory_entries
from memory.search import search_memory

app = FastAPI(title="LLM Assistant API")

# Allow frontend to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# === MODEL CONFIG ===
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2"
SYSTEM_PROMPT = """You are a helpful assistant. Respond naturally."""
HISTORY_DIR = "data/history"

# === Request Schema ===
class ChatInput(BaseModel):
    message: str
    history: List[dict] = []

# === Chat Endpoint ===
@app.post("/chat")
def chat(input: ChatInput):
    user_input = input.message
    history = input.history

    # 1. Search persona memory
    relevant_memory = search_memory(user_input)

    # 2. Build full prompt
    prompt = SYSTEM_PROMPT + "\n"
    if relevant_memory:
        prompt += "Here are some facts you know about the user:\n"
        for mem in relevant_memory:
            prompt += f"- {mem['summary']} (from {mem['timestamp']})\n"

    for turn in history[-5:]:
        prompt += f"User: {turn['user']}\nAssistant: {turn['assistant']}\n"
    prompt += f"User: {user_input}\nAssistant:"

    # 3. Call model
    response = call_ollama(prompt)

    # 4. Log + Summarize
    log_turn(user_input, response)
    try:
        last_turn_text = f"User: {user_input}\nAssistant: {response}"
        summary_json = summarize_conversation(last_turn_text)
        parsed = json.loads(summary_json) if isinstance(summary_json, str) else summary_json
        if isinstance(parsed, list) and parsed:
            add_memory_entries(parsed, get_today_filename())
    except Exception as e:
        print(f"⚠️ Summarization error: {e}")

    return {
        "response": response,
        "memory_used": relevant_memory,
        "history": history + [{"user": user_input, "assistant": response}]
    }

# === Model Call Helper ===
def call_ollama(prompt: str) -> str:
    response = requests.post(OLLAMA_URL, json={
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    })
    return response.json().get("response", "").strip()

# === Persona Viewer ===
@app.get("/persona")
def get_persona():
    return load_memory_entries()

# === Conversation List ===
@app.get("/conversations")
def list_conversations():
    files = [f for f in os.listdir(HISTORY_DIR) if f.startswith("conversation_") and f.endswith(".json")]
    dates = [f.replace("conversation_", "").replace(".json", "") for f in files]
    return sorted(dates, reverse=True)

@app.get("/conversations/{date}")
def get_conversation(date: str):
    filepath = os.path.join(HISTORY_DIR, f"conversation_{date}.json")
    if not os.path.exists(filepath):
        return JSONResponse(status_code=404, content={"error": "Conversation not found"})

    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/search")
def search_persona(query: str, top_k: int = 3):
    results = search_memory(query, top_k=top_k)
    return results