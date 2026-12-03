import json
import os

if os.path.exists("data.json"):
    with open("data.json", "r") as f:
        content = f.read().strip()
    data = json.loads(content) if content else {}
else:
    data = {}

def save_data():
    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)