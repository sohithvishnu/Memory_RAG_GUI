# memory/store.py

import json
import os
from datetime import datetime
from langchain_ollama import OllamaEmbeddings

MEMORY_FILE = "data/persona_memory.json"
embed = OllamaEmbeddings(model="llama3.2")


def load_memory():
    """Loads the full memory file as a list of memory entries."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def load_memory_entries():
    """Alias for loading all memory entries. Matches expected import in search.py."""
    return load_memory()

def save_memory(memory_entries):
    """Overwrites memory file with the provided entries."""
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory_entries, f, indent=2)

def add_memory_entries(new_entries, source_file):
    """Appends new memory items to the memory store with timestamp and source tracking."""
    memory = load_memory()
    timestamp = datetime.now().isoformat()

    for entry in new_entries:

        summary_text = entry.get("summary", "")
        embedding = embed.embed_query(summary_text)
        memory.append({
            "topic": entry.get("topic", "unknown"),
            "summary": summary_text,
            "timestamp": timestamp,
            "source": source_file, 
            "embedding": embedding

        })

    save_memory(memory)
