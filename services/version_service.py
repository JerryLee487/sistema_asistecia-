from typing import Dict, Any
import os
import json
from datetime import datetime

VERSIONS_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "data", "versions"))


class VersionService:
    def __init__(self, base_dir: str = VERSIONS_DIR):
        self.base_dir = base_dir
        os.makedirs(self.base_dir, exist_ok=True)

    def save_version(self, note_id: str, note_data: Dict[str, Any]) -> None:
        timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        filename = f"{note_id}_{timestamp}.json"
        path = os.path.join(self.base_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(note_data, f, ensure_ascii=False, indent=4)

    def list_versions(self, note_id: str):
        files = []
        for fn in os.listdir(self.base_dir):
            if fn.startswith(note_id + "_") and fn.endswith(".json"):
                files.append(os.path.join(self.base_dir, fn))
        files.sort(reverse=True)
        return files
