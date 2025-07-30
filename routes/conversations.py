from fastapi import APIRouter
import os
import glob
import json

router = APIRouter()
HISTORY_DIR = "data/history"

@router.get("/conversations")
def list_conversations():
    files = glob.glob(f"{HISTORY_DIR}/conversation_*.txt")
    return [os.path.basename(f).replace("conversation_", "").replace(".txt", "") for f in sorted(files)]

@router.get("/conversations/{date}")
def get_conversation(date: str):
    filepath = os.path.join(HISTORY_DIR, f"conversation_{date}.txt")
    if not os.path.exists(filepath):
        return {"error": "File not found"}
    
    with open(filepath, "r", encoding="utf-8") as f:
        raw = f.read()

    # Parse into structured conversation
    blocks = [b.strip() for b in raw.split("===") if b.strip()]
    structured = []
    for block in blocks:
        lines = block.split("\n")
        user = lines[0].replace("User:", "").strip()
        assistant = lines[1].replace("Assistant:", "").strip() if len(lines) > 1 else ""
        structured.append({"user": user, "assistant": assistant})

    return structured
