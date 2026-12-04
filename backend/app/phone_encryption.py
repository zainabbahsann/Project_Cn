
import os

from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()

encryption_key = os.getenv("PHONE_ENCRYPTION_KEY")

if not encryption_key:
    raise RuntimeError(
        "PHONE_ENCRYPTION_KEY is missing from the .env file"
    )

fernet = Fernet(encryption_key.encode())


def encrypt_phone(phone: str) -> str:
    return fernet.encrypt(phone.encode()).decode()


def decrypt_phone(encrypted_phone: str) -> str:
    return fernet.decrypt(encrypted_phone.encode()).decode()
