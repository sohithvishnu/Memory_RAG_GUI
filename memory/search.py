from difflib import SequenceMatcher
from memory.store import load_memory_entries

def relevance_score(text1, text2):
    # Normalize text2 to string safely
    if isinstance(text2, list):
        text2 = " ".join(str(t) for t in text2)
    elif not isinstance(text2, str):
        text2 = str(text2) if text2 is not None else ""

    text1 = text1.lower() if text1 else ""
    text2 = text2.lower() if text2 else ""
    return SequenceMatcher(None, text1, text2).ratio()

def search_memory(user_input, top_k=3):
    memory = load_memory_entries()
    scored = []

    for entry in memory:
        summary = entry.get("summary") or ""
        if isinstance(summary, list):
            summary = " ".join(str(s) for s in summary)
        elif not isinstance(summary, str):
            summary = str(summary)
        score = relevance_score(user_input, summary)
        if score > 0.2:
            scored.append((score, entry))

    scored.sort(reverse=True, key=lambda x: x[0])
    return [entry for _, entry in scored[:top_k]]
