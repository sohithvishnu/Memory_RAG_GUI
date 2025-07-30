import os
import re
import json
from datetime import datetime

SOURCE_DIR = "data/history"  # Where your `.txt` files are
TARGET_EXT = ".json"

# Pattern to match lines like: [11:16:59] User: Hello!
line_pattern = re.compile(r"\[(.*?)\] (User|Assistant): (.*)")

def convert_txt_to_json(file_path):
    json_convo = []
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    current_entry = {}
    for line in lines:
        match = line_pattern.match(line.strip())
        if not match:
            continue

        time_str, role, text = match.groups()

        # Optional: combine date from filename with time
        date_str = os.path.basename(file_path).split("_")[1].replace(".txt", "")
        timestamp = f"{date_str}T{time_str}"

        if role == "User":
            current_entry = {
                "timestamp": timestamp,
                "user": text,
                "assistant": ""
            }
        elif role == "Assistant":
            if current_entry:
                current_entry["assistant"] = text
                json_convo.append(current_entry)
                current_entry = {}

    # Save new JSON file
    new_file_path = file_path.replace(".txt", TARGET_EXT)
    with open(new_file_path, "w", encoding="utf-8") as f:
        json.dump(json_convo, f, indent=2)

    print(f"✅ Converted {file_path} -> {new_file_path}")


def convert_all_txt_files():
    for filename in os.listdir(SOURCE_DIR):
        if filename.endswith(".txt") and filename.startswith("conversation_"):
            convert_txt_to_json(os.path.join(SOURCE_DIR, filename))


if __name__ == "__main__":
    convert_all_txt_files()
