from typing import List, Dict, Any, Optional
from models.database import Database
from models.note import Note
from services.version_service import VersionService
from services.encryption_service import EncryptionService
import datetime

_db = Database()
_version = VersionService()
_enc = EncryptionService()

class NotesController:
    @staticmethod
    def list_notes() -> List[Dict[str, Any]]:
        data = _db.read()
        return data.get("notes", [])

    @staticmethod
    def get_note(note_id: str) -> Optional[Dict[str, Any]]:
        for n in NotesController.list_notes():
            if n["id"] == note_id:
                return n
        return None

    @staticmethod
    def create_note(title: str, content: str, folder_id: Optional[str]=None, tags: Optional[List[str]]=None,
                    pinned: bool=False, encrypted: bool=False) -> Dict[str, Any]:
        note = Note.create(title=title, content=content, folder_id=folder_id, tags=tags, pinned=pinned, encrypted=encrypted)
        if encrypted:
            note.content = _enc.encrypt(note.content)
        data = _db.read()
        data.setdefault("notes", []).append(note.to_dict())
        _db.write(data)
        return note.to_dict()

    @staticmethod
    def update_note(note_id: str, title: str, content: str, tags: Optional[List[str]]=None,
                    pinned: Optional[bool]=None, encrypted: Optional[bool]=None) -> Optional[Dict[str, Any]]:
        data = _db.read()
        notes = data.get("notes", [])
        for i, n in enumerate(notes):
            if n["id"] == note_id:
                _version.save_version(note_id, n.copy())
                n["title"] = title
                if encrypted is not None:
                    n["encrypted"] = encrypted
                if n.get("encrypted", False):
                    n["content"] = _enc.encrypt(content)
                else:
                    n["content"] = content
                if tags is not None:
                    n["tags"] = tags
                if pinned is not None:
                    n["pinned"] = pinned
                n["updated"] = datetime.datetime.utcnow().isoformat()
                data["notes"][i] = n
                _db.write(data)
                return n
        return None

    @staticmethod
    def delete_note(note_id: str) -> bool:
        data = _db.read()
        data["notes"] = [n for n in data.get("notes", []) if n["id"] != note_id]
        _db.write(data)
        return True

    @staticmethod
    def toggle_pin(note_id: str) -> Optional[Dict[str, Any]]:
        data = _db.read()
        for n in data.get("notes", []):
            if n["id"] == note_id:
                n["pinned"] = not n.get("pinned", False)
                n["updated"] = datetime.datetime.utcnow().isoformat()
                _db.write(data)
                return n
        return None

    @staticmethod
    def decrypt_content(note: Dict[str, Any]) -> str:
        if note.get("encrypted", False):
            try:
                return _enc.decrypt(note["content"])
            except Exception:
                return "[DECRYPT ERROR]"
        return note.get("content", "")
