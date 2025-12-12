from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime
import uuid

@dataclass
class Note:
    id: str
    title: str
    content: str
    folder_id: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    pinned: bool = False
    encrypted: bool = False
    created: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    updated: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    @classmethod
    def create(cls, title: str, content: str, folder_id: Optional[str] = None, tags: Optional[List[str]] = None,
               pinned: bool = False, encrypted: bool = False) -> "Note":
        return cls(
            id=str(uuid.uuid4()),
            title=title,
            content=content,
            folder_id=folder_id,
            tags=tags or [],
            pinned=pinned,
            encrypted=encrypted
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "folder_id": self.folder_id,
            "tags": self.tags,
            "pinned": self.pinned,
            "encrypted": self.encrypted,
            "created": self.created,
            "updated": self.updated,
        }

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Note":
        return cls(
            id=d.get("id", str(uuid.uuid4())),
            title=d.get("title", ""),
            content=d.get("content", ""),
            folder_id=d.get("folder_id"),
            tags=d.get("tags", []),
            pinned=d.get("pinned", False),
            encrypted=d.get("encrypted", False),
            created=d.get("created", datetime.utcnow().isoformat()),
            updated=d.get("updated", datetime.utcnow().isoformat()),
        )
