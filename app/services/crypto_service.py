from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"


class CryptoService:

    @staticmethod
    def load_key():

        if not os.path.exists(KEY_FILE):
            key = Fernet.generate_key()

            with open(KEY_FILE, "wb") as f:
                f.write(key)

        with open(KEY_FILE, "rb") as f:
            return f.read()

    @staticmethod
    def encrypt(text: str) -> str:

        key = CryptoService.load_key()
        fernet = Fernet(key)

        return fernet.encrypt(text.encode()).decode()

    @staticmethod
    def decrypt(token: str) -> str:

        key = CryptoService.load_key()
        fernet = Fernet(key)

        return fernet.decrypt(token.encode()).decode()