from typing import Dict, Any, Optional
import time

class SyncService:
    def __init__(self):
        self.last = None

    def push(self, data: Dict[str, Any]) -> bool:
        time.sleep(0.05)
        self.last = time.time()
        return True

    def pull(self) -> Optional[Dict[str, Any]]:
        time.sleep(0.05)
        return None
