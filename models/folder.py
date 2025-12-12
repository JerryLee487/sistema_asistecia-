from dataclasses import dataclass
from typing import Dict, Any
import uuid


@dataclass
class Folder:
    id: str
    name: str

    @classmethod
    def create(cls, name: str) -> "Folder":
        return cls(id=str(uuid.uuid4()), name=name)

    def to_dict(self) -> Dict[str, Any]:
        return {"id": self.id, "name": self.name}
