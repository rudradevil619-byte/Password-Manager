from pathlib import Path

from cryptography.fernet import Fernet


KEY_FILE = Path("secret.key")


class CryptoManager:
    def __init__(self):
        self._cipher = Fernet(self._load_key())

    def _load_key(self):
        if not KEY_FILE.exists():
            key = Fernet.generate_key()
            KEY_FILE.write_bytes(key)

        return KEY_FILE.read_bytes()

    def encrypt(self, text: str) -> str:
        encrypted = self._cipher.encrypt(text.encode("utf-8"))
        return encrypted.decode("utf-8")

    def decrypt(self, encrypted_text: str) -> str:
        decrypted = self._cipher.decrypt(
            encrypted_text.encode("utf-8")
        )
        return decrypted.decode("utf-8")