from typing import List, Dict
from controllers.notes_controller import NotesController

class SearchController:
    @staticmethod
    def search(query: str) -> List[Dict]:
        q = (query or "").lower().strip()
        results = []
        for n in NotesController.list_notes():
            title = (n.get("title") or "").lower()
            content = (n.get("content") or "").lower()
            tags = " ".join(n.get("tags", [])).lower()
            if q in title or q in content or q in tags:
                results.append(n)
        return results
