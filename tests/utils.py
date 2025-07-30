import json
import os
from datetime import datetime

LOG_DIR = "tests/logs"
os.makedirs(LOG_DIR, exist_ok=True)

def save_conversation_log(convo_log, filename=None):
    if not filename:
        filename = datetime.now().strftime("convo_%Y%m%d_%H%M%S.json")
    filepath = os.path.join(LOG_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(convo_log, f, indent=2)
    print(f"Conversation log saved to {filepath}")
    return filepath
