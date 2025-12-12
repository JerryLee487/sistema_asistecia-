from typing import List, Dict, Any, Optional
from models.folder import Folder
from models.database import Database

_db = Database()

class FoldersController:
    @staticmethod
    def list_folders() -> List[Dict[str, Any]]:
        data = _db.read()
        return data.get("folders", [])

    @staticmethod
    def create_folder(name: str) -> Dict[str, Any]:
        f = Folder.create(name)
        data = _db.read()
        data.setdefault("folders", []).append(f.to_dict())
        _db.write(data)
        return f.to_dict()
