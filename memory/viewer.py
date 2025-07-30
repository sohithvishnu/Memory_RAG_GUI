import json
from store import load_memory_entries

def view_memory(filter_topic=None):
    memory = load_memory_entries()
    filtered = memory

    if filter_topic:
        filtered = [m for m in memory if filter_topic.lower() in m.get("topic", "").lower()]

    for entry in filtered:
        print(f"- [{entry['timestamp']}] {entry['topic']}: {entry['summary']} (source: {entry['source']})")

if __name__ == "__main__":
    import sys
    topic = sys.argv[1] if len(sys.argv) > 1 else None
    view_memory(filter_topic=topic)
