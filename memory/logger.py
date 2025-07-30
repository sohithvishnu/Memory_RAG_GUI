import os
import json
from datetime import datetime

HISTORY_DIR = "data/history"
os.makedirs(HISTORY_DIR, exist_ok=True)

def get_today_filename():
    date_str = datetime.now().strftime("%Y-%m-%d")
    return os.path.join(HISTORY_DIR, f"conversation_{date_str}.json")

def log_turn(user_input, assistant_output):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "user": user_input,
        "assistant": assistant_output
    }

    file_path = get_today_filename()

    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            history = json.load(f)
    else:
        history = []

    history.append(entry)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)
