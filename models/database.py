import json, os
from typing import Dict, Any

DATA_FILE = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "data", "notes.json"))

class Database:
    def __init__(self, path: str = DATA_FILE):
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        if not os.path.exists(self.path):
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump({"folders": [], "notes": []}, f, ensure_ascii=False, indent=4)

    def read(self) -> Dict[str, Any]:
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def write(self, data: Dict[str, Any]) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
