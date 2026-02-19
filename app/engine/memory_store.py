import json
import os

MEMORY_FILE = "agent_memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)


def append_memory(entry):
    memory = load_memory()
    memory.append(entry)
    save_memory(memory)
