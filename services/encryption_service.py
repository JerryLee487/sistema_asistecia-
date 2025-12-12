from cryptography.fernet import Fernet
import os

KEY_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "data", "secret.key"))

class EncryptionService:
    def __init__(self, key_path: str = KEY_PATH):
        self.key_path = key_path
        os.makedirs(os.path.dirname(self.key_path), exist_ok=True)
        self.key = self._load_or_create_key()
        self.fernet = Fernet(self.key)

    def _load_or_create_key(self) -> bytes:
        if os.path.exists(self.key_path):
            with open(self.key_path, "rb") as f:
                return f.read()
        key = Fernet.generate_key()
        with open(self.key_path, "wb") as f:
            f.write(key)
        return key

    def encrypt(self, text: str) -> str:
        return self.fernet.encrypt(text.encode("utf-8")).decode("utf-8")

    def decrypt(self, token: str) -> str:
        return self.fernet.decrypt(token.encode("utf-8")).decode("utf-8")
