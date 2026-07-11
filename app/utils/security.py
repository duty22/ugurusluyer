from cryptography.fernet import Fernet
import os

KEY_FILE = "data/secret.key"


def load_key():

    if not os.path.exists(KEY_FILE):

        key = Fernet.generate_key()

        with open(KEY_FILE, "wb") as f:

            f.write(key)

    with open(KEY_FILE, "rb") as f:

        return f.read()


fernet = Fernet(load_key())


def encrypt(text):

    return fernet.encrypt(
        text.encode()
    ).decode()


def decrypt(text):

    return fernet.decrypt(
        text.encode()
    ).decode()