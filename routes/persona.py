from fastapi import APIRouter
import json
import os

router = APIRouter()
MEMORY_FILE = "data/persona_memory.json"

@router.get("/persona")
def get_persona():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
